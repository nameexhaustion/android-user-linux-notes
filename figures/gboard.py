"""Gboard corrects a word in the wrong field. Run: python3 figures/gboard.py"""
from figlib import *


def note(stale):
    word, kind = ("don't", "bad") if stale else ("tent", "good")
    b = text(22, 32, "Title", 20, QUIET, 500)
    b += rect(22, 43, PW - 44, 54, SURFACE, 8, OUTLINE) + text(38, 79, "To do", 27, mono=True)
    b += text(22, 132, "Note", 20, PRIMARY, 500)
    b += rect(22, 143, PW - 44, 72, SURFACE, 8, PRIMARY, 2.5)
    prefix, advance = "Bring a ", 16.2
    start = 38 + advance * len(prefix)
    b += rect(start - 3, 157, advance * len(word) + 6, 40, TONE[kind][0], 6)
    b += text(38, 187, prefix + word + " ", 27, mono=True)
    b += rect(start + advance * (len(word) + 1), 161, 2.5, 33, PRIMARY)
    return window(PW, 274, b, "Notes")


save("android/windows-and-input/assets/gboard-correction.svg", pair(
    note(True), note(False), 274, "Old correction applied", "Old correction blocked",
    "Two Notes windows titled To do. Autocorrect changes Bring a tent to Bring a don't on the left. The text stays Bring a tent on the right."))
