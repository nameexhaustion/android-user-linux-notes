"""Figures for faults seen on a screen whose pages had none, in several folders. Run: python3 figures/gaps.py"""
import random

from figlib import *

BAD, GOOD = TONE["bad"][2], TONE["good"][2]
BAR, EDGE = "#DDE3EA", "#8A9099"
FW, FH = 236, 150  # a frame of a strip

# Outlines from Noto Sans CJK SC (SIL Open Font License 1.1), 1000 units per em, so that the figure needs no font.
HANZI = {
    "你": (1000, "M449 412C421 292 373 173 311 96C329 86 361 66 375 55C436 138 490 265 522 397ZM758 397C813 291 863 150 879 58L951 83C934 175 883 313 826 419ZM466 836C432 689 375 545 300 452C318 441 348 416 361 404C397 451 430 511 459 577H612V11C612 -2 607 -5 595 -5C581 -6 538 -7 490 -5C501 -26 513 -59 517 -81C579 -81 623 -78 650 -66C677 -53 686 -31 686 11V577H875C867 526 858 473 851 436L915 424C928 478 946 565 959 638L908 650L895 647H487C508 702 526 760 540 819ZM264 836C208 684 115 534 16 437C30 420 51 381 58 363C93 399 127 441 160 487V-78H232V600C271 669 307 742 335 815Z"),
    "好": (1000, "M64 292C117 257 174 214 226 171C173 83 105 20 26 -19C42 -33 64 -61 73 -79C157 -32 227 32 283 121C325 82 362 43 386 10L437 73C410 108 369 149 321 190C375 302 410 445 426 626L380 638L367 635H221C235 704 247 773 255 835L181 840C174 777 162 706 149 635H41V565H135C113 462 88 364 64 292ZM348 565C333 436 303 327 262 238C224 267 185 295 147 321C167 392 188 478 207 565ZM661 531V415H429V344H661V10C661 -4 656 -9 640 -10C624 -10 569 -10 510 -9C520 -29 533 -60 537 -80C616 -81 664 -79 695 -68C727 -56 738 -35 738 9V344H960V415H738V513C809 574 881 658 930 734L878 771L860 766H474V697H809C769 639 713 573 661 531Z"),
}


def hanzi(s, x, y, size, fill=INK):
    return "".join(at(x + i * size, y, path(HANZI[c][1], fill), size / 1000, -size / 1000) for i, c in enumerate(s))


def frame(w, h, body, r=16):
    return clip(0, 0, w, h, body, r) + rect(0, 0, w, h, "none", r, EDGE)


def shade(w, h, opacity, fill="#000"):
    return rect(0, 0, w, h, fill, extra=f'opacity="{opacity:g}"')


def soft(body, sd):
    i = uid()
    return (f'<filter id="{i}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{sd:g}"/></filter>'
            f'<g filter="url(#{i})">{body}</g>')


def fade(body, opacity):
    return f'<g opacity="{opacity:g}">{body}</g>'


def smile(x, y, r):
    return (circle(x, y, r, "#FFCC33", "#D99A00", r * .1) + circle(x - r * .36, y - r * .2, r * .13, INK) + circle(x + r * .36, y - r * .2, r * .13, INK)
            + path(f"M{x-r*.48:g} {y+r*.22:g}Q{x:g} {y+r*.8:g} {x+r*.48:g} {y+r*.22:g}", stroke=INK, sw=r * .14))


def heart(x, y, r):
    return at(x, y, path("M0 9L-9 -1A5.2 5.2 0 0 1 0 -7A5.2 5.2 0 0 1 9 -1Z", "#D9483B"), r / 9)


def box(x, y, h):
    """The empty box drawn for a missing character. y is the baseline."""
    return rect(x + 2, y - h * .82, h * .62, h * .86, "none", 1, INK, 2)


def trio(parts, w, h, alt):
    """Three panels. parts: (body, chip label, kind)."""
    out = "".join(chip(PAD + i * (w + GAP), PAD, label, kind) + at(PAD + i * (w + GAP), PAD + 54, body) for i, (body, label, kind) in enumerate(parts))
    return svg(PAD * 2 + w * 3 + GAP * 2, PAD * 2 + 54 + h, out, alt)


# ---- Linux: text

def chat(ok):
    b = rect(0, 0, 110, 230, PANEL) + lines(16, 20, [70, 58, 76, 50], 28, 9)
    for i, (name, c) in enumerate((("Ana", "#146C2E"), ("Ben", "#A142F4"), ("Ana", "#146C2E"))):
        y = 16 + i * 68
        b += circle(142, y + 20, 16, c) + text(170, y + 14, name, 16, c, 600)
    b += text(170, 56, "Good morning", 21) + text(170, 192, "See you at 5", 21)
    if ok:
        b += smile(334, 49, 12) + heart(363, 50, 12) + hanzi("你好", 170, 124, 23) + smile(236, 116, 12) + smile(318, 185, 12)
    else:
        b += box(325, 56, 22) + box(345, 56, 22) + box(170, 124, 22) + box(190, 124, 22) + box(218, 124, 22) + box(306, 192, 22)
    return window(PW, 266, b, "Chat")


save("linux/fex-and-wine/assets/x86-app-emoji-boxes.svg", pair(
    chat(False), chat(True), 266, "Fonts missing", "Fonts found",
    "The same chat twice. On the left every emoji and Chinese character is an empty box. On the right they are drawn."))


def typed(ok):
    b = text(28, 52, "New message", 22, INK, 500) + rect(28, 74, PW - 56, 62, SURFACE, 10, PRIMARY, 2.5)
    b += text(46, 114, "café", 27) + hanzi("你好", 112, 114, 27) + (smile(192, 105, 14) if ok else box(178, 114, 28))
    x = 216 if ok else 206
    return browser(PW, 240, b + rect(x, 88, 2.5, 34, PRIMARY), "Messages")


