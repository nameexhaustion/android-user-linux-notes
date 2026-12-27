"""Claude Desktop on the Honor LDY-AN00. Run: python3 figures/claude.py"""
from figlib import *

OUT = "devices/honor/assets/"

# Fitted rectangles in the 588-wide recording.
# Edges are exclusive. RGB is a solid approximation to each compressed cell.
CELLS = [
    (8, 375, 7, 7, "#050505"),
    (503, 375, 8, 7, "#f91113"),
    (16, 382, 7, 8, "#2d2d2d"),
    (248, 382, 7, 8, "#4ca688"),
    (309, 382, 8, 8, "#2c29d7"),
    (495, 382, 8, 8, "#a0a0a2"),
    (511, 382, 7, 8, "#090909"),
    (558, 382, 8, 8, "#fcffb4"),
    (8, 390, 8, 8, "#fd0f11"),
    (558, 398, 8, 8, "#fcfe11"),
    (564, 398, 9, 7, "#a86562"),
    (0, 436, 8, 8, "#7e7c7e"),
    (62, 436, 8, 8, "#8a6666"),
    (140, 436, 8, 8, "#fcfe60"),
    (387, 436, 8, 8, "#8f8cf0"),
    (0, 443, 9, 9, "#fcfe7c"),
    (8, 444, 8, 8, "#682b2c"),
    (14, 444, 9, 8, "#060606"),
    (70, 444, 8, 8, "#fefc9a"),
    (86, 444, 8, 8, "#fbfe7d"),
    (124, 444, 8, 8, "#fa346b"),
    (131, 444, 8, 8, "#dedaff"),
    (77, 452, 8, 8, "#0d0d0d"),
    (62, 460, 8, 8, "#81f631"),
    (147, 460, 8, 7, "#010002"),
    (194, 498, 8, 8, "#ecfe01"),
    (573, 498, 7, 8, "#fb10fc"),
    (372, 506, 8, 8, "#eafe0d"),
    (310, 514, 7, 8, "#0b9daf"),
    (395, 514, 7, 8, "#f99ffb"),
    (248, 522, 7, 8, "#fb1290"),
    (310, 520, 7, 9, "#fdcac9"),
    (0, 568, 8, 8, "#fc1011"),
    (7, 568, 8, 8, "#7dc07d"),
    (70, 568, 7, 9, "#068b0a"),
    (85, 568, 8, 8, "#dedbfa"),
    (124, 568, 8, 8, "#999999"),
    (193, 568, 8, 8, "#0a0494"),
    (209, 568, 8, 8, "#e8ecf4"),
    (248, 568, 7, 8, "#050505"),
    (318, 568, 8, 8, "#fcfd92"),
    (70, 575, 7, 9, "#02015e"),
    (78, 576, 8, 8, "#eafe00"),
    (566, 576, 7, 8, "#fdfeae"),
    (186, 584, 7, 8, "#080518"),
    (202, 584, 8, 8, "#f9fd0b"),
    (255, 623, 9, 7, "#060606"),
    (262, 623, 9, 7, "#fa0f10"),
    (565, 623, 8, 7, "#494958"),
    (193, 630, 8, 8, "#0a0525"),
    (310, 630, 8, 8, "#fcfd57"),
    (326, 630, 8, 8, "#e8ee9e"),
    (565, 638, 8, 8, "#7f7c91"),
]
assert len(CELLS) == 53


def sleeper(marks, high):
    # Original sleeping face. Pose counts and top rows from the recording.
    y = 564 if high else 567
    s = rect(468, y, 54, 33, "#D77855", 11)
    s += at(0, y, path("M478 16q5 5 10 0m13 0q5 5 10 0", stroke="#482F28", sw=2.7))
    for i in range(marks):
        s += text(501 + 11 * i, 562 - 4 * i, "z", 17 + i, "#704737", 600)
    return s


def model(broken):
    if not broken:
        return text(297, 826, "Default model", 26, "#121212", 500) + path("M519 814l8 8 8-8", stroke=QUIET, sw=3)
    # Damaged label boxes scaled from the 1216-wide still.
    boxes = [(614, 1676, 33, 29), (653, 1683, 24, 33), (683, 1680, 23, 25), (712, 1684, 20, 21),
             (749, 1671, 23, 33), (789, 1668, 24, 33), (846, 1669, 36, 25), (889, 1677, 23, 28),
             (916, 1666, 25, 22), (948, 1670, 6, 33), (960, 1677, 24, 23), (991, 1677, 39, 14)]
    return at(0, 0, "".join(rect(x, y, w, h, "#121212" if x < 846 else "#666666")
                           for x, y, w, h in boxes) + path("M1073 1676h32l-16 16Z", "#666666"),
              588 / 1216, 1280 / 2640)


def middle(state, marks, high):
    # Fictional text. Keep only the right-hand patch in the worst view.
    s = text(294, 497, "What shall we explore?", 39, "#35332F", 500, "middle")
    s += sleeper(marks, high)
    s += rect(21, 601, 546, 263, "none", 28, "#C8C7C3", 2.5)
    if state == "clean":
        s += text(48, 654, "Ask a question", 28, "#777777")
    else:
        s += rect(108, 641, 7, 11, "#777777") + rect(254, 641, 7, 11, "#777777")
        s += path("M269 652v-14h7v8h3v6Z", "#777777")
        s += rect(339, 638, 8, 2, "#888888") + rect(403, 638, 3, 8, "#777777")
    if state == "C":
        s = clip(427, 490, 135, 123, s) + clip(0, 684, 588, 190, s)
        s += "".join(rect(*cell) for cell in CELLS)
    return s + path("M55 817h28m-14-14v28", stroke=QUIET, sw=3) + model(state != "clean")


def home(state):
    body = at(0, -270, middle(state, 1, False), PW / 588)
    return window(PW, 438, body, "Claude Desktop", barh=36)


def detail(state, marks, high):
    return rect(0, 0, 300, 304, SURFACE) + at(-284, -358, middle(state, marks, high))


save(OUT + "claude-reopened.svg", pair(home("C"), home("clean"), 438,
    "Text lost", "After reopening Claude",
    "Illustration of Claude Desktop. Coloured squares replace most of the greeting and the model name turns into blocks. After quitting and reopening Claude, the text is readable."))
# Selected frames 11, 26 and 66, with the upper controls outside the crop.
save(OUT + "claude-recurrence.svg", strip([
    (detail("C", 1, False), "bad", "Coloured squares"),
    (detail("A", 2, False), None, "Greeting returns"),
    (detail("C", 3, True), "bad", "Same squares return")], 300, 304, 3,
    "Three selected views of the right side of the greeting. As the sleeping face moves, the coloured squares disappear and return in the same places. The prompt stays damaged."))
