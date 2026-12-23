"""Figures of pages that never had an image, in several folders. Run: python3 figures/newpages.py"""
from collections import defaultdict
from math import sqrt

from figlib import *

# Letter outlines, so that a figure doesn't depend on the reader's fonts: (advance width, path), 1000 units per em.
# From Noto Sans CJK SC, Noto Sans and Noto Sans Mono (SIL Open Font License 1.1).
HANZI = {
    "你": (1000, "M449 412C421 292 373 173 311 96C329 86 361 66 375 55C436 138 490 265 522 397ZM758 397C813 291 863 150 879 58L951 83C934 175 883 313 826 419ZM466 836C432 689 375 545 300 452C318 441 348 416 361 404C397 451 430 511 459 577H612V11C612 -2 607 -5 595 -5C581 -6 538 -7 490 -5C501 -26 513 -59 517 -81C579 -81 623 -78 650 -66C677 -53 686 -31 686 11V577H875C867 526 858 473 851 436L915 424C928 478 946 565 959 638L908 650L895 647H487C508 702 526 760 540 819ZM264 836C208 684 115 534 16 437C30 420 51 381 58 363C93 399 127 441 160 487V-78H232V600C271 669 307 742 335 815Z"),
    "好": (1000, "M64 292C117 257 174 214 226 171C173 83 105 20 26 -19C42 -33 64 -61 73 -79C157 -32 227 32 283 121C325 82 362 43 386 10L437 73C410 108 369 149 321 190C375 302 410 445 426 626L380 638L367 635H221C235 704 247 773 255 835L181 840C174 777 162 706 149 635H41V565H135C113 462 88 364 64 292ZM348 565C333 436 303 327 262 238C224 267 185 295 147 321C167 392 188 478 207 565ZM661 531V415H429V344H661V10C661 -4 656 -9 640 -10C624 -10 569 -10 510 -9C520 -29 533 -60 537 -80C616 -81 664 -79 695 -68C727 -56 738 -35 738 9V344H960V415H738V513C809 574 881 658 930 734L878 771L860 766H474V697H809C769 639 713 573 661 531Z"),
    "呢": (1000, "M482 726H843V582H482ZM412 793V451C412 300 401 104 283 -31C300 -40 330 -59 343 -71C465 71 482 289 482 451V515H914V793ZM876 414C821 366 727 313 636 270V477H565V42C565 -45 589 -68 679 -68C698 -68 822 -68 842 -68C923 -68 943 -28 952 111C931 116 901 128 886 141C882 21 875 0 837 0C810 0 706 0 686 0C643 0 636 6 636 42V204C741 249 855 304 934 361ZM71 748V88H139V166H325V748ZM139 676H259V239H139Z"),
    "泥": (1000, "M89 774C156 746 236 699 276 662L320 725C279 760 196 804 130 829ZM38 499C103 471 182 425 221 391L263 453C223 487 143 530 78 555ZM67 -16 133 -63C189 31 254 157 303 263L245 309C192 194 118 62 67 -16ZM456 719H832V574H456ZM383 789V446C383 295 373 96 261 -43C279 -51 310 -69 323 -81C440 62 456 285 456 446V504H905V789ZM850 406C792 356 695 302 600 258V452H529V39C529 -49 555 -73 652 -73C673 -73 814 -73 835 -73C926 -73 947 -31 957 122C937 126 907 139 890 150C885 19 878 -5 831 -5C801 -5 682 -5 659 -5C609 -5 600 2 600 39V192C708 238 826 295 907 353Z"),
}
FIXED = {
    "i": (600, "M307 633Q281 633 262 649Q244 665 244 696Q244 729 262 744Q281 760 307 760Q333 760 352 744Q370 729 370 696Q370 665 352 649Q333 633 307 633ZM80 0V60L271 75V461L96 474V536H361V75L540 60V0Z"),
    "l": (600, "M80 0V60L276 75V685L86 698V760H366V75L540 60V0Z"),
    "m": (600, "M50 0V536H112L125 477H130Q150 517 174 532Q198 546 229 546Q270 546 292 526Q315 507 327 469H330Q347 506 372 526Q398 546 440 546Q502 546 526 498Q551 451 551 350V0H471V335Q471 398 462 433Q454 468 417 468Q341 468 341 268V0H261V335Q261 399 250 434Q238 468 201 468Q161 468 146 414Q130 360 130 268V0Z"),
}
PROPORTIONAL = {
    "i": (258, "M130 737Q150 737 166 724Q181 710 181 681Q181 653 166 639Q150 625 130 625Q108 625 93 639Q78 653 78 681Q78 710 93 724Q108 737 130 737ZM173 536V0H85V536Z"),
    "l": (258, "M173 0H85V760H173Z"),
    "m": (935, "M673 546Q764 546 809 500Q854 453 854 349V0H767V345Q767 472 658 472Q580 472 546 427Q513 382 513 296V0H426V345Q426 472 316 472Q235 472 204 422Q173 372 173 278V0H85V536H156L169 463H174Q199 505 242 526Q284 546 332 546Q458 546 496 456H501Q528 502 574 524Q621 546 673 546Z"),
}


