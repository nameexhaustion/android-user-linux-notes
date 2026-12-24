#!/usr/bin/env python3
"""Generate the field-note catalog, its GitHub browse pages and each page's patch links and search terms."""

import argparse
from collections import Counter, defaultdict
from datetime import date
import itertools
import json
import posixpath
from pathlib import Path
import re
import stat
import subprocess
import sys
import unicodedata
from urllib.parse import unquote, urlsplit
from uuid import uuid4

import yaml


ROOT = Path(__file__).resolve().parents[1]
AREAS = {"android", "graphics", "hardware", "linux"}
MEDIA = {".gif", ".jpeg", ".jpg", ".png", ".svg", ".webp"}
# Areas whose pages may sit one folder deeper; devices/ always has a maker folder.
NESTED = {"android", "graphics", "hardware", "linux"}
SCHEMA_PATH = "catalog/finding.schema.json"
ENTRIES_PATH = "catalog/entries"
JSON_PATH = "catalog/v1.json"
TOPICS_PATH = "catalog/by-topic.md"
SOURCES_PATH = "catalog/by-source.md"
PAGES_PATH = "catalog/pages.md"
OUTPUTS = {JSON_PATH, TOPICS_PATH, SOURCES_PATH, PAGES_PATH}
NAVIGATION = {"README.md", "ui-gallery.md", "graphics-gallery.md", "devices/README.md"} | {
    f"{area}/README.md" for area in AREAS
}
# Project documents: not findings, frontmatter is theirs, but their links are checked.
DOCUMENTS = {"AGENTS.md", "CLAUDE.md", "LICENSE.md", "CONTRIBUTING.md", "SECURITY.md"}
DOCUMENT_FOLDERS = {".github", "patches", "projects", "LICENSES"}
PAGE_KEYS = {"devices", "component", "status", "fixed_in"}
ENTRY_REQUIRED = {"path", "summary", "topics", "evidence_date"}
ENTRY_OPTIONAL = {"id", "aliases", "controls", "gallery", "verified"}
ENTRY_NAME = re.compile(r"catalog/entries/(f[0-9]{3,})\.yaml\Z")
ICON_LINE = re.compile(r"(?:📱|▤)\ufe0f?[ \t]*\w")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
ATX = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.+?)[ \t]*$")
DEST = r'''(?:<[^>\n]*>|(?:[^\s()<>]|\([^()\n]*\))+)(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'|\([^()\n]*\)))?'''
LINK_LABEL = r"([^\[\]\n]+|(?<=!\[))"
LINK = re.compile(rf"(?<!\\)\[{LINK_LABEL}\]\(({DEST}|)\)")
REFERENCE = re.compile(rf"^ {{0,3}}\[([^\[\]\n]+)\]:[ \t]*({DEST})[ \t]*$", re.M)
REF_LINK = re.compile(rf"(?<!\\)\[{LINK_LABEL}\](?:\[([^\[\]\n]*)\])?(?!\()")
AUTOLINK = re.compile(r"<(https?://[^<>\s]+)>")
CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`)(.+?)\1(?!`)")
TERMS_LABEL = "**Also searched as:**"
TERMS_LINE = re.compile(rf"\n+{re.escape(TERMS_LABEL)}.*\n*")
PATCHES_LABEL = "**Patches from xp:**"
PATCHES_LINE = re.compile(rf"\n+{re.escape(PATCHES_LABEL)}.*\n*")
MAX_PATCH_LINKS = 6  # a page with more gets a link to the list instead
PLAIN_TERM = re.compile(r"[^\W_](?:[^\W_]|[ .,'/+-])*\Z")
HTML_ANCHOR = re.compile(r"""<a\s+(?:id|name)=["']([^"']+)["']""", re.I)


class UniqueLoader(yaml.SafeLoader):
    """Treat duplicated metadata keys as errors."""


