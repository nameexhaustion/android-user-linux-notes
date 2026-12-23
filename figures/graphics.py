"""Figures for graphics/ and linux/. Run from anywhere: python3 figures/graphics.py"""
from figlib import *

BLACK = "#000000"


# ---- Shared shapes

def poly(points, fill="none", stroke=None, sw=2.5, extra=""):
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + "Z", fill, stroke, sw, extra)


def picture(x, y, w, h, hue="day", r=8):
    return at(x, y, clip(0, 0, w, h, landscape(w, h, hue), r))


def article(w, h, pics=("day", "mint")):
    """A web page: heading, text and two pictures. A picture given as #rrggbb is a flat block."""
    def pic(x, y, pw, ph, p):
        return rect(x, y, pw, ph, p, 8) if p.startswith("#") else picture(x, y, pw, ph, p)
    c = w / 2
    ph = (h - 64) * .5
    return (rect(20, 18, w * .5, 16, "#5F6B7A", 8)
            + pic(20, 50, c - 32, ph, pics[0]) + pic(c + 12, h - ph - 14, c - 32, ph, pics[1])
            + lines(c + 12, 54, [c - 40, c - 70, c - 48], 18, 8)
            + lines(20, 50 + ph + 18, [c - 40, c - 64, c - 90], 18, 8))


def black_window(w, h):
    return rect(0, 0, w, h, BLACK, 16)


