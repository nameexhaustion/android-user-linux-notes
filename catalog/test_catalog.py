"""Run with python3 -m unittest discover -s catalog."""

import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import catalog  # noqa: E402

NEW_PATH = "devices/lenovo/lenovo-zui-escape.md"
MODEL_PATH = "devices/lenovo/lenovo-tb336fu.md"
NEW = """---
devices: [TB336FU]
component: ZUI
status: observed
---
# Escape acts as Back

\u25a4 Lenovo TB336FU

- **Symptom:** Escape leaves the app.
- **Cause:** Unknown.
- **Fix:** None found.

![Escape](assets/escape.png)

## Tested on

TB336FU. See [the older note](../../linux/old.md).
"""
ENTRY = """path: devices/lenovo/lenovo-zui-escape.md
summary: Escape becomes Back.
topics: [android]
aliases: [zuikeyword]
evidence_date: "2026-12-01"
"""
OLD = """---
id: f001
area: linux
topics: [linux]
status: observed
upstream_fix: unknown
evidence_date: "2026-12-01"
---
# An old note

Oldkeyword in the text.
"""
MODEL = """---
kind: device
model: TB336FU
---
# Lenovo TB336FU

[Escape](lenovo-zui-escape.md)
"""


class CatalogTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        patch = mock.patch.object(catalog, "ROOT", self.root)
        patch.start()
        self.addCleanup(patch.stop)
        self.write(catalog.SCHEMA_PATH, (HERE / "finding.schema.json").read_text())
        for readme in ("README.md", "ui-gallery.md", "devices/README.md", "devices/lenovo/README.md"):
            self.write(readme, "# Index\n")
        self.write("devices/lenovo/assets/escape.png", "png")
        self.write("linux/old.md", OLD)
        self.write(NEW_PATH, NEW)
        self.write("catalog/entries/f041.yaml", ENTRY)
        self.write(MODEL_PATH, MODEL)

    def write(self, path, text):
        (self.root / path).parent.mkdir(parents=True, exist_ok=True)
        (self.root / path).write_text(text)

    def run_tool(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(sys, "argv", ["catalog.py", *args]), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            status = catalog.main()
        return status, out.getvalue(), err.getvalue()

    def assert_valid(self):
        self.assertEqual(self.run_tool()[::2], (0, ""))
        self.assertEqual(self.run_tool("--check")[::2], (0, ""))

    def records(self):
        return json.loads((self.root / catalog.JSON_PATH).read_text())["findings"]

    def assert_fails(self, *messages):
        status, _, err = self.run_tool("--check")
        self.assertEqual(status, 1, err)
        for message in messages:
            self.assertIn(message, err)

    def assert_new_page_fails(self, old, new, message):
        self.assertIn(old, NEW)
        self.write(NEW_PATH, NEW.replace(old, new))
        self.assert_fails(NEW_PATH, message)

    def assert_entry_fails(self, name, text, message):
        self.write(f"catalog/entries/{name}", text)
        self.assert_fails(message)

    def test_valid_new_page(self):
        self.assert_valid()
        record = self.records()[1]
        self.assertEqual((record["id"], record["path"], record["upstream_fix"]), ("f041", NEW_PATH, "unknown"))
        self.assertIn(f"<../{NEW_PATH}>", (self.root / catalog.TOPICS_PATH).read_text())
        self.assertEqual(self.run_tool("--search", "zuikeyword")[1].split()[0], "f041")

    def test_valid_old_page(self):
        self.assert_valid()
        self.assertEqual(self.records()[0]["path"], "linux/old.md")
        self.assertEqual(self.run_tool("--search", "oldkeyword")[1].split()[0], "f001")

    def test_valid_model_page_is_not_a_finding(self):
        self.assert_valid()
        self.assertNotIn(MODEL_PATH, [record["path"] for record in self.records()])

    def test_documents_are_not_findings(self):
        self.write("LICENSE.md", "# Licence\n")
        self.write("CONTRIBUTING.md", "[Licence](LICENSE.md)\n")
        self.write("SECURITY.md", "# Reporting\n")
        self.write(".github/ISSUE_TEMPLATE/bug.md", "---\nname: Bug\n---\n# Bug\n")
        self.write("patches/mesa/notes.md", "[Old](../../linux/old.md)\n")
        self.write("LICENSES/README.md", "# Texts\n")
        self.assert_valid()
        self.assertEqual(len(self.records()), 2)

    def test_document_links_are_checked(self):
        self.write("patches/README.md", "[Gone](gone.patch)\n")
        self.assert_fails("patches/README.md: missing local target")

    def test_missing_icon_line(self):
        self.assert_new_page_fails("\u25a4 Lenovo", "Lenovo", "icon line")

    def test_page_without_devices_names_its_environment(self):
        text = NEW.replace("devices: [TB336FU]\n", "")
        self.write(NEW_PATH, text.replace("\u25a4 Lenovo TB336FU", "Linux 6.12"))
        self.assert_valid()
        self.write(NEW_PATH, text.replace("\u25a4 Lenovo TB336FU\n\n", ""))
        self.assert_fails(NEW_PATH, "names where it happens")

    def test_missing_symptom(self):
        self.assert_new_page_fails("**Symptom:**", "Symptom:", "**Symptom:**")

    def test_missing_cause(self):
        self.assert_new_page_fails("- **Cause:** Unknown.\n", "", "**Cause:**")

    def test_fix_below_first_section(self):
        moved = NEW.replace("- **Fix:** None found.\n", "").replace("TB336FU. See", "- **Fix:** None.\nSee")
        self.write(NEW_PATH, moved)
        self.assert_fails(NEW_PATH, "**Fix:**")

    def test_two_level_one_headings(self):
        self.assert_new_page_fails("## Tested on", "# Tested on", "exactly one '# '")

    def test_missing_tested_on(self):
        self.assert_new_page_fails("## Tested on", "## Details", "'Tested on' section")

    def test_unknown_frontmatter_field(self):
        self.assert_new_page_fails("status:", "extra: x\nstatus:", "unknown fields: extra")

    def test_missing_component(self):
        self.assert_new_page_fails("component: ZUI\n", "", "missing component")

    def test_fixed_without_version(self):
        self.assert_new_page_fails("status: observed", "status: fixed-upstream", "requires a known upstream_fix")

    def test_new_page_missing_asset(self):
        self.assert_new_page_fails("escape.png", "gone.png", "missing local target")

    def test_new_page_missing_anchor(self):
        self.assert_new_page_fails("old.md)", "old.md#gone)", "missing anchor")

    def test_maker_prefix(self):
        self.write("devices/lenovo/zui.md", MODEL)
        self.assert_fails("devices/lenovo/zui.md: file names under devices/lenovo/ must start")

    def test_page_too_deep(self):
        self.write("linux/sub/deep/page.md", OLD)
        self.assert_fails("linux/sub/deep/page.md: finding paths must be")

    def test_misplaced_asset(self):
        self.write("devices/assets/x.png", "png")
        self.assert_fails("devices/assets/x.png: assets must be")

    def test_page_without_entry(self):
        (self.root / "catalog/entries/f041.yaml").unlink()
        self.assert_fails(NEW_PATH, "no catalog/entries")

    def test_duplicate_id_across_old_and_new(self):
        self.write("linux/new.md", NEW.replace("![Escape](assets/escape.png)", "").replace("../../linux/", ""))
        self.assert_entry_fails("f001.yaml", ENTRY.replace(NEW_PATH, "linux/new.md"), "duplicate finding ID: f001")

    def test_orphan_entry(self):
        self.assert_entry_fails("f042.yaml", ENTRY.replace(NEW_PATH, "linux/gone.md"), "f042.yaml: orphan entry")

    def test_two_entries_for_one_page(self):
        self.assert_entry_fails("f042.yaml", ENTRY, "already belongs to catalog/entries/f041.yaml")

    def test_entry_for_model_page(self):
        self.assert_entry_fails("f042.yaml", ENTRY.replace(NEW_PATH, MODEL_PATH), "device pages have no entry")

    def test_entry_for_old_page(self):
        self.assert_entry_fails("f042.yaml", ENTRY.replace(NEW_PATH, "linux/old.md"), "page has its own id")

    def test_entry_file_name(self):
        self.assert_entry_fails("new.yaml", ENTRY, "new.yaml: entries must be named")

    def test_entry_missing_field(self):
        self.assert_entry_fails("f041.yaml", ENTRY.replace("summary:", "#"), "entry is missing summary")

    def test_entry_unknown_field(self):
        self.assert_entry_fails("f041.yaml", ENTRY + "extra: x\n", "entry has unknown fields: extra")

    def test_entry_id_mismatch(self):
        self.assert_entry_fails("f041.yaml", ENTRY + "id: f099\n", "must match its file name")

    def test_unknown_page_kind(self):
        self.write(MODEL_PATH, MODEL.replace("kind: device", "kind: other"))
        self.assert_fails(MODEL_PATH, "only page kind")

    def test_model_page_without_model(self):
        self.write(MODEL_PATH, MODEL.replace("model: TB336FU\n", ""))
        self.assert_fails(MODEL_PATH, "needs a 'model'")

    def test_model_page_outside_devices(self):
        self.write("linux/model.md", MODEL.split("\n[")[0])
        self.assert_fails("linux/model.md: device pages belong")

    def test_stale_output(self):
        self.assert_valid()
        self.write(catalog.SOURCES_PATH, "stale\n")
        self.assert_fails("stale generated files: catalog/by-source.md")

    def page_end(self, aliases):
        self.write("catalog/entries/f041.yaml", ENTRY.replace("[zuikeyword]", aliases))
        self.assert_valid()
        return (self.root / NEW_PATH).read_text().removeprefix(NEW)

    def test_search_terms_line(self):
        line = "\n**Also searched as:** "
        self.assertEqual(self.page_end("[zuikeyword, KEY_BACK]"), f"{line}zuikeyword · `KEY_BACK`\n")
        # Terms the page has are left out, but not when they are only part of a word.
        self.assertEqual(self.page_end("[escape LEAVES, scape]"), f"{line}scape\n")
        self.assertEqual(self.page_end("[Escape]"), "")

    def test_search_terms_line_moves_to_the_end_and_stays_out_of_the_catalog(self):
        self.assert_valid()
        before = self.records()
        self.write(NEW_PATH, (self.root / NEW_PATH).read_text() + "\nLater text.\n")
        self.assert_fails("stale generated files: ", NEW_PATH)
        self.assert_valid()
        text = (self.root / NEW_PATH).read_text()
        self.assertEqual(text, NEW + "\nLater text.\n\n**Also searched as:** zuikeyword\n")
        self.assertEqual(before[1]["aliases"], self.records()[1]["aliases"])
        self.assertEqual(self.records()[1]["search_text"].count("zuikeyword"), 1)

    def patch_series(self, count, page=NEW_PATH):
        patches = [{"file": f"mesa/p{i}.patch", "page": page} for i in range(count)]
        for patch in patches:
            self.write(f"patches/{patch['file']}", "diff\n")
        self.write("patches/mesa.series.json", json.dumps({"patches": [*patches, {"file": "mesa/unnamed.patch"}]}))
        self.write("patches/README.md", "# Patches\n\n## Mesa, built here\n\n[series](mesa.series.json)\n")

    def test_patch_links_come_before_the_search_terms_and_go_when_unnamed(self):
        self.assert_valid()
        before = self.records()
        self.patch_series(2)
        self.assert_fails("stale generated files: ", NEW_PATH)
        self.assert_valid()
        self.assert_valid()  # idempotent
        link = "[p{0}](<../../patches/mesa/p{0}.patch>)"
        line = f"**Patches from xp:** {link.format(0)} · {link.format(1)}"
        self.assertEqual((self.root / NEW_PATH).read_text(), f"{NEW}\n{line}\n\n**Also searched as:** zuikeyword\n")
        self.assertEqual(self.records(), before)
        self.patch_series(0)
        self.assert_valid()
        self.assertEqual((self.root / NEW_PATH).read_text(), f"{NEW}\n**Also searched as:** zuikeyword\n")

    def test_many_patches_link_the_list(self):
        self.patch_series(catalog.MAX_PATCH_LINKS + 1)
        self.assert_valid()
        self.assertIn("**Patches from xp:** [7 in Mesa, built here](<../../patches/README.md#mesa-built-here>)\n",
                      (self.root / NEW_PATH).read_text())

    def test_patches_name_a_finding_and_exist(self):
        self.patch_series(1, page=MODEL_PATH)
        self.assert_fails("its page is no finding", MODEL_PATH)
        self.patch_series(1)
        (self.root / "patches/mesa/p0.patch").unlink()
        self.assert_fails("no such patch: mesa/p0.patch")


if __name__ == "__main__":
    unittest.main()