def glyph(font, c, x, y, sx, sy=None, fill=INK):
    """One letter with its origin at x, y. sx and sy are pixels per em."""
    return at(x, y, path(font[c][1], fill), sx / 1000, -(sx if sy is None else sy) / 1000)


def hanzi(s, x, y, size, fill=INK):
    return "".join(glyph(HANZI, c, x + i * size, y, size, fill=fill) for i, c in enumerate(s))


def cells(rows, size):
    """A magnified picture: rows of colours, each pixel drawn as a square."""
    runs = defaultdict(str)
    for y, row in enumerate(rows):
        x = 0
        while x < len(row):
            n = 1
            while x + n < len(row) and row[x + n] == row[x]:
                n += 1
            runs[row[x]] += f"M{x} {y}h{n}v1h-{n}z"
            x += n
    return at(0, 0, "".join(path(d, c, extra='shape-rendering="crispEdges"') for c, d in runs.items()), size)


def grey(v):
    return "#" + f"{round(v):02X}" * 3


# ---- Android: display and capture

def shared_screen(ok):
    b = rect(0, 0, PW, 290, "#CFE0F5") + rect(0, 0, PW, 28, "#E9F1FB") + text(16, 20, "10:24", 15, INK, 500)
    b += rect(406, 8, 24, 12, "none", 3, INK, 1.8) + rect(409, 11, 15, 6, INK, 1)
    b += at(18, 48, window(180, 222, lines(16, 20, [120], h=12, fill=INK) + lines(16, 50, [146, 128, 148, 110, 138, 90], 21), "Notes"))
    if ok:
        app = landscape(212, 92, "mint") + lines(16, 110, [170, 146, 178], 20)
        b += at(218, 48, window(212, 222, app, "Trip plan"))
    else:
        b += rect(218, 48, 212, 222, "#000", 16)
    return clip(0, 0, PW, 290, b, 16) + rect(0, 0, PW, 290, "none", 16, OUTLINE)


save("android/display-and-capture/assets/share-one-app-black.svg", pair(
    shared_screen(False), shared_screen(True), 290, "App hidden", "App visible",
    "A shared screen with two app windows, as a viewer sees it. In the first, one window is solid black and the other is normal. In the second, both are visible."))


# A pattern of single pixels and a word, before and after the filter. The filter mixes each pixel with its right and lower
# neighbours by the share a. A checkerboard then keeps (1 - 2a)^2 of its contrast, which gives a from the measured 2 to 85 of 255.
WORD = {"T": "11111 00100 00100 00100 00100 00100 00100", "e": "00000 00000 01110 10001 11111 10000 01110",
        "x": "00000 00000 10001 01010 00100 01010 10001", "t": "01000 01000 11110 01000 01000 01001 00110"}