# Keep dates as strings so quoted and unquoted ISO dates behave identically.
UniqueLoader.yaml_implicit_resolvers = {
    key: [(tag, pattern) for tag, pattern in rules if tag != "tag:yaml.org,2002:timestamp"]
    for key, rules in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def unique_mapping(loader, node):
    mapping = {}
    for key, value in loader.construct_pairs(node):
        if not isinstance(key, str):
            raise ValueError("mapping keys must be strings")
        if key in mapping:
            raise ValueError(f"duplicate key {key!r}")
        mapping[key] = value
    return mapping


UniqueLoader.add_constructor("tag:yaml.org,2002:map", unique_mapping)


def split_frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return None, text
    try:
        end = lines.index("---", 1)
    except ValueError:
        raise ValueError("frontmatter has no closing ---") from None
    metadata = yaml.load("\n".join(lines[1:end]), Loader=UniqueLoader)
    if not isinstance(metadata, dict):
        raise ValueError("frontmatter must be a mapping")
    return metadata, "\n".join(lines[end + 1:])


def schema_errors(value, spec, field="record"):
    """Evaluate the subset of JSON Schema used by finding.schema.json."""
    if "anyOf" in spec:
        if not any(not list(schema_errors(value, choice, field)) for choice in spec["anyOf"]):
            yield f"{field} has an unsupported value"
        return
    kind = spec.get("type")
    types = {"object": dict, "array": list, "string": str}
    if kind and not isinstance(value, types[kind]):
        yield f"{field} must be a {kind}"
        return
    if "enum" in spec and value not in spec["enum"]:
        yield f"{field} must be one of {', '.join(spec['enum'])}"
    if isinstance(value, str):
        if len(value) < spec.get("minLength", 0) or not value.strip():
            yield f"{field} must be nonempty"
        if "pattern" in spec and not re.fullmatch(spec["pattern"], value):
            yield f"{field} does not match {spec['pattern']}"
        if spec.get("format") == "date":
            try:
                date.fromisoformat(value)
            except ValueError:
                yield f"{field} is not a calendar date"
    if isinstance(value, list):
        if len(value) < spec.get("minItems", 0):
            yield f"{field} has too few items"
        if spec.get("uniqueItems") and any(value[i] in value[:i] for i in range(len(value))):
            yield f"{field} has duplicate items"
        for index, item in enumerate(value):
            yield from schema_errors(item, spec["items"], f"{field}[{index}]")
    if isinstance(value, dict):
        for key in sorted(set(spec.get("required", [])) - value.keys()):
            yield f"{field} is missing {key}"
        for key, item in value.items():
            rule = spec.get("properties", {}).get(key, spec.get("additionalProperties", {}))
            if rule is False:
                yield f"{field} has unknown field {key}"
            elif rule:
                yield from schema_errors(item, rule, f"{field}.{key}")


def markdown_body(text):
    """Remove comments and fenced code before scanning Markdown markup."""
    body = []
    fence = None
    for line in re.sub(r"<!--.*?-->", "", text, flags=re.S).splitlines():
        match = FENCE.match(line)
        if fence:
            if match and match[1].startswith(fence) and not match[2].strip():
                fence = None
        elif match:
            fence = match[1]
            body.append("")
        else:
            body.append(line)
    return "\n".join(body)


def destination(raw):
    raw = raw.strip()
    if raw.startswith("<"):
        return raw[1:].split(">", 1)[0]
    return raw.split(maxsplit=1)[0] if raw else ""


def links(text):
    """Read inline, reference and angle-bracket URL links, including images."""
    masked = CODE_SPAN.sub(lambda match: " " * len(match[0]), text)
    definitions = {ref_key(match[1]): destination(match[2]) for match in REFERENCE.finditer(masked)}
    masked = REFERENCE.sub(lambda match: " " * len(match[0]), masked)
    found = []
    for match in LINK.finditer(masked):
        title = text[match.start(1):match.end(1)]
        found.append((match.start(), plain(title), destination(match[2])))
    masked = LINK.sub(lambda match: " " * len(match[0]), masked)
    for match in REF_LINK.finditer(masked):
        title = text[match.start(1):match.end(1)]
        url = definitions.get(ref_key(match[2] or title))
        if url is not None:
            found.append((match.start(), plain(title), url))
        elif match[2] is not None:
            raise ValueError(f"undefined link reference {match[2] or match[1]!r}")
    for match in AUTOLINK.finditer(masked):
        found.append((match.start(), match[1], match[1]))
    return [
        {"title": title or posixpath.basename(unquote(urlsplit(url).path)) or url or "Image", "url": url}
        for _, title, url in sorted(found)
    ]


def ref_key(label):
    return " ".join(label.casefold().split())


def plain(text):
    text = LINK.sub(r"\1", text)
    text = REF_LINK.sub(lambda match: match[1] if match[2] is not None else match[0], text)
    text = CODE_SPAN.sub(r"\2", text)
    text = re.sub(r"[*~]|<(?!https?://)[^>]*>", "", text)
    return " ".join(text.split())


def anchor_base(text):
    return "".join(
        "-" if char == " " else char
        for char in text.lower()
        if char in " -_" or unicodedata.category(char)[0] in "LMN"
    )


def headings(text):
    anchors = set()
    sections = []
    lines = text.splitlines()
    for index, line in enumerate(lines):
        atx = ATX.match(line)
        if atx:
            level = len(atx[1])
            title = re.sub(r"[ \t]+#+$", "", atx[2])
        elif (
            line.strip()
            and not line.lstrip().startswith(("[", "#", ">", "|", "-", "*"))
            and index + 1 < len(lines)
            and re.fullmatch(r" {0,3}(=+|-+)[ \t]*", lines[index + 1])
        ):
            level = 1 if lines[index + 1].lstrip().startswith("=") else 2
            title = line
        else:
            continue
        title = plain(title)
        base = anchor_base(title)
        anchor = base
        for count in itertools.count(1):
            if anchor not in anchors:
                break
            anchor = f"{base}-{count}"
        anchors.add(anchor)
        sections.append((level, {"title": title, "anchor": anchor}))
    return sections


def listed_files():
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    )
    paths = set(result.stdout.split("\0")) - {""}
    return sorted(path for path in paths if (ROOT / path).exists() or (ROOT / path).is_symlink())


