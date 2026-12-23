"""Shared parts for the guide's SVG figures, in a Material 3 style.

Each figure is a static SVG with no scripts, links, external fonts or embedded images, so that GitHub
and Obsidian both show it as a normal image. Titles and explanations belong in the page, not here.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONT = "Roboto, 'Google Sans Text', 'Noto Sans', system-ui, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'Roboto Mono', 'Noto Sans Mono', ui-monospace, Menlo, Consolas, monospace"

# Tones: page card, panel, raised surface, outline, text, quiet text
CARD, PANEL, SURFACE, OUTLINE, INK, QUIET = "#F8FAFD", "#E9EEF6", "#FFFFFF", "#C4C7C5", "#1F1F1F", "#444746"
PRIMARY, PRIMARY_BOX, ON_PRIMARY_BOX = "#0B57D0", "#D3E3FD", "#041E49"
TONE = {  # kind: (chip, text on chip, icon disc)
    "bad": ("#F9DEDC", "#410E0B", "#B3261E"),
    "good": ("#C4EED0", "#072711", "#146C2E"),
    "note": ("#D3E3FD", "#041E49", "#0B57D0"),
}
_uid = [0]


def uid():
    _uid[0] += 1
    return f"c{_uid[0]}"


def rect(x, y, w, h, fill, r=0, stroke=None, sw=1.5, extra=""):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{fill}"{s} {extra}/>'


def text(x, y, s, size=18, fill=INK, weight=400, anchor="start", mono=False):
    return (f'<text x="{x:g}" y="{y:g}" font-family="{MONO if mono else FONT}" font-size="{size:g}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" xml:space="preserve">{escape(s)}</text>')


def path(d, fill="none", stroke=None, sw=2.5, extra=""):
    s = f' stroke="{stroke}" stroke-width="{sw:g}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{s} {extra}/>'


def circle(x, y, r, fill, stroke=None, sw=2):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}"{s}/>'


def clip(x, y, w, h, body, r=0):
    """Draw body, showing only what is inside the rounded rectangle."""
    i = uid()
    return (f'<clipPath id="{i}"><rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}"/></clipPath>'
            f'<g clip-path="url(#{i})">{body}</g>')


def at(x, y, body, sx=1, sy=None):
    return f'<g transform="translate({x:g} {y:g}) scale({sx:g} {(sx if sy is None else sy):g})">{body}</g>'


def mark(x, y, kind, r=13):
    """Cross, tick or dot in a disc: the state must be readable without colour."""
    k = r * 0.42
    disc = circle(x, y, r, TONE[kind][2])
    if kind == "bad":
        return disc + path(f"M{x-k:g} {y-k:g}L{x+k:g} {y+k:g}M{x+k:g} {y-k:g}L{x-k:g} {y+k:g}", stroke="#fff", sw=r * .2)
    if kind == "good":
        return disc + path(f"M{x-k*1.15:g} {y+k*.05:g}L{x-k*.25:g} {y+k*.9:g}L{x+k*1.2:g} {y-k*.8:g}", stroke="#fff", sw=r * .2)
    return disc + circle(x, y, r * .32, "#fff")


def chip(x, y, label, kind, size=20):
    """State chip, 40 high. Keep the label to one to four words."""
    w = 50 + len(label) * size * .56
    return rect(x, y, w, 40, TONE[kind][0], 20) + mark(x + 21, y + 20, kind) + text(x + 42, y + 27, label, size, TONE[kind][1], 500)


# ---- Scenes. Each draws into a box at 0,0 of the given size.

def landscape(w, h, hue="day"):
    """A stand-in for a photo or a video frame. hue: day, dusk, mint, grey."""
    sky, sun, far, near, sea = {
        "day": ("#A8D3F5", "#FFE08A", "#5C8DB8", "#2F6690", "#7FC4C9"),
        "dusk": ("#F9B384", "#FFE7A6", "#A65A6A", "#5B3A63", "#D98A7B"),
        "mint": ("#BFE8D2", "#FFF1B0", "#6FA88C", "#3C7A5E", "#9AD6C3"),
        "grey": ("#D5D8DC", "#F1F1F1", "#A4A9AF", "#7B8087", "#BDC1C6"),
    }[hue]
    body = (rect(0, 0, w, h, sky) + circle(w * .76, h * .26, min(w, h) * .11, sun)
            + path(f"M0 {h*.72:g}L{w*.22:g} {h*.36:g}L{w*.4:g} {h*.6:g}L{w*.58:g} {h*.3:g}L{w:g} {h*.76:g}V{h:g}H0Z", far)
            + path(f"M0 {h*.8:g}L{w*.3:g} {h*.56:g}L{w*.62:g} {h*.82:g}L{w*.84:g} {h*.62:g}L{w:g} {h*.76:g}V{h:g}H0Z", near)
            + rect(0, h * .86, w, h * .14 + 1, sea))
    return clip(0, 0, w, h, body)


def lines(x, y, widths, gap=20, h=9, fill="#C7CDD6"):
    """Placeholder text."""
    return "".join(rect(x, y + i * gap, w, h, fill, h / 2) for i, w in enumerate(widths))


def window(w, h, body, title="", bar="#DDE3EA", ink=INK, bg=SURFACE, r=16, barh=36, controls=True):
    """An app window. body is drawn below the title bar, in a box w by h - barh."""
    dots = ""
    if controls:
        cx = w - 22
        dots = path(f"M{cx-5:g} {barh/2-5:g}l10 10m0 -10l-10 10", stroke=ink, sw=1.8) + rect(cx - 31, barh / 2 - 5, 10, 10, "none", 2, ink, 1.8)
    inner = rect(0, 0, w, h, bg) + rect(0, 0, w, barh, bar) + (text(16, barh / 2 + 6, title, 16, ink, 500) if title else "") + dots + at(0, barh, body)
    return clip(0, 0, w, h, inner, r) + rect(0, 0, w, h, "none", r, OUTLINE)


def browser(w, h, body, tab="Example page"):
    """A browser window. body is drawn below the address bar, in a box w by h - 72."""
    top = (rect(0, 0, w, 72, "#DDE3EA") + rect(12, 7, min(170, w * .5), 32, SURFACE, 10) + text(26, 28, tab, 14, INK, 500)
           + rect(0, 34, w, 38, SURFACE) + path("M26 46l-7 7l7 7M19 53h14", stroke=QUIET, sw=2) + rect(48, 41, w - 64, 24, "#EDF1F7", 12))
    return clip(0, 0, w, h, rect(0, 0, w, h, SURFACE) + top + at(0, 72, body), 16) + rect(0, 0, w, h, "none", 16, OUTLINE)


def cursor(x, y, s=1):
    return at(x, y, path("M0 0V24L6.5 18.5L10.5 27.5L14.5 25.7L10.6 17H18.5Z", "#1F1F1F", "#fff", 1.8), s)


def svg(w, h, body, alt):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}" role="img" '
            f'aria-label="{escape(alt, quote=True)}">\n' + rect(0, 0, w, h, CARD, 28) + "\n" + body + "\n</svg>\n")


def current_place(rel):
    """Pictures move with their pages: redraw one where it is now, not where it was first drawn."""
    if (ROOT / rel).exists():
        return rel
    here = [p for p in ROOT.rglob(Path(rel).name) if p.parent.name == "assets"]
    return here[0].relative_to(ROOT) if len(here) == 1 else rel


def save(rel, markup):
    rel = current_place(rel)
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(markup)


# ---- Layouts

PW, GAP, PAD = 448, 16, 24  # content width of a panel, space between panels, padding of the card


def pair(bad, good, h, bad_label="Broken", good_label="Expected", alt="", kinds=("bad", "good")):
    """Two panels, the fault on the left. bad and good are drawn in a box PW by h."""
    out = ""
    for i, (body, label) in enumerate(((bad, bad_label), (good, good_label))):
        x = PAD + i * (PW + GAP)
        out += chip(x, PAD, label, kinds[i]) + at(x, PAD + 54, body)
    return svg(PAD * 2 + PW * 2 + GAP, PAD * 2 + 54 + h, out, alt)


def strip(frames, fw, fh, cols=4, alt="", rows=None):
    """Numbered frames in reading order. frames: (body, kind or None, short note).
    rows: optional [(label, kind, first frame index)] to head a row with a chip."""
    gap, head = 14, 44
    out, y, shown = "", PAD, {i: (l, k) for l, k, i in (rows or [])}
    i = 0
    width = PAD * 2 + cols * fw + (cols - 1) * gap
    while i < len(frames):
        if i in shown:
            out += chip(PAD, y, *shown[i])
            y += 54
        n = 0
        while n < cols and i < len(frames) and not (n and i in shown):
            body, kind, note = frames[i]
            x = PAD + n * (fw + gap)
            out += at(x, y, clip(0, 0, fw, fh, body, 12))
            edge = TONE[kind][2] if kind else OUTLINE
            out += rect(x, y, fw, fh, "none", 12, edge, 4 if kind == "bad" else 1.5)
            out += rect(x, y + fh + 9, 30, 28, TONE[kind][2] if kind else "#5F6368", 14) + text(x + 15, y + fh + 29, str(i + 1), 17, "#fff", 600, "middle")
            out += text(x + 39, y + fh + 29, note, 17, INK, 500 if kind == "bad" else 400)
            i, n = i + 1, n + 1
        y += fh + head + 14
    return svg(width, y - 14 + PAD - 6, out, alt)