save("linux/x11-and-wayland/assets/emoji-typed-as-box.svg", pair(
    typed(False), typed(True), 240, "Sent as a key", "Sent as text",
    "The same text field twice. An accented word and two Chinese characters arrive in both. The emoji after them is an empty box on the left and a smiling face on the right."))


# ---- Linux: windows and dialogs

def buttons(ok):
    page = lines(24, 74, [300, 380, 340, 396, 260], 24) + rect(24, 22, 180, 28, PRIMARY_BOX, 8)
    b = window(PW, 220, at(0, 16, page), "Example page", barh=52, controls=False)
    for i, d in enumerate(("M-6 5H6", "M-6 -6H6V6H-6Z", "M-6 -6L6 6M6 -6L-6 6")):
        if ok or i == 2:
            b += circle(PW - 108 + i * 40, 26, 15, "#C9D1DB") + at(PW - 108 + i * 40, 26, path(d, stroke=INK, sw=2.2))
    return b + ("" if ok else rect(PW - 128, 8, 76, 36, "none", 18, BAD, 2.5, 'stroke-dasharray="6 6"'))


save("linux/x11-and-wayland/assets/title-bar-only-close.svg", pair(
    buttons(False), buttons(True), 220, "No D-Bus address", "Address set",
    "The same window twice. On the left its title bar has only a close button, and a dashed line marks where two are missing. On the right it has minimize, maximize and close."))


def keyring(front):
    s = browser(PW, 290, "", "Loading…")
    x, y, w, h = 84, 104, 280, 156
    if front:
        s += clip(0, 0, PW, 290, shade(PW, 290, .28), 16)
        s += (rect(x, y, w, h, SURFACE, 22) + text(x + 22, y + 40, "New keyring", 21, INK, 500) + lines(x + 22, y + 58, [220, 160], 18, 8)
              + rect(x + 22, y + 104, 110, 34, "none", 17, OUTLINE) + rect(x + 148, y + 104, 110, 34, PRIMARY, 17)
              + text(x + 77, y + 127, "Cancel", 16, PRIMARY, 500, "middle") + text(x + 203, y + 127, "Continue", 16, "#fff", 500, "middle"))
    else:
        s += rect(x, y, w, h, "#F6F8FB", 22, EDGE, 2.5, 'stroke-dasharray="8 8"')
        s += text(x + w / 2, y + 74, "The dialog is here,", 18, QUIET, 500, "middle") + text(x + w / 2, y + 100, "behind the window", 18, QUIET, 500, "middle")
    return s


save("linux/apps/assets/chrome-loading-hidden-dialog.svg", pair(
    keyring(False), keyring(True), 290, "Dialog hidden", "Dialog in front",
    "A browser window twice, with a tab that says Loading and an empty page. On the left a dashed outline shows where a dialog lies unseen behind the window. On the right the dialog, about a new keyring, is in front."))


NIGHT, NIGHT2, PALE = "#1E2126", "#2D3138", "#E3E6EA"


def notes(dark):
    w, h = 330, 196
    bg, side, bar, ink, ln = (NIGHT, NIGHT2, "#373C44", PALE, "#6B727C") if dark else (SURFACE, PANEL, BAR, INK, "#C7CDD6")
    b = rect(0, 0, 86, h, side) + lines(14, 18, [56, 44, 60, 38], 22, 7, ln) + text(104, 34, "Shopping", 20, ink, 500) + lines(104, 52, [190, 160, 200, 120], 22, 8, ln)
    return window(w, h, b, "Notes", bar, ink, bg)


def darkdesk(dark):
    s = landscape(PW, 280, "dusk") + shade(PW, 280, .6, "#0B0D12") + rect(0, 0, PW, 26, "#15171B") + text(14, 19, "21:40", 15, PALE, 500)
    s += rect(0, 250, PW, 30, "#15171B") + "".join(rect(146 + i * 34, 255, 20, 20, c, 6) for i, c in enumerate((PRIMARY, "#E8710A", "#146C2E", "#A142F4", "#5F6368")))
    return frame(PW, 280, s + at(59, 40, notes(dark)))


save("linux/apps/assets/app-stays-light-in-dark-mode.svg", pair(
    darkdesk(False), darkdesk(True), 280, "App stays light", "App follows",
    "A dark desktop with a notes window, twice. On the left the window is still white. On the right it is dark like the rest."))


def opener(dark):
    bg, bar, ink, ln = (NIGHT, "#373C44", PALE, "#8A929D") if dark else (SURFACE, BAR, INK, "#B4BBC6")
    b = ""
    for i, (n, c) in enumerate((("Documents", "#5C8DB8"), ("Music", "#A142F4"), ("Pictures", "#E8A33D"))):
        b += rect(18, 14 + i * 32, 24, 18, c, 4) + text(54, 29 + i * 32, n, 17, ink) + rect(210, 20 + i * 32, 56, 7, ln, 3.5)
    b += rect(192, 116, 90, 32, PRIMARY, 16) + text(237, 138, "Open", 16, "#fff", 500, "middle") + text(140, 138, "Cancel", 16, "#A8C7FA" if dark else PRIMARY, 500, "middle")
    return window(300, 196, b, "Open file", bar, ink, bg)


def withpicker(dark):
    app = rect(0, 0, 96, 260, PANEL) + lines(16, 20, [60, 48, 66], 24, 8) + lines(116, 20, [300, 260, 310, 240, 290, 270, 310, 220], 26, 9)
    return window(PW, 290, app, "Editor") + rect(82, 60, 316, 212, "#000", 20, extra='opacity=".12"') + at(90, 66, opener(dark))


save("linux/x11-and-wayland/assets/file-picker-stays-dark.svg", pair(
    withpicker(True), withpicker(False), 290, "Picker stays dark", "Picker is light too",
    "A light editor window with its Open file window in front, twice. On the left the Open file window is dark. On the right it is light like the editor."))


