"""Figures for faults in screen layers, buffers and mirrors. Run: python3 figures/layers.py"""
import random

from figlib import *


def screen(w, h, body):
    """A tablet or monitor: body is drawn in the box w by h, inside a dark edge."""
    return rect(0, 0, w, h, "#3C4043", 18) + clip(7, 7, w - 14, h - 14, body, 12)


def multiply(body, g, b):
    """Multiply green and blue in linear light, as SurfaceFlinger does."""
    i = uid()
    return (f'<filter id="{i}" x="0" y="0" width="100%" height="100%" color-interpolation-filters="linearRGB">'
            f'<feColorMatrix type="matrix" values="1 0 0 0 0 0 {g:g} 0 0 0 0 0 {b:g} 0 0 0 0 0 1 0"/></filter>'
            f'<g filter="url(#{i})">{body}</g>')


def controls(w, y):
    """A player's controls over a full-screen video."""
    return (path(f"M22 {y-8}l13 8l-13 8Z", "#fff") + rect(50, y - 2, w - 74, 4, "#FFFFFF", 2, extra='opacity=".6"')
            + rect(50, y - 2, (w - 74) * .4, 4, "#fff", 2) + circle(50 + (w - 74) * .4, y, 7, "#fff"))


def desktop(w, h):
    """A desktop with two windows."""
    page = at(14, 12, landscape(118, 74, "mint")) + lines(146, 18, [70, 52, 64, 40], 18, 8)
    note = lines(14, 16, [104, 84, 110, 62], 18, 8)
    return (landscape(w, h) + at(w * .07, h * .1, window(w * .55, h * .56, page, "Travel", barh=30))
            + at(w * .55, h * .4, window(w * .36, h * .46, note, "Notes", barh=30)))


# ---- Fullscreen HDR on the TB710FU. A tint over the video, from memory; its shade is invented.

def hdr(grey):
    w, h = PW, 272
    s = landscape(w, h, "dusk") + controls(w, h - 30)
    if grey:
        s += rect(0, 0, w / 2, h, "#FFFFFF", extra='opacity=".22"') + rect(w / 2, 0, w / 2, h, "#8E9194", extra='opacity=".62"')
    return screen(w, h, s)


save("devices/lenovo/assets/fullscreen-hdr-grey.svg", pair(
    hdr(True), hdr(False), 272, "Full screen, 60 Hz", "In a window or 144 Hz",
    "The same HDR video twice. On the left, the left half of the screen is too bright and a grey tint covers the right half, with the video still visible through it. On the right, the whole picture shows."))


# ---- A buffer shown before the GPU has finished it