def folded(text):
    return " ".join(re.sub(r"[`*]", "", text).casefold().split())


def without_generated(text):
    return PATCHES_LINE.sub("\n\n", TERMS_LINE.sub("\n\n", text))


def patch_lines(pages):
    """{page: the line that links its patches}, from the pages the patch series name."""
    listed = defaultdict(list)
    for series in sorted((ROOT / "patches").glob("*.series.json")):
        for patch in json.loads(series.read_text())["patches"]:
            page = patch.get("page")
            if page is None:
                continue
            if page not in pages:
                raise ValueError(f"patches/{series.name}: {patch['file']}: its page is no finding: {page}")
            if not (ROOT / "patches" / patch["file"]).is_file():
                raise ValueError(f"patches/{series.name}: no such patch: {patch['file']}")
            listed[page].append((series.name, patch["file"]))
    lines, sections = {}, {}
    if any(len(patches) > MAX_PATCH_LINKS for patches in listed.values()):
        title = None
        for line in (ROOT / "patches/README.md").read_text().splitlines():
            if line.startswith("## "):
                title = line[3:]
            for name in re.findall(r"\]\(([\w.-]+\.series\.json)\)", line):
                sections[name] = title
    for page, patches in listed.items():
        def url(target):
            return posixpath.relpath(f"patches/{target}", posixpath.dirname(page))

        if len(patches) > MAX_PATCH_LINKS:
            missing = sorted({name for name, _ in patches if not sections.get(name)})
            if missing:
                raise ValueError(f"patches/README.md has no section for {', '.join(missing)}")
            counts = Counter(sections[name] for name, _ in patches)
            links_ = [markdown_link(f"{count} in {title}", url(f"README.md#{anchor_base(title)}"))
                      for title, count in counts.items()]
        else:
            links_ = [markdown_link(Path(file).stem, url(file)) for _, file in patches]
        lines[page] = f"{PATCHES_LABEL} {' · '.join(links_)}"
    return lines


def with_generated_lines(text, aliases, patches=None):
    """End a page with links to its patches, then with the aliases its own text lacks, so that searches from outside
    find it."""
    text = without_generated(text).rstrip() + "\n"
    words = folded(text)
    missing = [
        alias if PLAIN_TERM.match(alias) else f"`{alias}`"
        for alias in aliases
        if not re.search(rf"(?<!\w){re.escape(folded(alias))}(?!\w)", words)
    ]
    if patches:
        text += f"\n{patches}\n"
    return f"{text}\n{TERMS_LABEL} {' · '.join(missing)}\n" if missing else text