def prompt(state):
    """Measured: a window of 1066 x 621 with a dialog of 400 x 621, then 400 x 133."""
    w, k = 340, 340 / 1066
    h = 621 * k
    b = rect(0, 0, w, h, "#CBD3DE")
    dw = 400 * k
    dh = h if state == "tall" else 133 * k
    x, y = (w - dw) / 2, (h - dh) / 2
    if state == "dot":
        b += circle(w / 2, h / 2, 2.5, INK) + circle(w / 2, h / 2, 17, "none", BAD, 3)
    else:
        b += rect(x, y, dw, dh, SURFACE, 5, EDGE) + lines(x + 10, y + 9, [82, 60], 10, 5) + rect(x + dw - 46, y + 28, 36, 10, PRIMARY, 5)
    return frame(w, h, b, 12)


save("linux/x11-and-wayland/assets/gtk-dialog-dot-or-tall.svg", trio(
    [(prompt("dot"), "Only a dot", "bad"), (prompt("tall"), "Far too tall", "bad"), (prompt("right"), "Right size", "good")], 340, 621 * 340 / 1066,
    "The same dialog three times in the middle of a window. First it is a single dot, marked with a ring. Then it is as tall as the window and mostly empty. Last it is a small box that fits its contents."))


def editor():
    b = rect(0, 0, 100, 240, PANEL) + lines(14, 18, [66, 50, 72, 58, 44], 24, 8)
    for i, (t, c) in enumerate((("def area(w, h):", "#0B57D0"), ("    # in metres", "#146C2E"), ("    return w * h", "#A142F4"), ("", INK), ("print(area(3, 4))", "#B3261E"))):
        b += text(116, 34 + i * 30, str(i + 1), 17, "#9AA0A6", mono=True) + text(144, 34 + i * 30, t, 18, c, 500, mono=True)
    return clip(0, 0, PW, 270, rect(0, 0, PW, 270, SURFACE) + rect(0, 0, PW, 34, BAR) + text(14, 23, "Code editor", 16, INK, 500) + at(0, 34, b))


save("linux/x11-and-wayland/assets/electron-black-strips.svg", pair(
    rect(0, 0, PW, 270, "#000") + clip(0, 0, PW * .967, 270 * .967, at(0, 0, soft(editor(), .9), .967)), editor() + rect(0, 0, PW, 270, "none", 0, EDGE), 270, "Scale 0.967", "Scale 1",
    "The same code editor twice. On the left its text is soft, and a black strip runs down the right edge and along the bottom. On the right it is sharp and fills its window."))


def about(bar):
    b = ""
    for i, (n, p) in enumerate((("ubuntu-26.04.iso", 210), ("holiday-map.zip", 130), ("lecture-3.webm", 260), ("fonts.tar", 90))):
        b += text(20, 34 + i * 58, n, 17) + rect(20, 44 + i * 58, 400, 8, PANEL, 4) + rect(20, 44 + i * 58, p, 8, "#7FA6DB", 4)
    s = window(PW, 290, b, "Downloads") + clip(0, 0, PW, 290, at(0, 36, shade(PW, 254, .14)), 16)
    h = 160 if bar else 124
    d = circle(44, 44, 22, PRIMARY) + path("M44 33V52M36 45L44 53L52 45", stroke="#fff", sw=3.5) + text(82, 42, "Downloader 5", 20, INK, 500) + lines(82, 56, [150, 120], 18, 8) + lines(22, 98, [210], h=8)
    s += rect(82, 92, 284, h + 6, "#000", 14, extra='opacity=".12"')
    if bar:
        return s + at(86, 92, window(276, h, d, "About", r=12))
    return s + at(86, 92, rect(0, 0, 276, h, SURFACE, 4, EDGE) + d)


save("linux/x11-and-wayland/assets/qt-dialog-no-title-bar.svg", pair(
    about(False), about(True), 290, "No title bar", "Title bar and close",
    "A download program with its About dialog in front, twice. On the left the dialog is a bare box with nothing to close it. On the right it has a title bar with a close button."))


