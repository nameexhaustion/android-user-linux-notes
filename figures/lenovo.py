"""Figures for faults on Lenovo devices. Run: python3 figures/lenovo.py"""
from figlib import *

W, H = 210, 130


def page(menu, dim=0):
    """A browser window with an ordinary page, its own layer. The menu is a layer above and stays bright."""
    b = rect(0, 0, W, H, SURFACE) + rect(0, 0, W, 26, "#DDE3EA") + rect(8, 6, 78, 20, SURFACE, 6)
    b += lines(18, 12, [50], h=7, fill=QUIET)
    b += at(12, 38, landscape(84, 54, "mint")) + lines(108, 40, [84, 66, 78], 18, 8) + lines(12, 104, [180, 130], 14, 7)
    if dim:
        b += rect(0, 0, W, H, "#000000", extra=f'opacity="{dim:g}"')
    if menu:
        b += rect(116, 24, 86, 78, SURFACE, 8, OUTLINE) + lines(126, 36, [60, 48, 64, 40], 16, 7, "#5F6368")
    return b


bad = [(page(i % 2, .38 if i % 2 else 0), "bad" if i % 2 else None, "Page darker" if i % 2 else "Menu closed") for i in range(4)]
good = [(page(i % 2), "good", "Menu open" if i % 2 else "Menu closed") for i in range(4)]
save("devices/lenovo/assets/hdr-capable-window-dims.svg", strip(
    bad + good, W, H, 4,
    "A web page in eight frames. With extended range all the time, the page is darker whenever the menu is open. With full range until HDR plays, it is equally bright in all frames.",
    [("Always extended range", "bad", 0), ("Full range until HDR plays", "good", 4)]))