def page_folder(parts):
    """Whether these directory parts may hold finding pages."""
    if len(parts) == 1:
        return parts[0] in AREAS
    return len(parts) == 2 and parts[0] in NESTED | {"devices"} and bool(SLUG.fullmatch(parts[1]))


def is_navigation(path):
    *folder, name = path.split("/")
    return path in NAVIGATION or (name == "README.md" and page_folder(folder))


def is_document(path):
    return path in DOCUMENTS or ("/" in path and path.split("/", 1)[0] in DOCUMENT_FOLDERS)


def validate_path(path):
    parts = Path(path).parts
    if any(re.search(r"(^|[-_.])drafts?($|[-_.])", part, re.I) for part in parts):
        raise ValueError("draft paths are outside the published field notes")
    candidates = [ROOT / path]
    if path in OUTPUTS:
        candidates.extend(ROOT / parent for parent in Path(path).parents if parent != Path("."))
    if any(candidate.is_symlink() for candidate in candidates):
        raise ValueError("symlinks are outside the published field notes")
    suffix = Path(path).suffix.lower()
    if "assets" in parts or suffix in MEDIA:
        if len(parts) < 3 or parts[-2] != "assets" or not page_folder(parts[:-2]) or suffix not in MEDIA:
            raise ValueError("assets must be images in an assets directory beside the pages")
    if suffix == ".md" and path not in OUTPUTS and not is_navigation(path) and not is_document(path):
        if not page_folder(parts[:-1]) or not SLUG.fullmatch(Path(path).stem):
            raise ValueError(
                "finding paths must be area/slug.md, area/sub/slug.md "
                "or devices/maker/slug.md"
            )
        if parts[0] == "devices" and not parts[-1].startswith(f"{parts[1]}-"):
            raise ValueError(f"file names under devices/{parts[1]}/ must start with {parts[1]}-")


def validate_links(path, references, paths, anchors):
    for link in references:
        url = link["url"]
        parsed = urlsplit(url)
        if parsed.scheme in {"http", "https"} and parsed.netloc:
            continue
        if parsed.scheme or parsed.netloc or parsed.path.startswith("/"):
            yield f"{path}: unsupported link {url!r}"
            continue
        normalized = (ROOT / path).parent / unquote(parsed.path) if parsed.path else ROOT / path
        target = normalized.resolve()
        if not target.is_relative_to(ROOT):
            yield f"{path}: link leaves repository: {url}"
            continue
        relative = target.relative_to(ROOT).as_posix()
        if relative not in paths:
            yield f"{path}: missing local target: {url}"
        elif parsed.fragment and relative in anchors and unquote(parsed.fragment) not in anchors[relative]:
            yield f"{path}: missing anchor: {url}"


def canonical_link(path, link):
    parsed = urlsplit(link["url"])
    if parsed.scheme or parsed.netloc:
        return link
    target = path
    if parsed.path:
        target = posixpath.normpath(posixpath.join(posixpath.dirname(path), parsed.path))
    return {**link, "url": parsed._replace(path=target).geturl()}


def intro(body, title):
    lines = iter(body.splitlines())
    for line in lines:
        heading = ATX.match(line)
        if heading and heading[1] == "#":
            break
    else:
        return title
    body = "\n".join(lines)
    for paragraph in re.split(r"\n[ \t]*\n", body):
        paragraph = paragraph.strip()
        if paragraph and not paragraph.startswith(("#", "[", "!", "**", "*", "|", "<")):
            summary = plain(paragraph)
            if len(summary) > 300:
                summary = summary[:297].rsplit(" ", 1)[0] + "..."
            return summary
    return title