def adreno():
    out = "graphics/adreno/assets/"

    # Blender's viewport, in its light theme. A pinhole camera looks at a cube on the floor.
    W, H = PW, 300

    def cam(x, y, z):
        import math
        ex, ey, ez = 6.2, -7.4, 5.0
        n = math.sqrt(ex * ex + ey * ey + ez * ez)
        f = (-ex / n, -ey / n, -ez / n)
        m = math.hypot(f[0], f[1])
        r = (f[1] / m, -f[0] / m, 0)
        u = (r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0])
        d = (x - ex, y - ey, z - ez)
        a, b, c = (sum(p * q for p, q in zip(d, v)) for v in (r, u, f))
        return a, b, c

    def project(p):
        a, b, c = cam(*p)
        return W / 2 + 560 * a / c, H / 2 - 10 - 560 * b / c

    def floor_line(p, q, colour, sw):
        steps = 60
        run = [tuple(s + (t - s) * i / steps for s, t in zip(p, q)) for i in range(steps + 1)]
        run = [v for v in run if cam(*v)[2] > 1.5]
        (x1, y1), (x2, y2) = project(run[0]), project(run[-1])
        return path(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}", stroke=colour, sw=sw)

    def grid():
        s = ""
        for i in range(-14, 15):
            if i:
                s += floor_line((i, -14, -1), (i, 14, -1), "#A9B2BE", 1.5) + floor_line((-14, i, -1), (14, i, -1), "#A9B2BE", 1.5)
        return s + floor_line((-14, 0, -1), (14, 0, -1), "#D9534F", 3) + floor_line((0, -14, -1), (0, 14, -1), "#4F9D45", 3)

    top = [project(p) for p in ((-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1))]
    left = [project(p) for p in ((-1, -1, 1), (1, -1, 1), (1, -1, -1), (-1, -1, -1))]
    right = [project(p) for p in ((1, -1, 1), (1, 1, 1), (1, 1, -1), (1, -1, -1))]

    def cube(greys=("#F4F6F9", "#8D97A5", "#BCC4CF"), solid=True, outline=True):
        s = "".join(poly(f, g) for f, g in zip((top, left, right), greys)) if solid else ""
        if outline:
            hull = [top[0], left[3], left[2], right[2], right[1], top[2], top[3]]
            s += poly(hull, stroke="#F07C00", sw=4)
        return s

    def viewport(body, bg="#DDE2E9"):
        return window(W, H, clip(0, 0, W, H - 36, rect(0, 0, W, H, bg) + at(0, -18, body)), "Blender")

    save(out + "blender-glthread-solid-object.svg", pair(
        viewport(grid() + cube(solid=False)), viewport(grid() + cube()), H, "Threaded OpenGL on", "Threaded OpenGL off",
        "Two Blender windows. With threaded OpenGL on, only the cube's orange selection outline is drawn. With it off, the cube is solid."))
    save(out + "blender-grid.svg", pair(
        viewport(cube()), viewport(grid() + cube()), H, "No floor grid", "Expected",
        "Two Blender windows with the same cube. On the left the floor is empty. On the right it has a grid with a red and a green axis."))

    def render(shaded, lit, upper):
        g = lambda v: "#" + f"{v:02X}" * 3
        cx, cy = sum(p[0] for p in left) / 4, sum(p[1] for p in left) / 4
        return viewport(cube((g(upper), g(shaded), g(lit)), outline=False) + text(cx, cy + 8, str(shaded), 24, "#FFFFFF", 600, "middle"), g(59))

    save(out + "blender-eevee-world-light.svg", pair(
        render(14, 120, 159), render(52, 129, 163), H, "World light missing", "Expected",
        "Two renders of a cube on a dark grey background. The face away from the lamp reads 14 on the left, nearly black, and 52 on the right."))

    # Firefox tiles: the rectangles change while the pointer moves
    fw, fh, k = 230, 170, 230 / 420
    ptr = [(70, 210), (150, 150), (250, 190), (330, 120)]

    def tiles(i, wrong=None):
        """A page with one 2:1 cache tile painted over: a colour from the page, or an old picture."""
        w, h, tw, th = 420, fh / k, 210, 105
        s = rect(0, 0, w, h, SURFACE) + at(0, 44, article(w, h - 44, ("mint", "day")))
        if wrong == "solid":
            s += rect(tw, 44 + th, tw, th, "#BFE8D2")
        elif wrong == "old":
            s += at(tw, 44, landscape(tw, th, "dusk"))
        return at(0, 0, s + rect(0, 0, w, 44, "#DDE3EA") + rect(16, 10, 250, 24, SURFACE, 12) + cursor(*ptr[i], 1.6), k)

    bad = [(tiles(0), None, "Correct"), (tiles(1, "solid"), "bad", "Solid colour"),
           (tiles(2), None, "Correct"), (tiles(3, "old"), "bad", "Old picture")]
    good = [(tiles(i), "good", "Correct") for i in range(4)]
    save(out + "firefox-qualcomm-stale-tiles.svg", strip(
        bad + good, fw, fh, 4, "Eight numbered frames of a page while the pointer moves over it. With norp, a rectangle of the page is one flat "
        "colour in frame 2 and an unrelated picture in frame 4. Without norp all four frames are correct.",
        [("With norp", "bad", 0), ("Without norp", "good", 4)]))

    # Firefox settings
    def settings(boxes):
        side = rect(0, 0, 150, 210, "#E6ECF5")
        for i, s in enumerate(("General", "Home", "Search", "Privacy", "Sync")):
            side += circle(24, 26 + i * 38, 7, "#8A96A8") + text(42, 32 + i * 38, s, 16)
        body = side + text(174, 38, "General", 22, INK, 500) + lines(174, 62, [230, 190, 215], 22) + lines(174, 146, [180, 220, 150], 22)
        if boxes:
            body += rect(6, 10, 136, 34, "#FFFFFF") + rect(6, 84, 136, 72, "#FFFFFF")
        return browser(PW, 282, body, "Settings")

    save(out + "turnip-firefox-settings.svg", pair(
        settings(True), settings(False), 282, "White boxes", "With nolrz",
        "Two Firefox settings pages. On the left, white boxes hide three of the five sidebar entries. On the right all five can be read."))

    # Video import
    def small(name, video, black=False):
        w, h = 216, 210
        if black:
            return black_window(w, h) + text(w / 2, h + 26, name, 18, INK, 500, "middle")
        v = rect(12, 12, w - 24, 84, video, 6) if video.startswith("#") else picture(12, 12, w - 24, 84, video, 6)
        return browser(w, h, v + lines(12, 108, [150, 110], 16, 7), "Video") + text(w / 2, h + 26, name, 18, INK, 500, "middle")

    save(out + "qualcomm-browser-video-import.svg", pair(
        small("Chrome", "", True) + at(232, 0, small("Firefox", "#1E9E3A")), small("Chrome", "day") + at(232, 0, small("Firefox", "day")),
        240, "Qualcomm's driver", "Turnip",
        "Four browser windows. With Qualcomm's driver Chrome's whole window is black, and Firefox shows its page with a solid green video. "
        "With Turnip both show the video."))