def pattern(ok):
    cols = 32
    checker = [[255 * ((x + y) % 2) for x in range(cols + 1)] for y in range(9)]
    word = [[255] * (cols + 1) for _ in range(12)]
    for i, c in enumerate("Text"):
        for y, row in enumerate(WORD[c].split()):
            for x, bit in enumerate(row):
                if bit == "1":
                    word[2 + y][5 + i * 6 + x] = 0

    def shown(src):
        out = []
        for y in range(len(src) - 1):
            row = []
            for x in range(cols):
                a = 0 if ok else (1 - sqrt((2 + 83 * x / (cols - 1)) / 255)) / 2
                row.append(grey((1 - a) * ((1 - a) * src[y][x] + a * src[y][x + 1])
                                + a * ((1 - a) * src[y + 1][x] + a * src[y + 1][x + 1])))
            out.append(row)
        return out
    return clip(0, 0, PW, 266, cells(shown(checker) + shown(word), 14), 12) + rect(0, 0, PW, 266, "none", 12, OUTLINE)


save("android/display-and-capture/assets/destination-frame-blur.svg", pair(
    pattern(False), pattern(True), 266, "Destination frame", "Position and crop",
    "Magnified pixels of a checkerboard and the word Text. With a destination frame the checkerboard is almost flat grey and the word is soft. "
    "With a position and a crop, every pixel is black or white."))


def dimmed(colour, share=192 / 423):
    """The colour at a share of its light, in sRGB."""
    out = "#"
    for i in (1, 3, 5):
        v = int(colour[i:i + 2], 16) / 255
        v = (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) * share
        out += f"{round(255 * (v * 12.92 if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055)):02X}"
    return out


def hdr(ok):
    """A tablet. Pure white is 423 cd/m2, so white at 192 cd/m2 is a grey."""
    t = dimmed if ok else (lambda c: c)
    w, h = PW - 24, 296
    b = rect(0, 0, w, h, t("#FFFFFF")) + rect(0, 0, w, 28, dimmed("#FFFFFF")) + text(14, 20, "10:24", 15, dimmed(INK), 500)
    b += rect(w - 40, 8, 24, 12, "none", 3, INK, 1.8) + rect(w - 37, 11, 15, 6, INK, 1)
    b += rect(0, 28, w, 38, t("#DDE3EA")) + rect(14, 35, w - 28, 24, t("#FFFFFF"), 12)
    video = (rect(0, 0, 250, 150, "#3B4A6B") + rect(0, 70, 250, 40, "#7A5A6E") + circle(176, 74, 24, "#FFFFFF")
             + path("M0 110L60 62L112 104L150 84L250 112V150H0Z", "#27324A") + rect(0, 112, 250, 38, "#1E3A52")
             + "".join(rect(176 - n / 2, 118 + i * 9, n, 4, "#FFFFFF", 2) for i, n in enumerate((44, 30, 16))))
    b += at(16, 84, clip(0, 0, 250, 150, video, 8)) + lines(284, 90, [120, 104, 122, 88, 116, 70], 25, 10, t("#9AA0A6"))
    b += lines(16, 252, [220], h=14, fill=t(INK)) + lines(16, 276, [300], h=9, fill=t("#9AA0A6"))
    return rect(0, 0, PW, 320, "#2D2F31", 26) + at(12, 12, clip(0, 0, w, h, b, 16))


save("android/display-and-capture/assets/hdr-page-too-bright.svg", pair(
    hdr(False), hdr(True), 320, "Page too bright", "Page normal",
    "Two tablets with the same HDR video in a web page. In the first, the page is glaring white next to a dimmer status bar. In the second, the page "
    "is as dim as the status bar. The sun in the video is equally bright in both."))


# ---- Android: video

def two_streams(t):
    b = rect(0, 0, 210, 130, PANEL)
    ball = [(18, 84), (38, 46), (60, 62), (78, 90)]
    boat = [14, 34, 54, 74]
    one = landscape(93, 114) + "".join(circle(x, y, 2.5, "#fff") for x, y in ball[:t]) + circle(*ball[t], 9, "#E8710A", "#fff", 2.5)
    two = landscape(93, 114, "dusk") + at(boat[t], 100, path("M-12 0H12L7 8H-7Z", "#1F1F1F") + path("M0 -3V-26L13 -3Z", "#fff"))
    return b + at(8, 8, clip(0, 0, 93, 114, one, 8)) + at(109, 8, clip(0, 0, 93, 114, two, 8))


