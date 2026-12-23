"""Figures of the pages in android/, and one for a Lenovo model page. Run: python3 figures/android.py"""
from figlib import *

GREEN = "#00A651"


def blur(body, sd):
    """Soften body. The filter region is widened so that edges aren't cut off."""
    i = uid()
    return (f'<filter id="{i}" x="-10%" y="-20%" width="120%" height="140%"><feGaussianBlur stdDeviation="{sd:g}"/></filter>'
            f'<g filter="url(#{i})">{body}</g>')


def player(w, h, picture):
    """A video with its controls below. picture is drawn in a box w by h - 34."""
    y = h - 17
    return (rect(0, 0, w, h, "#EDF1F7") + clip(0, 0, w, h - 34, picture)
            + path(f"M14 {y-7}l11 7l-11 7Z", INK) + rect(38, y - 2, w - 54, 4, "#C4C7C5", 2)
            + rect(38, y - 2, (w - 54) * .6, 4, PRIMARY, 2) + circle(38 + (w - 54) * .6, y, 6, PRIMARY))


# ---- Video

def seek(old):
    return player(210, 130, landscape(210, 96, "day" if old else "dusk"))


save("android/video/assets/browser-seek-old-frames.svg", strip(
    [(seek(i % 2), "bad" if i % 2 else None, "Old scene" if i % 2 else "New scene") for i in range(4)]
    + [(seek(False), "good", "New scene") for _ in range(4)], 210, 130, 4,
    "Eight numbered frames after a seek. Before the fix, frames 2 and 4 show the old scene again. After it, all four show the new scene.",
    [("Before the fix", "bad", 0), ("After the fix", "good", 4)]))


def page(stale):
    """Chrome during a share. stale: None, 'picker' or 'dim'."""
    b = rect(0, 0, 210, 26, "#DDE3EA") + rect(8, 6, 74, 20, SURFACE, 6) + lines(16, 12, [48], h=7, fill=QUIET)
    b += rect(0, 26, 210, 104, SURFACE) + at(12, 38, landscape(100, 80)) + lines(124, 44, [72, 58, 72, 44], 18, 8)
    if stale:
        b += rect(0, 26, 210, 104, "#000", extra='fill-opacity="0.45"')
    if stale == "picker":
        b += (rect(30, 34, 150, 88, SURFACE, 10) + text(42, 53, "Share screen", 14, INK, 500)
              + "".join(rect(42 + i * 44, 62, 38, 26, c, 4) for i, c in enumerate((PRIMARY_BOX, "#DDE3EA", "#DDE3EA")))
              + rect(124, 97, 46, 17, PRIMARY, 8))
    return b


save("android/video/assets/chrome-picker-reversals.svg", strip(
    [(page(None), None, "Live page"), (page("picker"), "bad", "Closed picker"),
     (page(None), None, "Live page"), (page("dim"), "bad", "Its dimming")]
    + [(page(None), "good", "Live page") for _ in range(4)], 210, 130, 4,
    "Eight numbered frames of Chrome during a screen share. Before the fix, the closed picker returns in frame 2 and its dimmed "
    "background in frame 4. After it, every frame shows the live page.",
    [("Before the fix", "bad", 0), ("After the fix", "good", 4)]))


def share(t):
    """A viewer's picture of a shared game: a ball that moves on with t."""
    x, y = [(34, 92), (78, 50), (124, 70), (180, 84)][t]
    dots = "".join(circle(a, b, 3, "#fff") for a, b in [(34, 92), (78, 50), (124, 70), (180, 84)][:t])
    return landscape(210, 130) + dots + circle(x, y, 13, "#E8710A", "#fff", 3)


save("android/video/assets/discord-share-freeze.svg", strip(
    [(share(0), None, "Live")] + [(share(1), "bad" if i else None, "Same picture" if i else "Live") for i in range(3)]
    + [(share(i), "good", "Live") for i in range(4)], 210, 130, 4,
    "Eight numbered frames as a viewer sees them. In the first row a ball stops moving after frame 2 and the same picture repeats. "
    "In the second row it moves in every frame.",
    [("Share freezes", "bad", 0), ("Share keeps running", "good", 4)]))


def black_player(ok):
    return browser(PW, 330, at(24, 20, player(400, 222, landscape(400, 188, "mint") if ok else rect(0, 0, 400, 188, "#000"))), "Video")


save("android/video/assets/chrome-mali-overlay-black-video.svg", pair(
    black_player(False), black_player(True), 330, "Overlay format", "YV12 format",
    "Two Chrome windows playing the same clip. With the overlay format the picture is black while the controls still show. With YV12 it is visible."))


def desktop(ok):
    """A remote desktop drawn from tiles; 32 units stand for 64 pixels."""
    b = rect(0, 0, PW, 258, "#CFE0F5") + rect(0, 226, PW, 32, "#F1F4F9")
    b += "".join(rect(12 + i * 32, 232, 20, 20, c, 5) for i, c in enumerate((PRIMARY, "#E8710A", "#146C2E")))
    doc = lines(20, 22, [150], h=14, fill=INK) + lines(20, 54, [250, 300, 270, 310, 230, 290], 19)
    b += at(40, 20, window(368, 196, doc, "Notes", barh=30))
    if not ok:
        b += "".join(rect(x * 32, y * 32, n * 32, 32.5, "#000") for x, y, n in ((6, 1, 7), (6, 2, 7), (8, 3, 5), (8, 4, 5), (10, 5, 3)))
    return browser(PW, 330, b, "Remote desktop")