def mali():
    out = "graphics/mali/assets/"
    H = 290

    def fish(x, y, s, colour):
        return at(x, y, path("M0 0C10 -14 34 -14 46 0C34 14 10 14 0 0Z M4 0L-14 -11V11Z", colour) + circle(35, -3, 2.6, INK), s)

    tank = (rect(0, 0, PW, 218, "#8FD3E8") + rect(0, 186, PW, 40, "#F2DFB0") + fish(80, 60, 1.3, "#F28C38") + fish(230, 100, 1.7, "#F6C343")
            + fish(330, 48, 1.1, "#E0607E") + fish(120, 140, 1, "#7C6BD6") + "".join(circle(x, y, r, "#D8F1F8") for x, y, r in ((60, 30, 5), (70, 14, 7), (300, 74, 5), (308, 56, 7)))
            + "".join(path(f"M{x} 196C{x-16} 170 {x+16} 150 {x} 120", stroke="#3C8F5A", sw=8) for x in (36, 200, 392, 414)))
    save(out + "mali-black-browser.svg", pair(
        black_window(PW, H), browser(PW, H, tank, "Aquarium"), H, "Whole window black", "Extension hidden",
        "Two browser windows. The left one is completely black. The right one shows its toolbar and an animated aquarium."))
    save(out + "firefox-mali-black-tiles.svg", pair(
        browser(PW, H, rect(0, 0, PW, H, BLACK)), browser(PW, H, article(PW, H - 72)), H, "Only the page black", "With norp",
        "Two Firefox windows. On the left the tab and address bar are intact and the page below them is black. On the right the page is there."))

    # HDR: every third frame is squeezed to the left half in wrong colours
    fw, fh = 290, 190

    def screen(hue="day", bar="#DDE3EA", page=SURFACE, ink="#C7CDD6"):
        thumbs = "".join(picture(206, 54 + i * 44, 68, 34, h, 5) for i, h in enumerate(("mint", "dusk", "grey")))
        return (rect(0, 0, fw, fh, page) + rect(0, 0, fw, 38, bar) + rect(12, 9, 200, 20, SURFACE, 10)
                + picture(14, 54, 180, 100, hue, 5) + thumbs + lines(14, 166, [150], 12, 8, ink))

    def squeezed():
        return screen() + clip(0, 0, fw / 2, fh, at(0, 0, screen("dusk", "#F29AC2", "#FFD9F0", "#C04C8C"), .5, 1))

    bad = [(squeezed(), "bad", "Squeezed, wrong colours") if i % 3 == 2 else (screen(), None, "Correct") for i in range(6)]
    save(out + "mali-hdr-flicker.svg", strip(
        bad + [(screen(), "good", "Correct") for _ in range(3)], fw, fh, 3,
        "Nine numbered frames of a browser playing a video. In frames 3 and 6 the whole window is squeezed into the left half in wrong "
        "colours, and the right half shows the frame before. With the workaround, frames 7 to 9 are correct.",
        [("HDR video", "bad", 0), ("With the workaround", "good", 6)]))

    # One row of memory
    cols = ("#9FE0D6", "#B5CCFB", "#F7D28A", "#F8B9C4")

    def row(cell, old):
        u = PW / 32
        s = rect(0, 0, PW, 84, "#E1E5EB", 10)
        if old:
            s += "".join(path(f"M{x} 84L{x+40} 0", stroke="#C3CAD4", sw=3) for x in range(PW // 2, PW, 20)) + rect(PW * .75 - 52, 26, 104, 34, "#FFFFFF", 17) + text(PW * .75, 49, "Old data", 18, INK, 500, "middle")
        for i, c in enumerate(cols):
            s += rect(i * cell * u + 1.5, 1.5, cell * u - 3, 81, c, 8) + text((i + .5) * cell * u, 52, "ABCD"[i], 26, INK, 600, "middle")
        for b in range(0, 33, 8):
            s += path(f"M{min(max(b*u, 1), PW-1):g} 92V102", stroke="#747775", sw=2)
            s += text(b * u, 124, f"{b}", 17, QUIET, 400, "start" if b == 0 else "end" if b == 32 else "middle")
        return clip(0, 0, PW, 130, s)

    save(out + "hdr-row.svg", pair(
        row(4, True), row(8, False), 130, "4 bytes per pixel", "8 bytes per pixel",
        "One 32-byte row of memory, twice. On the left, pixels A to D take four bytes each and fill bytes 0 to 16; old data stays in 16 to 32. "
        "On the right they take eight bytes each and fill the row."))

    # L4A4, exact values
    c = 32
    checks = rect(0, 0, PW, 192, "#FFFFFF") + "".join(rect(x * c, y * c, c, c, "#D5DAE1") for y in range(6) for x in range(14) if (x + y) % 2)
    save(out + "mali-l4a4-swapped.svg", pair(
        clip(0, 0, PW, 192, checks, 16) + rect(0, 0, PW, 192, "none", 16, OUTLINE), rect(0, 0, PW, 192, "#000000", 16), 192,
        "Transparent white", "Opaque black",
        "Two samples of one texture. On the left it is fully transparent, so only the checkerboard behind it shows. On the right it is solid black."))

    # Four corners
    def corners(tl, tr, bl, br):
        w, h = PW / 2, 120
        return clip(0, 0, PW, 240, rect(0, 0, w, h, tl) + rect(w, 0, w, h, tr) + rect(0, h, w, h, bl) + rect(w, h, w, h, br), 16) + rect(0, 0, PW, 240, "none", 16, OUTLINE)

    R = "#FF0000"
    save(out + "mali-texture-probe.svg", pair(
        corners(R, R, R, R), corners("#0000FF", "#FFFFFF", R, "#00FF00"), 240, "Affected", "Expected",
        "One texture drawn twice. On the left it is red all over. On the right its corners are blue, white, red and green."))


def mesa():
    out = "graphics/mesa/assets/"

    # ChatGPT
    def bubble(y, rows):
        h = 14 + rows * 24
        return rect(188, y, 244, h, "#D3E3FD", 0 if rows < 3 else 18) + "".join(
            text(204, y + 25 + i * 24, s, 17, ON_PRIMARY_BOX) for i, s in enumerate(("Plan a walk by the sea", "for Saturday morning,", "about two hours long.")[:rows]))

    good = bubble(16, 3) + lines(20, 124, [300, 340, 280, 320, 190], 24, 10)
    bad = bubble(16, 2) + bubble(94, 2) + bubble(172, 2) + lines(20, 124, [120, 146], 24, 10) + lines(20, 244, [230], 24, 10)
    save(out + "chatgpt-repeated-tiles.svg", pair(
        window(PW, 310, bad, "ChatGPT"), window(PW, 310, good, "ChatGPT"), 310, "Message repeated", "Expected",
        "Two chat windows. On the left the first two lines of a three-line message appear at three heights, each cut off flat, over the reply. "
        "On the right the message appears once and complete."))

    # Chrome after the keyboard closes
    fw, fh = 230, 170

    def page(kind):
        w, h = 420, fh * 420 / fw
        s = rect(0, 0, w, h, SURFACE) + at(0, 44, article(w, h - 44))
        if kind == "keys":
            s += rect(0, 166, w, h - 166, "#E1E6EE") + "".join(rect(12 + i * 40, 178 + j * 42, 33, 34, SURFACE, 7) for j in range(3) for i in range(10))
        for x, y in {"a": ((0, 0), (1, 1), (2, 0)), "b": ((0, 1), (1, 0), (2, 1))}.get(kind, ()):
            tw, th = w / 3, (h - 44) / 2
            s += poly([((x + 1) * tw, 44 + y * th), ((x + 1) * tw, 44 + (y + 1) * th), (x * tw, 44 + (y + 1) * th)], BLACK)
        return at(0, 0, s + rect(0, 0, w, 44, "#DDE3EA") + rect(16, 10, 250, 24, SURFACE, 12), fw / 420)

    save(out + "chrome-keyboard-wedges.svg", strip(
        [(page("keys"), None, "Keyboard open"), (page("a"), "bad", "Black triangles"), (page("b"), "bad", "Black triangles"), (page(""), None, "Correct again"),
         (page("keys"), None, "Keyboard open"), (page(""), "good", "Correct"), (page(""), "good", "Correct"), (page(""), "good", "Correct")],
        fw, fh, 4, "Eight numbered frames of Chrome while the on-screen keyboard closes. Before the fix, frames 2 and 3 have black triangles over "
        "parts of the page. After the fix the page is complete in every frame.",
        [("Before the fix", "bad", 0), ("After the fix", "good", 4)]))

    # Discord
    ICON = "#5C6470"

    def hash_(x, y):
        return path(f"M{x+11} {y+3}L{x+7} {y+29}M{x+24} {y+3}L{x+20} {y+29}M{x+3} {y+11}H{x+29}M{x+2} {y+21}H{x+28}", stroke=ICON, sw=3.6)

    def lock(x, y):
        return rect(x, y + 6, 14, 11, ICON, 2.5) + path(f"M{x+3} {y+6}V{y+4}a4 4 0 0 1 8 0V{y+6}", stroke=ICON, sw=2.4)

    def speaker(x, y):
        return path(f"M{x+3} {y+11}H{x+9}L{x+17} {y+4}V{y+28}L{x+9} {y+21}H{x+3}Z", ICON) + path(f"M{x+22} {y+10}a8 8 0 0 1 0 12M{x+26} {y+5}a14 14 0 0 1 0 22", stroke=ICON, sw=3)

    def channels(broken):
        s = rect(0, 0, PW, 260, "#F2F4F8")
        for i, name in enumerate(("general", "staff", "music", "Voice room")):
            y = 14 + i * 54
            s += rect(14, y, PW - 28, 46, "#E3E8F0" if i == 0 else "#F2F4F8", 12) + text(80, y + 30, name, 20, INK, 500 if i == 0 else 400)
            ix, iy = 30, y + 7
            if i == 3:
                s += speaker(ix, iy)
            elif broken:
                s += path(f"M{ix} {iy}H{ix+16}V{iy+17}H{ix+32}V{iy+32}H{ix}Z", ICON) if i == 1 else rect(ix, iy, 32, 32, ICON)
            else:
                if i == 1:
                    s += clip(ix - 2, iy, 18, 34, hash_(ix, iy)) + clip(ix + 15, iy + 18, 20, 16, hash_(ix, iy))
                else:
                    s += hash_(ix, iy)
            if i == 1:
                s += lock(ix + 19, iy - 2)
        return window(PW, 270, s, "Discord")

    save(out + "discord-stencil-squares.svg", pair(
        channels(True), channels(False), 270, "Solid squares", "Expected",
        "Two channel lists. On the left the hash icons are solid squares, one with its top right corner cut out for a lock; the speaker icon is right. "
        "On the right every icon has its shape."))


def xclipse():
    out = "graphics/xclipse/assets/"

    # Colour bars. The wrong side reads both colour values from the brightness row at half the height,
    # as the driver does when the row length is right and the plane offset is ignored (BT.709, 16 to 235).
    def yuv(r, g, b):
        y = .2126 * r + .7152 * g + .0722 * b
        return 16 + 219 * y, 128 + 224 * (b - y) / 1.8556, 128 + 224 * (r - y) / 1.5748

    def rgb(y, u, v):
        y, pb, pr = (y - 16) / 219, (u - 128) / 224, (v - 128) / 224
        r, b = y + 1.5748 * pr, y + 1.8556 * pb
        g = (y - .2126 * r - .0722 * b) / .7152
        return "#" + "".join(f"{round(255 * min(1, max(0, c))):02X}" for c in (r, g, b))

    bars = [(1, 1, 1), (1, 1, 0), (0, 1, 1), (0, 1, 0), (1, 0, 1), (1, 0, 0), (0, 0, 1)]
    vh, split = 218, .66

    def video(wrong):
        s, w = "", PW / 7
        for i in range(7):
            above, below = yuv(*bars[i]), yuv(*bars[6 - i])
            a, b = (rgb(above[0], above[0], above[0]), rgb(below[0], above[0], above[0])) if wrong else (rgb(*above), rgb(*below))
            s += rect(i * w, 0, w + .5, vh * split + .5, a) + rect(i * w, vh * split, w + .5, vh * (1 - split) + 1, b)
        return browser(PW, 290, s, "Video")

    save(out + "xclipse-chrome-video.svg", pair(
        video(True), video(False), 290, "Wrong colours", "Expected",
        "Two browser windows playing colour bars. On the left every bar is a shade of green or magenta. On the right they are white, yellow, cyan, "
        "green, magenta, red and blue."))

    # White video, as recorded: the video is white in every frame, while the thumbnails come and go about
    # every 100 ms. With them, what is below the player sits 27 px of a 1920 px wide capture lower.
    fw, fh = 290, 190

    def library(video, thumbs):
        white = "#FFFFFF"
        s = rect(0, 0, fw, fh, "#E3E8F0") + rect(0, 0, fw, 34, "#CFD6DF") + rect(12, 8, 190, 18, SURFACE, 9)
        s += picture(12, 46, 172, 98, "day", 6) if video else rect(12, 46, 172, 98, white, 6)
        s += lines(12, 156 + (27 * fw / 1920 if thumbs else 0), [140, 92], 14, 7, "#A9B2BE")
        for i, hue in enumerate(("mint", "dusk", "grey")):
            y = 46 + i * 46
            s += (picture(196, y, 48, 36, hue, 5) if thumbs else rect(196, y, 48, 36, white, 5)) + lines(250, y + 8, [30, 22], 13, 6, "#A9B2BE")
        return s

    cycle = [(True, "Video white"), (False, "Thumbnails gone too"), (False, "Thumbnails gone too")]
    save(out + "xclipse-white-video.svg", strip(
        [(library(False, th), "bad", note) for th, note in cycle * 2] + [(library(True, True), "good", "Correct") for _ in range(3)], fw, fh, 3,
        "Nine numbered frames of a video page. In frames 1 to 6 the video is white. The thumbnails beside it show in frames 1 and 4 and are "
        "white in frames 2, 3, 5 and 6. With two buffers, frames 7 to 9 show the video and all thumbnails.",
        [("One shared buffer", "bad", 0), ("Two buffers", "good", 6)]))

    # Two texels and what lies between them
    def between(smooth):
        i = uid()
        h, g = 130, lambda v: "#" + f"{v:02X}" * 3
        fill = (f'<linearGradient id="{i}"><stop offset="0" stop-color="{g(51)}"/><stop offset="1" stop-color="{g(204)}"/></linearGradient>'
                + rect(PW * .25, 0, PW * .5, h, f"url(#{i})")) if smooth else rect(PW * .25, 0, PW * .25 + .5, h, g(51)) + rect(PW * .5, 0, PW * .25, h, g(204))
        s = clip(0, 0, PW, h, rect(0, 0, PW * .25 + .5, h, g(51)) + rect(PW * .75 - .5, 0, PW * .25 + .5, h, g(204)) + fill, 16)
        s += rect(0, 0, PW, h, "none", 16, OUTLINE)
        for x, v, k in ((.25, "51", None), (.5, "128" if smooth else "204", "good" if smooth else "bad"), (.75, "204", None)):
            c = TONE[k][2] if k else "#5F6368"
            s += path(f"M{PW*x:g} {h+6}V{h+18}", stroke=c, sw=3) + text(PW * x, h + 42, v, 22, c, 600 if k else 400, "middle")
        return s

    save(out + "xclipse-linear-midpoint.svg", pair(
        between(False), between(True), 176, "Hard edge", "Blended",
        "Two texels with values 51 and 204, enlarged. On the left the picture jumps from one grey to the other, and the sample halfway reads 204. "
        "On the right one grey fades into the other, and the sample halfway reads 128."))


def linux():
    out = "linux/assets/"

    # Mirrored preview
    def scene():
        sign = rect(60, 58, 170, 74, "#146C2E", 10) + text(80, 108, "EXIT", 36, "#FFFFFF", 700) + path("M182 95H214M203 84L214 95L203 106", stroke="#FFFFFF", sw=5)
        return rect(0, 0, PW, 244, "#DCE8F5") + rect(0, 190, PW, 60, "#C9B79C") + rect(140, 130, 10, 62, "#6B7280") + sign + rect(320, 74, 78, 116, "#A9774B", 4) + circle(386, 134, 4, "#F6C343")

    save(out + "chrome-rear-camera-mirror.svg", pair(
        window(PW, 280, at(PW, 0, scene(), -1, 1), "Camera preview"), window(PW, 280, scene(), "Call"), 280, "Your preview", "What others see",
        "One scene twice. In the preview the exit sign is on the right and its text and arrow read backwards. Others see it on the left, the right way round."))

    # Parsec
    def parsec(k):
        s = rect(0, 0, PW, 270, "#F2F4F8")
        s += text(20, 16 + 20 * k, "Computers", 20 * k, INK, 500)
        for i, name in enumerate(("Studio", "Notebook")):
            y = 30 + 24 * k + i * 62 * k
            s += rect(20, y, 200 * k, 52 * k, SURFACE, 10 * k, OUTLINE) + text(20 + 14 * k, y + 32 * k, name, 17 * k)
            s += rect(20 + 124 * k, y + 11 * k, 66 * k, 30 * k, PRIMARY, 15 * k) + text(20 + 157 * k, y + 31 * k, "Open", 15 * k, "#FFFFFF", 500, "middle")
        return window(PW, 300, s, "Parsec")

    save(out + "parsec-oversized-at-monitor-launch.svg", pair(
        parsec(2), parsec(1), 300, "At launch", "After a resize",
        "Two Parsec windows of the same size on a monitor. At launch its text and buttons are twice as large and run past the window's edge. "
        "After a resize they fit."))

    # Where the click lands: exact positions in a 3469 by 2403 window
    u = PW / 3469
    h = 2403 * u

    def ring(x, y, k):
        return circle(x, y, 13, "none", TONE[k][2], 4) + circle(x, y, 4, TONE[k][2])

    def area(fixed):
        px, py, cx, cy = 3416 * u, 1990 * u, 2999 * u, 1783 * u
        s = clip(0, 0, PW, h, rect(0, 0, PW, h, SURFACE if fixed else "#E1E5EB") + rect(0, 0, PW if fixed else 3000 * u, h if fixed else 1784 * u, SURFACE)
                 + lines(24, 28, [220, 260, 190], 24), 12)
        s += rect(0, 0, PW, h, "none", 12, OUTLINE)
        if fixed:
            s += text(24, 204, "X screen covers the window", 18, QUIET) + ring(px, py, "good")
        else:
            s += path(f"M{3000*u:g} 0V{1784*u:g}H0", stroke=TONE["bad"][2], sw=2.5, extra='stroke-dasharray="7 7"')
            s += text(24, 204, "X screen ends here", 18, TONE["bad"][2]) + ring(cx, cy, "bad")
        return s + cursor(px, py, 1.3)

    save(out + "xwayland-click.svg", pair(
        area(False), area(True), h, "Click misses", "Click lands",
        "Two windows with the pointer near the bottom right corner. On the left the X screen is smaller than the window and the click lands on its "
        "edge, above and left of the pointer. On the right the X screen covers the window and the click lands at the pointer."))


for area_ in (adreno, mali, mesa, xclipse, linux):
    area_()