save("linux/apps/assets/two-streams-freeze.svg", strip(
    [(two_streams(0), None, "Live")] + [(two_streams(1), "bad" if i else None, "Same picture" if i else "Live") for i in range(3)]
    + [(two_streams(i), "good", "Live") for i in range(4)], 210, 130, 4,
    "Eight numbered frames, each with two live streams side by side. In the first row both streams stop after frame 2. In the second row a ball and a boat move on in every frame.",
    [("Both freeze", "bad", 0), ("Both play", "good", 4)]))


# ---- Android: input

def pinyin(ok):
    b = rect(0, 0, PW, 320, SURFACE) + lines(24, 22, [250], h=11)
    if ok:
        b += rect(24, 54, 2.5, 28, PRIMARY)
    else:
        b += text(24, 77, "nihao", 26) + rect(96, 54, 2.5, 28, PRIMARY)
    b += rect(0, 118, PW, 202, "#DDE3EA")
    if ok:
        b += rect(12, 86, 88, 32, "#DDE3EA", 10) + rect(12, 104, 88, 16, "#DDE3EA") + text(26, 109, "ni hao", 18, INK, 500)
        b += rect(12, 125, 84, 36, PRIMARY_BOX, 18) + hanzi("你好", 27, 152, 27, ON_PRIMARY_BOX)
        b += "".join(hanzi(c, 128 + i * 70, 152, 27) + rect(112 + i * 70, 133, 1.5, 20, "#AEB4BB") for i, c in enumerate("你呢泥"))
    for r, row in enumerate(("qwertyuiop", "asdfghjkl", "zxcvbnm")):
        x0 = (PW - len(row) * 43) / 2
        b += "".join(rect(x0 + i * 43 + 2.5, 168 + r * 49, 38, 42, SURFACE, 8) + text(x0 + i * 43 + 21.5, 196 + r * 49, c, 20, INK, 400, "middle")
                     for i, c in enumerate(row))
    return clip(0, 0, PW, 320, b, 16) + rect(0, 0, PW, 320, "none", 16, OUTLINE)


save("android/windows-and-input/assets/keyboard-no-chinese.svg", pair(
    pinyin(False), pinyin(True), 320, "Password type", "Plain text type",
    "The same pinyin keys typed into two fields. In the first, the letters nihao land in the field and the keyboard offers nothing. "
    "In the second, the keyboard shows a row of Chinese candidates that starts with 你好."))


# ---- Lenovo ZUI

def terminal_cells(ok):
    """Each letter is scaled to the width of its cell, as Termux does. A fixed-width font needs no scaling."""
    cw, em = 104, 104 / .6
    b = rect(0, 0, PW, 210, SURFACE)
    for i, c in enumerate("mill"):
        x = 16 + i * cw
        b += rect(x, 20, cw, 170, "#F1F5FB" if i % 2 else "#E3EBF7")
        font = FIXED if ok else PROPORTIONAL
        b += glyph(font, c, x, 166, cw / font[c][0] * 1000, em)
    return clip(0, 0, PW, 210, b, 16) + rect(0, 0, PW, 210, "none", 16, OUTLINE)


save("devices/lenovo/assets/terminal-letters-stretched.svg", pair(
    terminal_cells(False), terminal_cells(True), 210, "Proportional font", "Fixed-width font",
    "The word mill in four equal terminal cells. With the proportional font, i and l are thick bars and m is squeezed. With the fixed-width font, all strokes are alike."))


# ---- Graphics

def part(cut):
    """A round housing with a bore, and a clip plane through its axis. The plane faces the viewer."""
    x, top, low, R, ry, r, sy, floor = 224, 82, 222, 136, 40, 78, 23, 186
    b = rect(0, 0, PW, 290, SURFACE) + rect(48, 22, 352, 236, "#E8F0FE", 4, PRIMARY, 2, 'stroke-dasharray="8 7"')
    side, light, inside, face = "#6F94C4", "#A9C4E6", "#456A9A", "#E8710A"
    if cut:
        b += path(f"M{x-R} {top}A{R} {ry} 0 0 1 {x+R} {top}Z", light)
        b += path(f"M{x-r} {floor}V{top}A{r} {sy} 0 0 1 {x+r} {top}V{floor}Z", inside)
        b += path(f"M{x-r} {floor}A{r} {sy} 0 0 1 {x+r} {floor}Z", side)
        b += path(f"M{x-R} {top}H{x-r}V{floor}H{x+r}V{top}H{x+R}V{low}H{x-R}Z", face, "#A84F00", 2)
    else:
        b += path(f"M{x-R} {top}V{low}A{R} {ry} 0 0 0 {x+R} {low}V{top}Z", side)
        b += path(f"M{x-R} {top}V{low}A{R} {ry} 0 0 0 {x-60} {low+35.9:g}V{top}Z", "#86A9D4")
        b += f'<ellipse cx="{x}" cy="{top}" rx="{R}" ry="{ry}" fill="{light}"/><ellipse cx="{x}" cy="{top}" rx="{r}" ry="{sy}" fill="{inside}"/>'
    return clip(0, 0, PW, 290, b, 16) + rect(0, 0, PW, 290, "none", 16, OUTLINE)