def finding(path, metadata, body, sections, references, schema):
    derived = {"path", "title", "links", "sections", "search_text"}
    if derived & metadata.keys():
        raise ValueError(f"frontmatter contains generated fields: {', '.join(sorted(derived & metadata.keys()))}")
    titles = [section["title"] for level, section in sections if level == 1]
    if len(titles) != 1:
        raise ValueError("finding needs exactly one level-one heading")
    title, = titles
    record = dict(metadata)
    record.update(path=path, title=title, sections=[section for level, section in sections if level != 1])
    record.setdefault("summary", intro(body, title))
    record["links"] = [canonical_link(path, link) for link in references]
    pieces = [title, plain(body), record["summary"]]
    # Validate types before using optional metadata in search text.
    record["search_text"] = title
    errors = list(schema_errors(record, schema))
    if errors:
        raise ValueError("; ".join(errors))
    fixed = record["status"] == "fixed-upstream"
    if fixed and record["upstream_fix"].casefold() == "unknown":
        raise ValueError("fixed-upstream requires a known upstream_fix")
    pieces.extend([record["id"], record["area"], record["status"], record["upstream_fix"]])
    pieces.extend(record[key] for key in ("component", "gallery", "verified") if key in record)
    for key in ("aliases", "topics", "devices", "controls"):
        pieces.extend(record.get(key, []))
    roles = record.get("roles", [])
    pieces.extend(roles)
    if isinstance(roles, dict):
        pieces.extend(roles.values())
    record["search_text"] = " ".join(pieces)
    return record


def read_entries(paths):
    """Return {page path: (entry file, entry)} and the errors found."""
    entries = {}
    errors = []
    for name in sorted(path for path in paths if path.startswith(f"{ENTRIES_PATH}/")):
        try:
            match = ENTRY_NAME.match(name)
            if not match:
                raise ValueError("entries must be named catalog/entries/<id>.yaml, such as f041.yaml")
            validate_path(name)
            entry = yaml.load((ROOT / name).read_text(), Loader=UniqueLoader)
            if not isinstance(entry, dict):
                raise ValueError("entry must be a mapping")
            missing = ENTRY_REQUIRED - entry.keys()
            if missing:
                raise ValueError(f"entry is missing {', '.join(sorted(missing))}")
            unknown = entry.keys() - ENTRY_REQUIRED - ENTRY_OPTIONAL
            if unknown:
                raise ValueError(f"entry has unknown fields: {', '.join(sorted(unknown))}")
            if entry.setdefault("id", match[1]) != match[1]:
                raise ValueError(f"entry id must match its file name, {match[1]}")
            path = entry["path"]
            if not isinstance(path, str):
                raise ValueError("path must be a string")
            if path in entries:
                raise ValueError(f"path {path} already belongs to {entries[path][0]}")
            entries[path] = name, entry
        except (OSError, UnicodeError, ValueError, yaml.YAMLError) as error:
            errors.append(f"{name}: {error}")
    return entries, errors


def page_problems(body, sections, devices=True):
    """List what a new-style finding page lacks."""
    lines = body.splitlines()
    titles = [i for i, line in enumerate(lines) if (m := ATX.match(line)) and m[1] == "#"]
    if len(titles) != 1:
        yield "needs exactly one '# ' heading"
    else:
        under = next((line for line in lines[titles[0] + 1:] if line.strip()), "")
        if devices and not ICON_LINE.search(under):
            yield "needs an icon line (\U0001F4F1 or \u25A4 beside a model name) under the title"
        elif not devices and (not under or under.lstrip().startswith(("-", "#", "!", "|"))):
            yield "needs a line under the title that names where it happens"
    top = "\n".join(itertools.takewhile(lambda line: not ((m := ATX.match(line)) and m[1] == "##"), lines))
    for label in ("Symptom", "Cause", "Fix"):
        if not re.search(rf"^ {{0,3}}[-*+][ \t]+\*\*{label}:\*\*", top, re.M):
            yield f"needs a '- **{label}:**' bullet before the first '## ' heading"
    if not any(level > 1 and section["title"] == "Tested on" for level, section in sections):
        yield "needs a 'Tested on' section"


def new_metadata(path, metadata, entry):
    """Join a new-style page's frontmatter with its catalog entry."""
    unknown = metadata.keys() - PAGE_KEYS
    if unknown:
        raise ValueError(f"new-style frontmatter has unknown fields: {', '.join(sorted(unknown))}")
    missing = {"component", "status"} - metadata.keys()
    if missing:
        raise ValueError(f"frontmatter is missing {', '.join(sorted(missing))}")
    record = {key: value for key, value in entry.items() if key != "path"}
    record.update((key, value) for key, value in metadata.items() if key != "fixed_in")
    record["area"] = path.split("/", 1)[0]
    fixed_in = metadata.get("fixed_in")
    record["upstream_fix"] = "unknown" if fixed_in is None else fixed_in
    return record


