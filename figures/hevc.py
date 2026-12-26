"""Encoded bytes per input draw at the start of a scroll. Run: python3 figures/hevc.py"""
from figlib import *

RUNS = (
    (165441, 148286, 167592, 24860, 11796, 11646, 11644, 12626, 11787, 10057, 9098, 8196),
    (208381, 160607, 211039, 19594, 13133, 12375, 13046, 13588, 13439, 11017, 9986, 7914),
)
COLOURS = (PRIMARY, TONE["bad"][2])


def key(x, y, colour, label):
    return rect(x, y - 8, 18, 16, colour, 2) + text(x + 28, y + 6, label, 18)


def plot(w, h):
    left, right, top, bottom = 66, 22, 20, 62
    step = (w - left - right) / 12
    Y = lambda kb: h - bottom - kb / 225 * (h - top - bottom)
    b = rect(0, 0, w, h, SURFACE, 16, OUTLINE)
    for v in range(0, 201, 50):
        b += path(f"M{left} {Y(v):.1f}H{w - right}", stroke="#8A9099" if v == 0 else "#E1E5EA", sw=1.5)
        b += text(left - 10, Y(v) + 6, str(v), 16, QUIET, anchor="end")
    for i, pair in enumerate(zip(*RUNS)):
        x = left + (i + .5) * step
        b += text(x, h - bottom + 24, str(i + 1), 16, QUIET, anchor="middle")
        for offset, colour, size in zip((-22, 2), COLOURS, pair):
            y = Y(size / 1000)
            b += rect(x + offset, y, 20, Y(0) - y, colour)
    return b + text(left + 6 * step, h - 12, "Input draw from the start of the scroll", 16, QUIET, anchor="middle")


W = PW * 2 + GAP
save("graphics/video-codecs/assets/hevc-scroll-burst.svg", svg(
    PAD * 2 + W, 72 + 380 + PAD,
    key(PAD + 4, 42, COLOURS[0], "Run 1") + key(PAD + 132, 42, COLOURS[1], "Run 2")
    + text(PAD + W - 4, 48, "Encoded size in kB", 16, QUIET, anchor="end")
    + at(PAD, 72, plot(W, 380)),
    "In both runs the first three input draws produced 148 to 211 kB each. Each of the next nine produced less than 25 kB."))