save("graphics/adreno/assets/clip-plane-ignored.svg", pair(
    part(False), part(True), 290, "Plane ignored", "Cut at the plane",
    "A round metal part with a dashed clip plane through its middle. In the first picture the part is whole. In the second its front half is cut away and the inside shows."))


def sign(x, y):
    """The texture at full size, 128 by 64: 1 where it is white."""
    if 4 <= x < 124 and 4 <= y < 60 and not (6 <= x < 122 and 6 <= y < 58):
        return 1
    if 20 <= y < 44:
        if 14 <= x < 28 and (x < 18 or y < 24 or y >= 40 or 30 <= y < 34):
            return 1
        if 32 <= x < 48 and min(abs((x - 32) - (y - 20) * 2 / 3), abs((47 - x) - (y - 20) * 2 / 3)) < 2.6:
            return 1
        if 52 <= x < 56 or 60 <= x < 76 and (y < 24 or 66 <= x < 70):
            return 1
        if 84 <= x < 114 and 30 <= y < 34 or 100 <= x < 116 and abs((115 - x) - abs(y - 31.5)) < 2.6:
            return 1
    return 0


def mip(level):
    n = 2 ** level
    rows = []
    for y in range(64 // n):
        row = []
        for x in range(128 // n):
            v = round(12 * sum(sign(x * n + i, y * n + j) for i in range(n) for j in range(n)) / n / n) / 12
            row.append("#" + "".join(f"{round(a + (255 - a) * v):02X}" for a in (20, 108, 46)))
        rows.append(row)
    return clip(0, 0, PW, 224, cells(rows, 3.5 * n), 12)


save("graphics/mali/assets/wrong-mip-level.svg", pair(
    mip(2), mip(1), 224, "Level 2", "Level 1",
    "The same texture of an exit sign at two mip levels. Level 2 has half the pixels each way and its letters are blocky and blurred. At level 1 they are clear."))


# ---- Linux

def picker(ok):
    b = text(24, 40, "Choose what to share", 22, INK, 500)
    x = 24
    for name, w in (("Chrome Tab", 118), ("Window", 88), ("Entire screen", 134))[:3 if ok else 1]:
        on = name == "Chrome Tab"
        b += text(x + w / 2, 82, name, 18, PRIMARY if on else QUIET, 500, "middle")
        if on:
            b += rect(x + 8, 93, w - 16, 4, PRIMARY, 2)
        x += w + 12
    b += rect(0, 97, PW, 1.5, OUTLINE)
    for i, (name, c) in enumerate((("Meeting notes", "#E8710A"), ("Weather", "#0B57D0"), ("Recipes", "#146C2E"))):
        y = 112 + i * 42
        b += (rect(16, y, PW - 32, 38, PRIMARY_BOX, 10) if i == 0 else "") + circle(40, y + 19, 9, c) + text(62, y + 25, name, 17)
    b += text(276, 274, "Cancel", 18, PRIMARY, 500, "middle") + rect(330, 248, 94, 40, PRIMARY, 20) + text(377, 274, "Share", 18, "#fff", 500, "middle")
    return rect(0, 0, PW, 304, SURFACE, 24, OUTLINE) + b


save("linux/apps/assets/chrome-share-picker-tabs-only.svg", pair(
    picker(False), picker(True), 304, "Without libpipewire", "With libpipewire",
    "Chrome's share dialog twice. Without libpipewire it offers only Chrome Tab. With it, Window and Entire screen are there too."))