def check_model_page(path, metadata):
    if metadata["kind"] != "device":
        raise ValueError("the only page kind is 'device'")
    model = metadata.get("model")
    if not isinstance(model, str) or not model.strip():
        raise ValueError("a device page needs a 'model' string")
    if not path.startswith("devices/"):
        raise ValueError("device pages belong in devices/<maker>/")


def read_findings(schema, rendered=None):
    paths = set(listed_files()) | OUTPUTS
    references = {}
    anchors = {}
    records = []
    entries, errors = read_entries(paths)
    claimed = set()
    for path in sorted(paths):
        try:
            validate_path(path)
            if Path(path).suffix.lower() != ".md":
                continue
            if path in OUTPUTS:
                if rendered is None:
                    continue
                text = rendered[path]
            else:
                text = (ROOT / path).read_text()
            # Issue templates carry GitHub's own frontmatter, which need not be a mapping we accept.
            if is_document(path):
                text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
                metadata = None
            else:
                # The generated lines repeat the aliases, which the record already has, and the list in patches/.
                metadata, text = split_frontmatter(without_generated(text))
            body = markdown_body(text)
            sections = headings(body)
            anchors[path] = {s["anchor"] for _, s in sections} | set(HTML_ANCHOR.findall(body))
            references[path] = links(body)
            if is_document(path):
                continue
            if path in OUTPUTS or is_navigation(path):
                if metadata is not None:
                    raise ValueError("navigation pages must have no finding frontmatter")
                continue
            entry_name, entry = entries.get(path, (None, None))
            claimed.add(path)
            if metadata is None:
                raise ValueError("finding has no frontmatter")
            if "kind" in metadata:
                if entry is not None:
                    raise ValueError(f"device pages have no entry, but {entry_name} names this one")
                check_model_page(path, metadata)
            elif "id" in metadata:
                if entry is not None:
                    raise ValueError(f"page has its own id, so {entry_name} must not name it")
                records.append(finding(path, metadata, body, sections, references[path], schema))
            else:
                if entry is None:
                    raise ValueError(
                        "no catalog/entries/<id>.yaml names this page "
                        "(a model page needs 'kind: device' and 'model')"
                    )
                problems = list(page_problems(body, sections, bool(metadata.get("devices"))))
                if problems:
                    errors.extend(f"{path}: {problem}" for problem in problems)
                    continue
                try:
                    metadata = new_metadata(path, metadata, entry)
                    records.append(finding(path, metadata, body, sections, references[path], schema))
                except ValueError as error:
                    raise ValueError(f"{error} (with {entry_name})") from None
        except (OSError, UnicodeError, ValueError, yaml.YAMLError) as error:
            errors.append(f"{path}: {error}")
    errors.extend(
        f"{name}: orphan entry, no finding page at {path}"
        for path, (name, _) in entries.items() if path not in claimed
    )
    for path, urls in references.items():
        errors.extend(validate_links(path, urls, paths, anchors))
    for ident, count in sorted(Counter(record["id"] for record in records).items()):
        if count > 1:
            errors.append(f"duplicate finding ID: {ident}")
    if errors:
        raise ValueError("\n".join(errors))
    return sorted(records, key=lambda record: record["id"])


def markdown_link(title, url):
    title = title.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")
    return f"[{title}](<{url}>)"


def from_catalog(path):
    return posixpath.relpath(path, "catalog")


def finding_link(record):
    return markdown_link(record["title"], from_catalog(record["path"]))


def groups(records, resolved):
    return [record for record in records if (record["status"] == "fixed-upstream") == resolved]


def page(title, intro_text, records, render_groups):
    lines = [f"[Field guide]({from_catalog('README.md')})", "", f"# {title}", "", intro_text, ""]
    for resolved in (False, True):
        kind = "Resolved upstream" if resolved else "Other findings"
        entries = render_groups(groups(records, resolved))
        if entries:
            lines.extend([f"## {kind}", "", *entries])
    return "\n".join(lines).rstrip() + "\n"