def tabbed(kind, blocks=False):
    """A browser window, 210 by 130. kind: 'a', 'a2' (scrolled) or 'b' (the other tab)."""
    b = rect(0, 0, 210, 26, "#DDE3EA") + rect(8 if kind != "b" else 78, 6, 66, 20, SURFACE, 6)
    b += lines(18, 12, [44], h=7, fill=QUIET) + lines(88, 12, [44], h=7, fill=QUIET) + rect(0, 26, 210, 104, SURFACE)
    if kind == "b":
        b += "".join(rect(12 + i % 3 * 64, 36 + i // 3 * 46, 58, 40, c, 6) for i, c in enumerate(("#F9B384", "#A8D3F5", "#BFE8D2", "#D3E3FD", "#FFE08A", "#E7C6E8")))
    else:
        up = 34 if kind == "a2" else 0
        b += clip(0, 26, 210, 104, at(12, 36 - up, landscape(186, 62)) + lines(12, 110 - up, [170, 150, 180], 16, 8))
    if blocks:
        b += "".join(rect(x * 30, 26 + y * 26, n * 30, 26, "#000") for x, y, n in ((3, 1, 3), (1, 2, 4), (4, 3, 3)))
    return b


save("android/display-and-capture/assets/missing-fence.svg", strip(
    [(tabbed("a"), None, "Page"), (tabbed("a2", True), "bad", "Black blocks"), (tabbed("b"), None, "Other tab"), (tabbed("a2"), "bad", "Old frame"),
     (tabbed("a"), "good", "Page"), (tabbed("a2"), "good", "Scrolled"), (tabbed("b"), "good", "Other tab"), (tabbed("b"), "good", "Other tab")], 210, 130, 4,
    "Eight numbered frames of a browser being scrolled and then switched to another tab. Without the fence, frame 2 has black rectangular blocks "
    "and frame 4 shows the old tab again. With the fence, every frame is whole and current.",
    [("Fence ignored", "bad", 0), ("Fence passed on", "good", 4)]))


# ---- ZUI caption drag: the panel is 3840 x 2560, drawn at 1/16

FW, FH = 240, 160


def drag(dx, dy, black):
    x, y, w, h = 992 / 16 + dx, 321 / 16 + dy, 2754 / 16, 1895 / 16
    other = at(10, 14, window(96, 80, lines(10, 14, [70, 54, 64], 14, 7), barh=16, controls=False, r=8))
    back = rect(0, 0, FW, FH, "#000") if black else landscape(FW, FH, "mint") + other
    app = (rect(0, 0, w, h, SURFACE) + rect(0, 0, 44, h, "#E9EEF6") + lines(8, 14, [28, 22, 28], 15, 6)
           + lines(56, 16, [96, 80, 100, 62], 17, 7) + rect(56, h - 26, w - 68, 16, "#EDF1F7", 8))
    bar = rect(0, -13, w, 14, "#DDE3EA") + "".join(circle(w / 2 + i * 7, -6, 2, INK) for i in (-1, 0, 1))
    return back + at(x, y, bar + app + rect(0, -13, w, h + 13, "none", 4, "#8A9099")) + cursor(x + w / 2 + 2, y - 6, .8)


save("devices/lenovo/assets/caption-drag-black.svg", strip(
    [(drag(-26, 12, False), None, "Frame 9"), (drag(-20, 10, True), "bad", "Frame 10: black"),
     (drag(0, 0, True), "bad", "Frame 154: black"), (drag(0, 0, False), None, "Frame 155")], FW, FH, 4,
    "Four frames from a drag. In frame 9 the wallpaper and another window are visible around the moving window. From frame 10 to frame 154 everything around it is black. "
    "In frame 155 the desktop is back."))


# ---- An overlay on a mirroring display. (60,25,0) is measured; so is blue/red 0.531.

def monitor(flat):
    w, h = PW, 256
    white = multiply(desktop(w, h), .55, .244)  # 0.244 in linear light is 0.531 in sRGB
    return screen(w, h, rect(0, 0, w, h, "#3C1900") if flat else white)


save("android/display-and-capture/assets/mirror-overlay-brown.svg", pair(
    monitor(True), monitor(False), 256, "Overlay on the monitor", "Built-in screen tinted",
    "A monitor that mirrors another screen. With an overlay of its own it is one flat dark brown. Without it, the monitor shows the mirrored desktop in warm colours."))


# ---- AGSL lift

def preview(white):
    w, h = PW, 252
    pic = at(0, 0, landscape(w, h, "day")) + circle(150, 120, 40, "#D9A07A") + path("M80 252c0-60 30-82 70-82s70 22 70 82Z", "#3C5A78") + path("M112 112c0-52 76-52 76 0c-20-18-56-18-76 0Z", "#4A3326")
    if white:
        pic += rect(0, 0, w, h, "#FFFFFF", extra='opacity=".955"')
    return clip(0, 0, w, h, pic, 16) + rect(0, 0, w, h, "none", 16, OUTLINE)


save("android/video/assets/camera-lift-white.svg", pair(
    preview(True), preview(False), 252, "Computed on 0–255", "Computed on 0–1",
    "The same camera preview twice. On the left it is almost completely white, with the person barely visible. On the right the picture is normal."))


# ---- A layer's transform dropped by the display hardware

def warm(video_warm):
    w, h = PW, 256

    def movie():
        return landscape(262, 148, "day")
    x, y = 90, 62
    base = desktop(w, h) + at(x - 8, y - 32, window(278, 188, "", "Video", barh=30))
    s = multiply(base + (at(x, y, movie()) if video_warm else ""), .479, .205)
    return screen(w, h, s if video_warm else s + at(x, y, movie()))


save("devices/honor/assets/video-untinted.svg", pair(
    warm(False), warm(True), 256, "Video on hardware", "All on the GPU",
    "A monitor with a warm tint. On the left, the video in the middle keeps its normal blue sky while everything around it is orange. On the right, the video is as warm as the rest."))


# ---- A secure window and a mirror

def mirror(secure):
    w, h = PW, 256
    return screen(w, h, rect(0, 0, w, h, "#000") if secure else desktop(w, h))


save("devices/honor/assets/secure-window-black-mirror.svg", pair(
    mirror(True), mirror(False), 256, "Secure window open", "No secure window",
    "Two views of a mirrored screen. While a secure window is open the whole mirror is black. Without one, it shows the desktop with all its windows.", kinds=("bad", "good")))


# ---- Imported with OPAQUE_FD: 16 x 4 blocks on black

def garbled(ok):
    w, h = PW, 288
    if ok:
        return browser(w, h, at(20, 18, landscape(236, 150)) + lines(276, 28, [150, 120, 146, 96, 134], 24, 11) + lines(20, 186, [400], 20, 11), "Example page")
    r, s = random.Random(3), rect(0, 0, w, h, "#000")
    tones = ("#A8D3F5", "#5C8DB8", "#2F6690", "#7FC4C9", "#FFFFFF", "#C7CDD6", "#DDE3EA", "#7A4E9C", "#3E8E5A")
    cells = r.sample([(c, l) for c in range(28) for l in range(72)], 620)
    by = {}
    for c, l in cells:
        by.setdefault(r.choice(tones), []).append(f"M{c*16} {l*4}h16v4h-16z")
    s += "".join(path("".join(d), t) for t, d in by.items())
    return clip(0, 0, w, h, s, 16) + rect(0, 0, w, h, "none", 16, OUTLINE)


save("graphics/adreno/assets/opaque-fd-scrambled.svg", pair(
    garbled(False), garbled(True), 288, "Both handle types", "AHardwareBuffer only",
    "The same browser window twice. On the left it is black with small wide blocks of scattered colour, and nothing can be read. On the right the page is normal."))


# ---- Black status strip. #E1DEDB is measured.

def status(ok):
    w, h, bar = PW, 224, 44
    s = rect(0, 0, w, h, SURFACE) + rect(0, 0, w, bar, "#E1DEDB" if ok else "#000")
    ink = "#1F1F1F"
    s += text(26, 29, "10:24", 18, ink, 500)
    s += "".join(rect(w - 108 + i * 7, 28 - i * 4, 5, 4 + i * 4, ink, 1) for i in range(4))
    s += path(f"M{w-70} 20q11 -9 22 0l-11 12Z", ink) + rect(w - 38, 15, 14, 18, ink, 3)
    s += rect(0, bar, w, 48, "#E1DEDB") + rect(20, bar + 9, w - 90, 30, SURFACE, 15) + "".join(circle(w - 34, bar + 15 + i * 9, 2.4, INK) for i in range(3))
    s += at(24, 112, landscape(130, 86)) + lines(174, 120, [220, 190, 236, 150], 21, 10)
    return clip(0, 0, w, h, s, 22) + rect(0, 0, w, h, "none", 22, OUTLINE)


save("devices/oppo/assets/status-strip-black.svg", pair(
    status(False), status(True), 224, "Native layer missing", "Java layer",
    "The top of a phone screen twice. On the left the status bar is black, so its dark clock and icons can't be seen. On the right the bar is light grey and the icons are readable."))