save("android/video/assets/firefox-av1-black-tiles.svg", pair(
    desktop(False), desktop(True), 330, "Black blocks", "After a refresh",
    "Two Firefox windows with the same remote desktop. In the first, black blocks with stair-shaped edges cover part of a document. "
    "In the second, the document is whole."))


def clips(ok):
    b = ""
    for i in range(4):
        x, y = 20 + (i % 2) * 210, 16 + (i // 2) * 132
        pic = landscape(198, 116, ("day", "dusk", "grey", "mint")[i]) if ok or i != 3 else rect(0, 0, 198, 116, GREEN)
        b += at(x, y, clip(0, 0, 198, 116, pic, 10) + circle(20, 96, 13, "#fff") + path("M16 89l11 7l-11 7Z", INK))
    return browser(PW, 352, b, "Video page")


save("android/video/assets/firefox-green-lower-video.svg", pair(
    clips(False), clips(True), 352, "Hardware decoding", "Hardware decoding off",
    "Two Firefox windows with the same page of four videos. With hardware decoding, one of the lower videos is solid green. Without it, all four play."))


def remote(ok):
    """A window has just closed over the middle of a document."""
    def doc():
        rows = ["Point   East   North", "P-07    7.24   31.82", "P-08    7.31   30.50", "P-09    8.62   29.18", "P-10    9.01   27.60", "P-11   10.76   26.33"]
        return (rect(0, 0, PW, 264, SURFACE) + text(24, 42, "North bank survey", 25, INK, 600)
                + "".join(text(24, 84 + i * 31, r, 19, INK, 500 if i == 0 else 400, mono=True) for i, r in enumerate(rows)))
    b = doc()
    if not ok:
        b += clip(0, 56, 330, 170, blur(doc(), 3.4))
    return window(PW, 300, b + cursor(372, 128, 1.2), "Shared screen")


save("android/video/assets/hevc-remote-text.svg", pair(
    remote(False), remote(True), 300, "After the change", "After a key frame",
    "Two views of the same shared document. In the first, the rows a window had covered are blurred while the heading and the pointer are sharp. "
    "In the second, all text is sharp."))


# ---- Display and capture

def shared(white, grey, button, label):
    g = "#%02X%02X%02X" % grey
    w, bt = "#%02X%02X%02X" % white, "#%02X%02X%02X" % button
    b = rect(0, 0, PW, 250, w, 16) + rect(32, 32, 150, 130, g, 12)
    b += lines(206, 44, [200, 176, 206, 150, 190], 25, 11, g)
    b += rect(32, 186, 150, 42, bt, 21) + text(107, 213, label, 18, w, 500, "middle")
    return b + rect(0, 0, PW, 250, "none", 16, OUTLINE)


save("android/display-and-capture/assets/remote-tint.svg", pair(
    shared((251, 202, 130), (128, 101, 66), (40, 89, 108), "Button"),
    shared((255, 255, 255), (128, 128, 128), (46, 111, 211), "Button"), 250, "Tint in the share", "Corrected",
    "The same shared page twice. With the tint, white is orange, grey is brown and a blue button is dark teal. Corrected, white is white, grey is neutral and the button is blue."))


# ---- Windows and input

def controls(x, y, ink):
    return (path(f"M{x} {y+5}h10M{x+56} {y-5}l10 10m0 -10l-10 10", stroke=ink, sw=2) + rect(x + 28, y - 5, 10, 10, "none", 2, ink, 2))


def captioned(caption, handle):
    """A floating window: the system's caption strip, then the app's own top bar."""
    bar = "#B9DDE3"
    b = rect(0, 0, PW, 250, SURFACE) + rect(0, 0, PW, 44, caption) + rect(0, 43.5, PW, 54, bar)
    b += path("M20 62h20M20 70h20M20 78h20", stroke=INK, sw=2.5) + text(58, 77, "App", 20, INK, 500)
    b += lines(24, 124, [300, 220, 270, 190], 28, 11) + handle
    return clip(0, 0, PW, 250, b, 18) + rect(0, 0, PW, 250, "none", 18, OUTLINE)


def dots(ink):
    return "".join(circle(PW / 2 + d, 22, 3.5, ink) for d in (-13, 0, 13))


save("android/windows-and-input/assets/zui-caption-black-strip.svg", pair(
    captioned("#000", dots("#fff")), captioned("#B9DDE3", dots(INK)), 250, "Black strip", "Intended",
    "Two floating windows. In the first, a black strip lies above the app's coloured top bar. In the second, the bar's colour reaches the window's top edge."))

save("android/windows-and-input/assets/dex-caption-black.svg", pair(
    captioned("#000", controls(PW - 90, 22, "#fff")), captioned("#FCFCFF", controls(PW - 90, 22, INK)), 250,
    "Transparency requested", "Request cleared",
    "Two DeX windows. With a transparent caption requested, the caption is black. With the request cleared, it is almost white."))


def parsec(ok):
    b = rect(0, 0, PW, 214, "#DCE8F5") + lines(236, 40, [170, 130, 156, 96], 26, 10, "#B7C6D8")
    b += rect(20, 18, 92, 40, PRIMARY_BOX if ok else SURFACE, 20, OUTLINE) + text(66, 44, "Menu", 18, INK, 500, "middle")
    if ok:
        b += rect(20, 66, 180, 128, SURFACE, 12, OUTLINE)
        b += "".join(text(38, 95 + i * 38, s, 18) for i, s in enumerate(("Full screen", "Settings", "Disconnect")))
    return window(PW, 250, b + cursor(92, 38, 1.15), "Parsec")


save("android/windows-and-input/assets/parsec-trackpad-tap.svg", pair(
    parsec(False), parsec(True), 250, "Released at once", "Held for 60 ms",
    "The pointer is on a menu button in both windows. With press and release at the same instant the menu stays closed. With the press held for 60 ms it is open."))


def terminal(body, bg=SURFACE, h=250):
    """A light terminal with two tabs. body is drawn below the tab row."""
    b = rect(0, 0, PW, h, bg) + rect(0, 0, PW, 46, "#DDE3EA")
    b += text(62, 30, "Tab 1", 17, QUIET, 500, "middle") + rect(116, 8, 120, 38, SURFACE, 10) + rect(116, 30, 120, 16, SURFACE)
    b += text(176, 32, "Tab 2", 17, INK, 500, "middle") + path("M254 26h14M261 19v14", stroke=INK, sw=2.2)
    return clip(0, 0, PW, h, b + at(0, 46, body), 16) + rect(0, 0, PW, h, "none", 16, OUTLINE)


def prompt(y=34):
    return text(20, y, "$", 20, INK, 500, mono=True) + rect(42, y - 17, 11, 21, INK)


save("android/windows-and-input/assets/terminal-new-tab-focus.svg", pair(
    terminal(prompt(), "#E0E0E0"), terminal(prompt()), 250, "Ctrl+Shift+T", "Tap on +",
    "Two terminals with a new tab. Opened with Ctrl+Shift+T, the whole text area is grey. Opened with a tap on the plus button, it is white."))


def menu(ok):
    b = text(20, 32, "$ ls", 19, mono=True) + text(20, 62, "notes  pictures  readme.txt  src", 19, mono=True) + prompt(92)
    m = rect(170, 14, 230, 172, "#EDF1F7", 30, OUTLINE)
    m += "".join(text(200, 50 + i * 40, s, 19) for i, s in enumerate(("New tab", "New window", "Settings", "Close")))
    if not ok:
        m += rect(170, 14, 230, 172, "#000", extra='fill-opacity="0.12"')
    return terminal(b + m)


save("android/windows-and-input/assets/terminal-menu-focus.svg", pair(
    menu(False), menu(True), 250, "Grey rectangle", "Expected",
    "A rounded menu over a white terminal. In the first, a grey rectangle covers the menu and fills the space outside its round corners. "
    "In the second, the menu has clean round corners."))


def swipe(ok):
    first = 4 if ok else 1
    b = rect(0, 0, PW, 214, SURFACE)
    for i in range(6):
        if not ok and 1 <= i <= 3:
            b += rect(14, 12 + i * 32, 206, 32.5, "#A8C7FA")
        b += text(20, 35 + i * 32, f"Sample line {first + i:02d}", 19, mono=True)
    b += cursor(212, 120, 1.1)
    # The touchpad, with two fingers moving up
    b += rect(290, 34, 134, 146, PANEL, 16, OUTLINE, 2)
    for x in (337, 377):
        b += path(f"M{x} 128V72M{x-9} 82L{x} 71L{x+9} 82", stroke=PRIMARY, sw=3.5) + circle(x, 144, 14, PRIMARY)
    return window(PW, 250, b, "Terminal")


save("android/windows-and-input/assets/trackpad-scroll.svg", pair(
    swipe(False), swipe(True), 250, "Selects text", "Scrolls",
    "The same upward two-finger swipe on a touchpad, twice. In the first terminal three lines are selected and nothing moved. In the second the text scrolled by three lines."))


# ---- Lenovo TB710FU

def canvas(ok):
    """Only the centre of the captured frame was sampled, so the rest stays blank."""
    if ok:
        b = rect(24, 20, 400, 188, SURFACE, 4, OUTLINE, 2, 'stroke-dasharray="7 6"') + circle(224, 114, 44, "#556676")
    else:
        b = rect(24, 20, 400, 188, "#000", 4)
    return browser(PW, 300, b, "Screen share")


save("devices/lenovo/assets/tb710fu-canvas-readback-black.svg", pair(
    canvas(False), canvas(True), 300, "Read from the canvas", "Captured frame",
    "Left, the page's canvas reads back black. Right, the one sample taken from the centre of the captured frame is a blue-grey."))