def files(w, h, title):
    b = rect(0, 0, w * .26, h, PANEL) + lines(14, 20, [w * .17, w * .13, w * .18], 24, 8)
    for i in range(int((h - 92) // 32)):
        b += rect(w * .26 + 16, 14 + i * 32, 22, 18, "#5C8DB8", 4) + rect(w * .26 + 48, 19 + i * 32, w * (.3, .42, .24, .36, .3)[i % 5], 8, "#C7CDD6", 4)
    return window(w, h, b + rect(w - 100, h - 78, 84, 30, PRIMARY, 15) + text(w - 58, h - 57, "Open", 16, "#fff", 500, "middle"), title)


def assistant():
    b = rect(0, 0, 96, 260, PANEL) + lines(16, 20, [60, 48, 66], 24, 8) + lines(120, 24, [280, 240, 260], 22, 9)
    return window(PW, 290, b + rect(116, 202, 316, 38, SURFACE, 19, OUTLINE, 2) + text(136, 227, "+  Upload", 17, PRIMARY, 500), "Assistant")


def chooser(own):
    if not own:
        return assistant() + clip(0, 0, PW, 290, at(0, 36, shade(PW, 254, .2)), 16) + at(74, 56, files(300, 172, "Open file"))
    back = at(0, 0, assistant(), .62) + clip(0, 0, PW * .62, 180, shade(PW * .62, 180, .35, "#5F6368"), 10)
    return (rect(0, 0, PW, 290, "#D5DAE3", 16) + at(14, 14, back) + at(118, 82, files(316, 194, "Open file"))
            + text(24, 226, "App: no", 17, TONE["bad"][1], 500) + text(24, 248, "reaction", 17, TONE["bad"][1], 500))


save("linux/x11-and-wayland/assets/file-chooser-own-window.svg", pair(
    chooser(True), chooser(False), 290, "A separate window", "Inside its app",
    "An app and its Open file window, twice. On the left they are two separate windows, and the app is greyed out and doesn't react. On the right the Open file window lies in front of the app, inside its window."))


# ---- Cameras. Every colour goes through the same change, so the pictures show what the fault does to each brightness.

def tone(colour, f):
    return "#" + "".join(f"{max(0, min(255, round(f(int(colour[i:i+2], 16))))):02X}" for i in (1, 3, 5))


def linear(v):
    v /= 255
    return v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4


def srgb(v):
    return 255 * (v * 12.92 if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055)


def room(f, wall, wood, skin, shirt, hair, lamp, glow):
    c = lambda x: tone(x, f)
    b = rect(0, 0, PW, 270, c(wall)) + rect(26, 60, 120, 8, c(wood)) + rect(26, 130, 120, 8, c(wood))
    for i, (w, h) in enumerate(((14, 40), (11, 46), (16, 36), (12, 44), (15, 40))):
        b += rect(34 + i * 20, 60 - h, w, h, c(tone(wood, lambda v, i=i: v + (i % 3) * 7 - 4))) + rect(40 + i * 20, 130 - h + 6, w, h - 6, c(tone(wood, lambda v, i=i: v + (i % 2) * 9 - 6)))
    b += circle(384, 76, 58, c(glow)) + path("M360 88L372 48H396L408 88Z", c(lamp)) + rect(381, 88, 6, 182, c(wood))
    b += path("M132 270C134 214 176 200 224 200C272 200 314 214 316 270Z", c(shirt)) + rect(206, 170, 36, 40, c(skin), 12)
    b += path("M178 132C172 76 196 58 226 58C258 58 278 80 270 134Z", c(hair)) + f'<ellipse cx="224" cy="134" rx="38" ry="48" fill="{c(skin)}"/>'
    b += path("M184 120C190 84 214 88 262 112C262 74 240 70 222 70C200 70 182 84 184 120Z", c(hair))
    b += circle(210, 132, 4, c("#241A16")) + circle(239, 132, 4, c("#241A16")) + path("M210 156Q224 167 239 156", stroke=c("#6A3A30"), sw=3)
    return frame(PW, 270, b)


def washed(v):
    """Full-range brightness read as limited range, 16 to 235. Used twice, to be seen at a small size."""
    return max(0, min(255, (v - 16) * 255 / 219))


DIM = dict(wall="#3B3842", wood="#211B19", skin="#A8836E", shirt="#3D5670", hair="#17130F", lamp="#F2E4BE", glow="#5C5244")
LIT = dict(wall="#7C7884", wood="#5A4638", skin="#D3A88F", shirt="#5F86AE", hair="#3A2C24", lamp="#FFF3CF", glow="#A89A82")
save("linux/apps/assets/webcam-dark-areas-black.svg", pair(
    room(lambda v: washed(washed(v)), **DIM), room(lambda v: v, **DIM), 270, "Shadows turn black", "Shadows visible",
    "A person in a dim room, twice. On the left the wall is almost black and the shelf and books behind the person can hardly be seen. On the right they can."))
save("android/video/assets/camera-dark-fixed-rate.svg", pair(
    room(lambda v: srgb(linear(v) / 2), **LIT), room(lambda v: v, **LIT), 270, "Fixed 30 fps", "15 to 30 fps",
    "A person in a room, twice. On the left, at a fixed 30 frames a second, the picture is dark. On the right, at 15 to 30 frames a second, it is much brighter."))


# ---- Android: windows and keyboards

def keys(w, h):
    b, k = rect(0, 0, w, h, "#D5DAE3"), w / 236
    for r, n in enumerate((10, 9, 7)):
        x0 = (w - n * 22.4 * k) / 2
        b += "".join(rect(x0 + (i * 22.4 + 1.5) * k, 6 + r * 17, 19.4 * k, 14, SURFACE, 3) for i in range(n))
    return b + rect(w * .26, h - 18, w * .48, 13, SURFACE, 3)


def kb(app, up, fill="#000"):
    """app: height of the app's picture. up: the keyboard is shown."""
    h = FH if app == "full" else 78
    b = rect(0, 0, FW, FH, fill) + rect(0, 0, FW, h, SURFACE) + rect(0, 0, FW, 22, BAR) + text(10, 16, "Chat", 14, INK, 500)
    b += rect(10, 32, 120, 14, PANEL, 7) + rect(96, 50 if h < 100 else 54, 130, 14 if h > 100 else 0, PRIMARY_BOX, 7)
    if h > 100:
        b += rect(10, 76, 96, 14, PANEL, 7) + rect(110, 98, 116, 14, PRIMARY_BOX, 7)
    b += rect(10, h - 27, FW - 20, 21, SURFACE, 10.5, PRIMARY, 2)
    return b + (at(0, 78, keys(FW, 72)) if up else "")


save("android/windows-and-input/assets/keyboard-black-band.svg", strip(
    [(kb("full", False), None, "Tap the text field"), (kb("small", False), "bad", "Black, about 250 ms"), (kb("small", True), None, "Keyboard is there"), (kb("small", True), None, "Typing"),
     (kb("full", False), "good", "Tap the text field"), (kb("full", False), "good", "App keeps its size"), (kb("full", True), "good", "Keyboard covers it"), (kb("small", True), "good", "App shrinks")],
    FW, FH, 4,
    "Eight numbered frames of a chat app in which the keyboard opens. When the app shrinks at once, its lower half is black in frame 2 until the keyboard arrives. When it shrinks last, there is no black.",
    [("App shrinks first", "bad", 0), ("App shrinks last", "good", 4)]))


def statusbar(black):
    bar, ink = ("#000", "#fff") if black else ("#CFE3D6", INK)
    s = rect(0, 0, PW, 270, SURFACE) + rect(0, 32, PW, 48, "#CFE3D6") + text(18, 63, "Garden plan", 20, INK, 500) + lines(18, 102, [380, 350, 400, 300, 370, 330, 390], 24, 9)
    s += rect(0, 0, PW, 32, bar) + text(16, 22, "10:24", 16, ink, 500)
    s += path(f"M{PW-78} 23h18v-15z", ink) + rect(PW - 46, 10, 26, 13, "none", 3, ink, 1.8) + rect(PW - 43, 13, 16, 7, ink, 1)
    s += rect(84, 128, 280, 116, "#000", 24, extra='opacity=".12"') + rect(84, 124, 280, 116, SURFACE, 22, OUTLINE) + text(106, 162, "Open beside this app?", 19, INK, 500)
    s += text(256, 214, "No", 17, PRIMARY, 500, "middle") + rect(286, 192, 60, 34, PRIMARY, 17) + text(316, 214, "Yes", 17, "#fff", 500, "middle")
    return frame(PW, 270, s)


save("android/windows-and-input/assets/status-bar-black-prompt.svg", pair(
    statusbar(True), statusbar(False), 270, "Bar turns black", "Bar keeps its colour",
    "An app with a small prompt in front, twice. On the left the status bar above the app is black with white icons. On the right it has the same green as the app's top bar."))


def pad(opacity):
    s = rect(0, 0, PW, 270, SURFACE) + rect(0, 0, PW, 150, "#fff") + landscape(PW, 270)
    s += "".join(rect(30 + i * 100, 40, 86, 30, INK, 6) for i in range(4)) + "".join(rect(60 + i * 90, 150, 60, 60, c, 12) for i, c in enumerate((BAD, PRIMARY, GOOD, INK)))
    p = rect(48, 26, 352, 218, PANEL, 22, EDGE, 2) + rect(66, 44, 316, 136, SURFACE, 14) + rect(66, 192, 152, 36, "#CBD3DE", 12) + rect(230, 192, 152, 36, "#CBD3DE", 12)
    p += text(224, 118, "Trackpad", 22, QUIET, 500, "middle")
    return frame(PW, 270, s + fade(p, opacity))


save("android/windows-and-input/assets/overlay-looks-faded.svg", pair(
    pad(.8), pad(1), 270, "Only 80% opaque", "Fully opaque",
    "A floating trackpad over a picture, twice. On the left the hills and coloured squares behind it show through. On the right it is solid."))


def glass(blurred):
    w, h = 300, 190
    b = landscape(w, h, "mint")
    b += "".join(rect(200 + (i % 2) * 44, 20 + i // 2 * 48, 32, 32, c, 9) for i, c in enumerate((PRIMARY, "#E8710A", "#A142F4", BAD)))
    t = "".join(text(16, 58 + i * 27, s, 17, INK, 500, mono=True) for i, s in enumerate(("$ date", "Mon 21 Oct 14:05", "$ ls", "music  notes")))
    g = (soft(b, 9) + shade(w, h, .55, "#fff")) if blurred else rect(0, 0, w, h, "#F1F3F6")
    return g + shade(w, 30, .12, "#5F7285") + text(14, 21, "Terminal", 15, INK, 500) + at(0, 8, t)


save("android/windows-and-input/assets/window-blur-turns-off.svg", strip(
    [(glass(True), None, "Blurred background"), (glass(False), "bad", "Too hot: opaque"), (glass(True), None, "Cooler: blurred again")], 300, 190, 3,
    "Three numbered frames of a terminal window. In frames 1 and 3 soft colours from behind it show through. In frame 2 it is a flat, solid grey."))


# ---- Monitors that go black

def monitor(black, moved=0, cam=None):
    """A monitor. cam: None, or whether the tablet in front of it shows its camera."""
    w, h = (FW, FH)
    b = rect(0, 0, w, h, PANEL) + rect(98, 122, 40, 14, "#9AA0A6") + rect(76, 134, 84, 7, "#9AA0A6", 3)
    page = rect(0, 0, 196, 106, SURFACE) + rect(0, 0, 196, 16, BAR) + at(10, 24 - moved, landscape(80, 48, "mint") + lines(92, 4, [82, 70, 78], 14, 6) + lines(0, 60, [170, 150, 172, 140, 160], 14, 6)) + rect(0, 0, 196, 16, BAR)
    b += rect(14, 8, 208, 116, "#3C4043", 7) + at(20, 13, clip(0, 0, 196, 106, rect(0, 0, 196, 106, "#000") if black else page))
    if cam is not None:
        b += rect(8, 80, 92, 64, "#5F6368", 8) + at(13, 85, clip(0, 0, 82, 54, (landscape(82, 54, "dusk") + circle(41, 44, 6, "#fff", "#1F1F1F", 1.5)) if cam else rect(0, 0, 82, 54, "#CFE0F5") + "".join(rect(10 + i * 18, 34, 12, 12, c, 4) for i, c in enumerate((PRIMARY, GOOD, "#E8710A", BAD))), 4))
    return b


save("hardware/displays/assets/monitor-black-on-mode-change.svg", strip(
    [(monitor(False), None, "Page is still"), (monitor(True), "bad", "Scroll starts: black"), (monitor(False, 26), None, "Page moves"), (monitor(True), "bad", "Scroll ends: black")], FW, FH, 4,
    "Four numbered frames of a monitor with a web page. The whole monitor is black in frame 2, when scrolling starts, and in frame 4, when it ends."))
save("devices/honor/assets/monitor-black-camera.svg", strip(
    [(monitor(False, cam=False), None, "120 Hz"), (monitor(True, cam=True), "bad", "Camera opens: black"), (monitor(False, cam=True), None, "60 Hz"), (monitor(True, cam=False), "bad", "Closes: black")], FW, FH, 4,
    "Four numbered frames of a monitor behind a tablet. The monitor goes black when the camera opens on the tablet, comes back at 60 hertz, and goes black again when the camera closes."))


# ---- Honor

def handle(clear):
    """The top of one half of a split, 1500 pixels wide. Measured: a pill of 150 x 80 pixels at the middle of the top."""
    k = PW / 1500
    top = 80 * k if clear else 0
    b = rect(0, 0, PW, 220, SURFACE) + rect(0, 0, PW, top + 44, BAR)
    for i, n in enumerate(("Mail", "Calendar", "Tasks")):
        x = 10 + i * 144
        b += (rect(x, top + 6, 138, 38, SURFACE, 10) if i == 1 else "") + text(x + 69, top + 28, n, 18, INK, 500, "middle")
    b += lines(20, top + 66, [380, 340, 400, 300, 370, 330], 24, 9)
    return frame(PW, 220, b + rect((PW - 150 * k) / 2, 0, 150 * k, 80 * k, "#2D2F31", 80 * k / 2) + rect(PW / 2 - 12, 40 * k - 2, 24, 4, "#fff", 2))


save("devices/honor/assets/split-handle-covers-tab.svg", pair(
    handle(False), handle(True), 220, "Handle on the tab", "Room left for it",
    "The top of an app in split screen, twice. On the left a dark pill lies over the name of the middle tab. On the right the app starts lower and the pill lies above the tabs."))


def maxed(bar):
    b = landscape(PW, 260) + shade(PW, 260, .55, "#17191F") if not bar else rect(0, 0, PW, 260, "#23262D")
    for i, (t, c) in enumerate((("$ ls", "#F1F3F4"), ("Documents  Music  Pictures", "#A8D3F5"), ("$ _", "#F1F3F4"))):
        b += text(18, 96 + i * 32, t, 19, c, 500, mono=True)
    if bar:
        b += rect(0, 0, PW, 44, "#E9EDF3") + text(18, 28, "Terminal", 17, INK, 500)
        b += "".join(at(PW - 116 + i * 42, 22, path(d, stroke=INK, sw=2.2)) for i, d in enumerate(("M-6 5H6", "M-7 -2H3V7H-7ZM-3 -2V-6H7V3H3", "M-6 -6L6 6M6 -6L-6 6")))
    return frame(PW, 260, b + cursor(224, 10, 1.1))


save("devices/honor/assets/no-title-bar-see-through.svg", pair(
    maxed(False), maxed(True), 260, "See-through: no bar", "Opaque: bar appears",
    "A maximized terminal with the mouse pointer at the top edge, twice. The see-through one shows no title bar. The opaque one shows a bar with minimize, restore and close."))


# ---- Lenovo

K = PW / 3840
SH = 2560 * K


def stale(fixed):
    """Measured on a 3840 x 2560 screen: the old frame of 2560 x 1920, the content of 420 x 260 in it, the window of 420 x 358."""
    s = landscape(PW, SH, "mint")
    w, h, cap = 420 * K, 358 * K, 98 * K
    x, y = ((PW - w) / 2, (SH - h) / 2) if fixed else (640 * K, 320 * K)
    fw, fh = (w, h) if fixed else (2560 * K, 1920 * K)
    s += "".join(rect(x - i, y - i + 3, fw + 2 * i, fh + 2 * i, "#000", 5 + i, extra='opacity=".07"') for i in (3, 6, 9))
    s += rect(x, y, fw, fh, "#F4F6F9", 5) + rect(x, y, w, cap, BAR, 4)
    s += at(x, y + cap, clip(0, 0, w, h - cap, rect(0, 0, w, h, PRIMARY_BOX) + lines(6, 7, [34, 26, 30], 8, 4, PRIMARY)))
    return frame(PW, SH, s, 14)


save("devices/lenovo/assets/old-frame-stays.svg", pair(
    stale(False), stale(True), SH, "Old frame stays", "After a drag",
    "A small window on a tablet's desktop, twice. On the left it sits in the corner of a large blank rectangle with a shadow. On the right only the small window is there."))


def split(wrong):
    w, h = PW, 270
    half = (w - 8) / 2

    def app(name, c, body):
        return rect(0, 0, half, h, SURFACE) + rect(0, 0, half, 40, c) + text(16, 26, name, 18, "#fff", 500) + at(0, 40, clip(0, 0, half, h - 40, body))
    mail = app("Mail", "#5C8DB8", "".join(circle(28, 30 + i * 44, 12, "#C7CDD6") + lines(50, 22 + i * 44, [140, 100], 14, 7) for i in range(5)))
    maps = app("Map", GOOD, rect(0, 0, half, 230, "#DDEBDD") + path("M-5 60L90 90L230 30M70 -5L110 235M-5 180L230 150", stroke="#fff", sw=11) + circle(98, 88, 11, BAD))
    pick = rect(0, 0, half, h, PANEL) + text(16, 34, "Choose an app", 18, INK, 500) + "".join(rect(18 + i % 3 * 66, 60 + i // 3 * 70, 44, 44, c, 12) for i, c in enumerate(("#5C8DB8", GOOD, "#E8710A", "#A142F4", "#5F6368", BAD)))
    pick += rect(80, 56, 52, 52, "none", 15, PRIMARY, 3)
    left, right = (maps, pick) if wrong else (mail, maps)
    return frame(w, h, rect(0, 0, w, h, "#2D2F31") + clip(0, 0, half, h, left, 10) + at(half + 8, 0, clip(0, 0, half, h, right, 10)))


save("devices/lenovo/assets/split-opens-on-same-side.svg", pair(
    split(True), split(False), 270, "Opens on the left", "Opens on the right",
    "A split screen after the map was picked for the right half, twice. On the left the map covers the left half, where mail was, and the right half still shows the list of apps. On the right mail and the map are side by side."))


# ---- OPPO

def phone(state):
    w, h = 210, 300
    if state == "app":
        return rect(0, 0, w, h, SURFACE) + rect(0, 0, w, 60, BAR) + text(16, 46, "Recipes", 19, INK, 500) + at(16, 76, landscape(178, 90, "mint")) + lines(16, 184, [170, 150, 176, 120], 22, 9)
    b = landscape(w, h) + "".join(rect(18 + i % 4 * 46, 180 + i // 4 * 58, 34, 34, c, 10) for i, c in enumerate((PRIMARY, GOOD, "#E8710A", "#A142F4", BAD, "#5F6368", SURFACE, "#E8A33D")))
    return b + rect(22, 24, w - 44, 32, SURFACE, 16) + text(40, 45, "Search", 15, QUIET)


save("devices/oppo/assets/restored-window-gone.svg", strip(
    [(phone("app"), None, "App, full screen"), (phone("home"), "bad", "Restore: app gone"), (phone("home"), "bad", "From Recents: gone")], 210, 300, 3,
    "Three numbered frames of a phone. In frame 1 an app fills the screen. After it is told to become a floating window, and again after it is picked in Recents, only the home screen shows."))


# ---- Firefox

def shop():
    return at(24, 22, landscape(150, 104)) + lines(196, 30, [220, 180, 206, 150], 24, 9) + lines(24, 146, [390, 350], 22, 9)


save("graphics/adreno/assets/flatpak-firefox-black.svg", pair(
    frame(PW, 260, rect(0, 0, PW, 260, "#000")), browser(PW, 260, shop()), 260, "Qualcomm's driver", "Turnip driver",
    "The same browser window twice. With one graphics driver it is solid black. With the other it shows its toolbar and a page."))

ICONS = ("M9 -9L-7 0L9 9M-7 0H11", "M-9 -9L7 0L-9 9M7 0H-11", "M8 -6A10 10 0 1 0 10 3M10 -11V-4H3", "M-10 0L0 -10L10 0M-7 -2V10H7V-2",
         "M0 -11L3.4 -3.6L11 -3L5 2.4L7 10L0 6L-7 10L-5 2.4L-11 -3L-3.4 -3.6Z", "M0 -11V4M-6 -2L0 4L6 -2M-10 10H10", "M-9 -7H9M-9 0H9M-9 7H9")


def toolbar(state):
    w, h = 340, 230
    if state == "black":
        return frame(w, h, rect(0, 0, w, h, "#000"))
    b = rect(0, 0, w, h, SURFACE) + rect(0, 0, w, 40, BAR) + rect(10, 7, 150, 33, SURFACE, 9) + text(24, 29, "Example page", 16, INK, 500) + rect(0, 40, w, 56, SURFACE) + rect(0, 96, w, 1.5, OUTLINE)
    rng = random.Random(5)
    for i, d in enumerate(ICONS):
        x = 32 + i * 46
        if state == "right":
            b += at(x, 68, path(d, stroke=INK, sw=2.6))
        else:  # corners of the triangles taken from the wrong places
            for _ in range(5):
                p = [(x + rng.uniform(-19, 19), 68 + rng.uniform(-19, 19)) for _ in range(3)]
                b += path("M" + "L".join(f"{a:.1f} {c:.1f}" for a, c in p) + "Z", rng.choice((INK, INK, "#5F6368", "#9AA0A6")))
    return frame(w, h, b + at(20, 114, landscape(110, 80)) + lines(150, 122, [160, 130, 150, 100], 20, 8))


save("graphics/adreno/assets/firefox-toolbar-garbled.svg", trio(
    [(toolbar("garbled"), "Icons garbled", "bad"), (toolbar("black"), "All black", "bad"), (toolbar("right"), "Right", "good")], 340, 230,
    "The same browser window three times. First its toolbar icons are heaps of dark splinters. Then the whole window is black. Last, the icons are whole: back, forward, reload, home, star, download and menu."))


# ---- Video

def call(black):
    s = rect(0, 0, PW, 270, "#EDF1F7")
    slide = rect(0, 0, 296, 198, SURFACE) + text(20, 42, "Results", 24, INK, 500) + "".join(rect(28 + i * 50, 172 - v, 32, v, PRIMARY, 4) for i, v in enumerate((40, 64, 54, 92, 110))) + rect(20, 172, 256, 2.5, QUIET)
    s += at(12, 12, clip(0, 0, 296, 198, rect(0, 0, 296, 198, "#000") if black else slide, 12))
    for i, (bg, c) in enumerate((("#BFE8D2", "#3C7A5E"), ("#F9D9B8", "#A65A2A"), ("#D3E3FD", "#0B57D0"))):
        p = rect(0, 0, 120, 60, bg) + circle(60, 26, 13, "#C99A80") + path("M34 64C36 44 46 42 60 42C74 42 84 44 86 64Z", c)
        s += at(318, 12 + i * 69, clip(0, 0, 120, 60, p, 10))
    s += "".join(circle(172 + i * 52, 240, 18, c) for i, c in enumerate(("#C4C7C5", "#C4C7C5", BAD)))
    return frame(PW, 270, s + path("M266 243q10 -9 20 0", stroke="#fff", sw=4) + rect(168, 231, 8, 13, INK, 4) + path("M164 239a8 8 0 0 0 16 0", stroke=INK, sw=2) + rect(216, 234, 11, 12, INK, 2) + path("M229 240l6 -5v10z", INK))


save("graphics/video-codecs/assets/shared-screen-black-in-call.svg", pair(
    call(True), call(False), 270, "Shared screen black", "Shared screen shown",
    "A video call with a shared screen and three people, twice. On the left the shared screen is black while the people are visible. On the right it shows a slide with a bar chart."))


def turned(ok):
    return landscape(200, 124, "mint") + rect(18, 16, 76, 60, SURFACE, 6) + lines(26, 26, [58, 44, 52], 15, 7) if ok else rect(0, 0, 200, 124, "#000")


save("android/display-and-capture/assets/turned-copy-black.svg", strip(
    [(turned(True), "good", "Not turned"), (turned(False), "bad", "Turned 90°"), (turned(False), "bad", "Turned 180°"), (turned(False), "bad", "Turned 270°")], 200, 124, 4,
    "Four numbered tiles of the same picture. Not turned, it is right. Turned by 90, 180 or 270 degrees, it is all black."))


# ---- Android: layers and overlays

def overapp(ok):
    title = "Settings" if ok else "Drawing"
    if ok:
        b = "".join(rect(24, 16 + i * 40, 24, 24, c, 8) + rect(62, 24 + i * 40, w, 9, "#C7CDD6", 4) for i, (c, w) in enumerate((("#5C8DB8", 190), (GOOD, 150), ("#E8710A", 210))))
    else:
        b = landscape(PW, 254, "mint")
    s = window(PW, 290, b, title)
    s += rect(236, 162, 196, 114, PANEL, 18, EDGE, 2) + text(334, 260, "Trackpad", 15, QUIET, 500, "middle") + circle(326, 206, 16, PRIMARY_BOX, PRIMARY, 2.5) + path("M344 206h26m-8 -7l8 7l-8 7", stroke=PRIMARY, sw=2.5)
    return s + (cursor(180, 92, 1.7) if ok else circle(196, 114, 30, "none", BAD, 3).replace("/>", ' stroke-dasharray="7 7"/>') + text(112, 120, "no pointer", 17, INK, 500, "middle"))


save("android/windows-and-input/assets/app-pointer-hidden-by-layer.svg", pair(
    overapp(False), overapp(True), 290, "Over its own layer", "Over normal views",
    "A finger moves on a floating trackpad, twice. Over a window drawn in a layer of its own, no pointer is visible, and a dashed ring marks where it should be. Over a settings page, the pointer is there."))


def desk(dim):
    b = landscape(PW, 280) + at(20, 26, window(230, 170, lines(18, 18, [190, 160, 180, 130, 170], 22, 9), "Mail"))
    b += rect(0, 246, PW, 34, "#EEF2F8") + "".join(rect(136 + i * 38, 252, 22, 22, c, 7) for i, c in enumerate((PRIMARY, "#E8710A", GOOD, "#A142F4", "#5F6368")))
    b += at(278, 76, window(146, 116, rect(0, 0, 146, 80, "#000"), "Dark"))
    return frame(PW, 280, b + (shade(PW, 280, .66) if dim else ""))


save("android/display-and-capture/assets/floating-window-dims-screen.svg", pair(
    desk(True), desk(False), 280, "Whole screen dims", "Expected",
    "A tablet's desktop with a mail window and a small black window, twice. On the left everything on the screen is very dark. On the right the screen has its normal brightness."))


def protect(shown):
    b = rect(0, 0, PW, 280, SURFACE) + rect(0, 0, PW, 40, BAR) + text(16, 26, "Notes", 18, INK, 500) + lines(18, 60, [390, 350, 400, 310, 370, 340], 26, 9)
    row = rect(0, 236, PW, 44, "#2D2F31") + "".join(rect(8 + i * 62, 242, 56, 32, "#474B50", 8) + text(36 + i * 62, 264, k, 16, "#fff", 500, "middle") for i, k in enumerate(("Esc", "Tab", "Ctrl", "Alt", "◀", "▶", "⋯")))
    if not shown:
        return frame(PW, 280, b + row)
    b += rect(1.5, 237, PW - 3, 41, "none", 10, BAD, 2.5, 'stroke-dasharray="7 7"') + text(PW / 2, 264, "the app's key row is gone", 17, TONE["bad"][1], 500, "middle")
    b += shade(PW, 236, .25) + rect(74, 56, 300, 138, SURFACE, 24) + path("M112 80l16 6v13c0 11 -7 17 -16 21c-9 -4 -16 -10 -16 -21v-13z", GOOD) + text(142, 106, "Play Protect", 21, INK, 500)
    return frame(PW, 280, b + lines(100, 132, [230], 18, 8) + rect(272, 150, 80, 32, PRIMARY, 16) + text(312, 171, "OK", 16, "#fff", 500, "middle"))


save("android/windows-and-input/assets/overlay-hidden-by-play-protect.svg", pair(
    protect(True), protect(False), 280, "Dialog open", "Dialog closed",
    "A notes app with a floating row of keys along the bottom, twice. While a Play Protect dialog is open, the row is gone and a dashed outline marks its place. Once the dialog is closed, the row is there."))


def sharing(own):
    k = .84
    bar = rect(0, 0, 371 * k, 62 * k, SURFACE, 6, EDGE) + text(14, 32, "Sharing your screen", 16, INK, 500) + rect(176, 11, 74, 30, "#3674D5", 5) + text(213, 32, "Stop", 15, "#fff", 500, "middle") + text(280, 32, "Hide", 15, PRIMARY, 500, "middle")
    if own:
        return frame(PW, 270, rect(0, 0, PW, 270, "#D5DAE3") + at((PW - 371 * k) / 2, 109, bar))
    return browser(PW, 270, shop()) + rect(66, 205, 320, 58, "#000", 10, extra='opacity=".12"') + at((PW - 371 * k) / 2, 204, bar)


save("linux/x11-and-wayland/assets/chrome-sharing-bar-full-screen.svg", pair(
    sharing(True), sharing(False), 270, "A screen of its own", "On Chrome's window",
    "Chrome's small bar with the words Sharing your screen and the buttons Stop and Hide, twice. On the left it sits alone in an otherwise empty full-screen window. On the right it lies on Chrome's own window."))