def topic_groups(records):
    grouped = defaultdict(list)
    for record in records:
        for topic in record["topics"]:
            grouped[topic].append(record)
    lines = []
    for topic, findings in sorted(grouped.items()):
        items = " · ".join(map(finding_link, findings))
        lines.append(f"- **{topic}** · {items}")
    if lines:
        lines.append("")
    gallery = [record for record in records if record.get("gallery", "none") != "none"]
    if gallery:
        lines.extend(["### Gallery", "", f"See the [visual gallery]({from_catalog('ui-gallery.md')}).", ""])
        for record in gallery:
            lines.append(f"- {finding_link(record)} · {record['gallery']}")
        lines.append("")
    return lines


def source_groups(records):
    grouped = defaultdict(dict)
    for record in records:
        for link in record["links"]:
            host = urlsplit(link["url"]).hostname
            if not host:
                continue
            title, findings = grouped[host].setdefault(link["url"], (link["title"], {}))
            findings[record["id"]] = record
    lines = []
    for host, sources in sorted(grouped.items()):
        lines.extend([f"### {host}", ""])
        for url, (title, findings) in sorted(sources.items(), key=lambda item: (item[1][0].casefold(), item[0])):
            items = " · ".join(map(finding_link, findings.values()))
            lines.append(f"- {markdown_link(title, url)} · {items}")
        lines.append("")
    return lines


def page_list(records):
    """One line per page, grouped by folder, for reading or grepping in one go."""
    folders = {}
    for record in records:
        folders.setdefault(record["path"].rsplit("/", 1)[0], []).append(record)
    lines = [
        f"[Field guide]({from_catalog('README.md')})", "", "# Every page", "",
        "One line per page: title, devices, status and the date of the evidence. Generated by `catalog.py`.",
    ]
    for folder, items in sorted(folders.items()):
        lines.extend(["", f"## {folder}/", ""])
        for record in sorted(items, key=lambda item: item["path"]):
            facts = [", ".join(record.get("devices", [])) or "no device recorded", record["status"], record["evidence_date"]]
            lines.append(f"- {finding_link(record)} · {' · '.join(facts)}")
    return "\n".join(lines) + "\n"


def generate(records):
    return {
        JSON_PATH: json.dumps({"schema_version": 1, "findings": records}, ensure_ascii=False, indent=2) + "\n",
        TOPICS_PATH: page("Browse by topic", "Follow a topic to the findings that cover it.", records, topic_groups),
        PAGES_PATH: page_list(records),
        SOURCES_PATH: page("Browse by source", "Find the field notes that cite each source.", records, source_groups),
    }


def write_output(path, content):
    output = ROOT / path
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_name(f".{output.name}.{uuid4().hex}.tmp")
    stream = temporary.open("x")
    try:
        with stream:
            stream.write(content)
        if output.exists():
            temporary.chmod(stat.S_IMODE(output.stat().st_mode))
        temporary.replace(output)
    finally:
        temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--check", action="store_true", help="verify the checked-in outputs")
    action.add_argument("--search", metavar="QUERY", help="find notes containing every search term")
    args = parser.parse_args()
    try:
        schema = json.loads((ROOT / SCHEMA_PATH).read_text())
        records = read_findings(schema)
        if args.search is not None:
            terms = args.search.casefold().split()
            if not terms:
                parser.error("--search requires at least one term")
            for record in sorted(records, key=lambda item: item["status"] == "fixed-upstream"):
                if all(term in record["search_text"].casefold() for term in terms):
                    print(f"{record['id']}  {record['title']}  {record['path']}")
            return 0
        generated = generate(records)
        read_findings(schema, generated)
        patches = patch_lines({record["path"] for record in records})
        for record in records:
            generated[record["path"]] = with_generated_lines(
                (ROOT / record["path"]).read_text(), record.get("aliases", []), patches.get(record["path"])
            )
        if args.check:
            stale = [
                path for path, content in generated.items()
                if not (ROOT / path).is_file() or (ROOT / path).read_text() != content
            ]
            if stale:
                raise ValueError(f"stale generated files: {', '.join(stale)}; run python3 catalog/catalog.py")
            print(f"Catalog valid: {len(records)} findings")
        else:
            for path, content in generated.items():
                if not (ROOT / path).is_file() or (ROOT / path).read_text() != content:
                    write_output(path, content)
            print(f"Generated catalog for {len(records)} findings")
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
