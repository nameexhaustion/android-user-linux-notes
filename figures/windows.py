"""Figures for menus, keyboards, window sizes and jumping video. Run: python3 figures/windows.py"""
from figlib import *

FW, FH = 236, 150
BAD, GOOD = TONE["bad"][2], TONE["good"][2]


# ---- A menu that closes on the click

def menu(state):
    """state: closed, open, press or done."""
    done = state == "done"
    s = rect(0, 0, FW, FH, SURFACE) + rect(0, 0, FW, 30, "#DDE3EA") + rect(8, 6, 66, 24, SURFACE, 6) + lines(16, 15, [44], h=7, fill=QUIET)
    if done:
        s += rect(78, 6, 66, 24, PRIMARY_BOX, 6) + lines(86, 15, [44], h=7, fill=PRIMARY)
    s += "".join(circle(FW - 14, 10 + i * 5, 1.7, INK) for i in range(3))
    s += lines(14, 48, [70, 90] if done else [96, 78, 90, 60, 84], 18, 8, PRIMARY_BOX if done else "#C7CDD6")
    if state in ("open", "press"):
        s += rect(122, 26, 106, 104, SURFACE, 8, "#8A9099")
        if state == "press":
            s += rect(126, 32, 98, 26, PRIMARY_BOX, 5)
        s += lines(134, 41, [62, 74, 50, 68], 24, 8, QUIET)
    return s + (cursor(212, 17, .8) if state == "closed" else cursor(176, 44, .8))


save("android/windows-and-input/assets/menu-closes-on-click.svg", strip(
    [(menu("closed"), None, "Before the click"), (menu("open"), None, "Menu opens"), (menu("closed").replace("translate(212 17)", "translate(176 44)"), "bad", "Click: menu gone"),
     (menu("closed").replace("translate(212 17)", "translate(176 44)"), "bad", "Nothing happens"),
     (menu("closed"), "good", "Before the click"), (menu("open"), "good", "Menu opens"), (menu("press"), "good", "Click: item pressed"), (menu("done"), "good", "New tab opens")],
    FW, FH, 4,
    "Eight numbered frames of a click on a browser menu. Before the fix the menu opens in frame 2, is gone in frame 3, and nothing happens. After it, the menu stays open, the item is pressed and a new tab opens.",
    [("Exit taken as leaving", "bad", 0), ("Exit ignored during a press", "good", 4)]))


# ---- A keyboard that comes and goes

def typed(s, up):
    b = rect(0, 0, FW, FH, "#FAFBFD") + rect(0, 0, FW, 22, "#DDE3EA") + text(10, 16, "Terminal", 14, INK, 500)
    b += text(10, 44, "$ " + s, 17, INK, 500, mono=True) + rect(10 + 10.2 * (len(s) + 2), 30, 9, 18, INK)
    if up:
        b += rect(0, 70, FW, 80, "#D5DAE3")
        for r, n in enumerate((10, 9, 7)):
            x0 = (FW - n * 22.4) / 2
            b += "".join(rect(x0 + i * 22.4 + 1.5, 76 + r * 18, 19.4, 15, SURFACE, 3) for i in range(n))
        b += rect(62, 131, 112, 14, SURFACE, 3)
    return b


save("android/windows-and-input/assets/sogou-keyboard-bobs.svg", strip(
    [(typed("m", False), None, "One key typed"), (typed("ma", True), "bad", "Keyboard rises"), (typed("ma", False), None, "Put away"),
     (typed("mak", True), "bad", "Rises again")], FW, FH, 4,
    "Four numbered frames of typing on a physical keyboard. The on-screen keyboard covers the lower half in frames 2 and 4 and is gone in frames 1 and 3."))


# ---- Black before a SurfaceView's first frame

def surface(state):
    """state: home, old, black or live."""
    page = landscape(FW, FH, "mint")
    if state == "home":
        return page + "".join(rect(20 + i * 52, 106, 38, 30, SURFACE if i != 1 else PRIMARY, 9) for i in range(4))
    if state == "black":
        return rect(0, 0, FW, FH, "#000000")
    return (rect(0, 0, FW, FH, SURFACE) + rect(0, 0, FW, 26, "#DDE3EA") + text(10, 18, "Notes", 14, INK, 500) + rect(0, 26, 64, FH, PANEL)
            + lines(10, 42, [44, 36, 42], 18, 7) + lines(78, 42, [140, 118, 132, 90] + ([110] if state == "live" else []), 18, 8))


save("android/windows-and-input/assets/surfaceview-black-first-frames.svg", strip(
    [(surface("home"), None, "App tapped"), (surface("old"), None, "Android's snapshot"), (surface("black"), "bad", "Black window"),
     (surface("live"), None, "App's first picture")], FW, FH, 4,
    "Four numbered frames of returning to a notes app: the home screen, Android's snapshot of the app, a completely black window, and the app's first new picture."))


# ---- X11 scale: one app drawn at two scales

def chat(w, h, s):
    """A chat app filling w by h. s: drawing units per CSS pixel."""
    W, H = w / s, h / s
    b = rect(0, 0, W, H, SURFACE) + rect(0, 0, 130, H, PANEL) + rect(0, 0, W, 34, "#DDE3EA")
    for i, t in enumerate(("File", "Edit", "View")):
        b += text(12 + i * 44, 23, t, 16, INK, 500)
    b += rect(10, 46, 110, 30, PRIMARY_BOX, 8) + lines(22, 57, [70], h=8, fill=ON_PRIMARY_BOX)
    b += lines(22, 96, [84, 66, 90, 58, 78, 88, 62, 74, 80, 56, 90, 70, 84, 60, 76, 88, 64, 82, 70, 58][:max(1, int((H - 100) / 28))], 28, 8)
    x, room = 154, W - 154 - 24
    col = min(room, 560)
    x += (room - col) / 2
    y, k = 58, 0
    while y < H - 100:
        n = (.95, .8, .9, .55)
        if k % 2:
            b += lines(x, y, [col * f for f in n], 20, 9)
            y += 98
        else:
            b += rect(x + col * .45, y, col * .55, 38, PRIMARY_BOX, 16) + lines(x + col * .45 + 16, y + 15, [col * .4], h=9, fill="#7C9CD0")
            y += 58
        k += 1
    b += rect(x, H - 58, col, 42, SURFACE, 21, OUTLINE, 2) + circle(x + col - 22, H - 37, 13, PRIMARY)
    return clip(0, 0, w, h, at(0, 0, b, s), 14) + rect(0, 0, w, h, "none", 14, "#8A9099")


save("linux/x11-and-wayland/assets/x11-gdk-scale-twice.svg", pair(
    chat(PW, 290, PW / (3438 / 7.5)), chat(PW, 290, PW / (3438 / 2.5)), 290, "GDK_SCALE set: 7.5×", "Not set: 2.5×",
    "The same chat window twice. With GDK_SCALE set, the menu and one or two messages fill it. Without it, everything is a third of that size and a whole conversation fits."))
save("linux/apps/assets/electron-x11-shrunk-window.svg", pair(
    chat(PW, 290, .8 * .56), chat(PW, 290, .8), 290, "Shrunk to 56%", "Normal size",
    "The same chat window twice at the same size. On the left everything in it is drawn at 56 percent, so its text is tiny. On the right it has its normal size."))


# ---- Honor's dock with a density override. Bottom of the screen, 0.3 units per pixel.

def dock(inset):
    w, h, k = PW, 260, .3
    up, bar = inset * k, 227 * k
    s = landscape(w, h, "mint")
    s += at(40, 20, window(368, h - 20 - bar - 8 - up, lines(20, 20, [300, 250, 280, 220], 24), "Notes"))
    icons = "".join(rect(76 + i * 52, 13 - up, 42, 42, c, 12) for i, c in enumerate(("#0B57D0", "#146C2E", "#E8A33D", "#A65A6A", "#5C8DB8", "#5F6368")))
    s += at(0, h - bar, clip(48, 0, w - 96, bar, rect(48, 0, w - 96, bar, "#F4F6FA") + icons))
    if inset:
        s += rect(48, h - up, w - 96, up, TONE["bad"][0]) + text(w / 2, h - up / 2 + 6, "empty strip, 120 px", 17, TONE["bad"][1], 500, "middle")
    return clip(0, 0, w, h, s, 16) + rect(0, 0, w, h, "none", 16, "#8A9099")


save("devices/honor/assets/density-override-dock.svg", pair(
    dock(120), dock(0), 260, "Density override", "After the reset",
    "The bottom of the tablet's screen twice. With the density override, an empty strip lies under the dock's icons, which are cut off at the top, and the app above ends higher. After the reset the icons are whole."))


# ---- ZUI's fixed floating window, in the measured coordinates of a 3840 by 2560 screen

K = PW / 3840
SH = 2560 * K


def screen(body):
    return clip(0, 0, PW, SH, landscape(PW, SH, "mint") + rect(0, 0, PW, SH, "#FFFFFF", extra='opacity=".35"') + body, 14) + rect(0, 0, PW, SH, "none", 14, "#5F6368", 2)


def asked():
    s = ""
    for x, y, w, h, t, ty in ((40, 70, 3760, 2420, "3760 × 2420", 26), (640, 427, 2560, 1707, "2560 × 1707", 26), (960, 640, 1920, 1280, "1920 × 1280", 96), (300, 300, 600, 400, "600 × 400", 0)):
        s += rect(x * K, y * K, w * K, h * K, SURFACE, 6, PRIMARY, 2, 'fill-opacity=".55"')
        if ty:
            s += text((x + w / 2) * K, y * K + ty - 4, t, 16, ON_PRIMARY_BOX, 500, "middle")
    return screen(s + text(300 * K + 3, 300 * K + 27, "600 ×", 15, ON_PRIMARY_BOX, 500) + text(300 * K + 3, 300 * K + 43, "400", 15, ON_PRIMARY_BOX, 500))


def opened():
    x, y, w, h = 2417 * K, 256 * K, 1265 * K, 2048 * K
    return screen(at(x, y, window(w, h, lines(14, 16, [112, 90, 104, 70], 22), "App", r=8)) + rect(x, y, w, h, "none", 8, BAD, 3)
                  + text(x + w / 2, y + h - 40, "1265 × 2048", 18, TONE["bad"][1], 500, "middle") + text(x + w / 2, y + h - 18, "every time", 16, TONE["bad"][1], 400, "middle"))


save("devices/lenovo/assets/zui-fixed-floating-size.svg", pair(
    opened(), asked(), SH, "What ZUI opened", "What the app asked for",
    "The tablet's screen twice. On the right, four requested window sizes from 600 by 400 to 3760 by 2420 pixels. On the left, the one tall window of 1265 by 2048 pixels that opened each time, near the right edge.",
    ("bad", "note")))


# ---- Wallpaper that stays dark behind a see-through window

def terminal(dark):
    w, h = PW, 260
    b = rect(0, 0, w, h, "#17191F") if dark else landscape(w, h) + rect(0, 0, w, h, "#17191F", extra='opacity=".45"')
    b += rect(0, 0, w, 36, "#2B2E35") + text(16, 24, "Terminal", 16, "#F1F3F4", 500)
    for i, (t, c) in enumerate((("$ ls", "#F1F3F4"), ("Documents  Music  Pictures", "#A8D3F5"), ("$ _", "#F1F3F4"))):
        b += text(16, 68 + i * 28, t, 18, c, 500, mono=True)
    return clip(0, 0, w, h, b, 16) + rect(0, 0, w, h, "none", 16, "#8A9099")


save("devices/lenovo/assets/zui-dark-wallpaper.svg", pair(
    terminal(True), terminal(False), 260, "Wallpaper stays dark", "Floated, maximized again",
    "A full-screen see-through terminal twice. On the left only darkness lies behind the text. On the right the wallpaper's mountains show through."))


# ---- Video frames from the wrong moment

def film(t, bar):
    """t: where the balloon is in the clip, 0 to 1. bar: how far the player says it is."""
    pic = landscape(FW, FH - 26)
    x, y = 24 + t * (FW - 48), 62 - 26 * (1 - (2 * t - 1) ** 2)
    pic += path(f"M{x-7:g} {y+17:g}l3 12h8l3 -12", stroke=INK, sw=1.6) + circle(x, y, 19, "#D9483B") + rect(x - 5, y + 27, 10, 8, "#7A4A21", 2)
    yb = FH - 13
    return (rect(0, 0, FW, FH, "#EDF1F7") + clip(0, 0, FW, FH - 26, pic) + path(f"M10 {yb-6}l10 6l-10 6Z", INK) + rect(30, yb - 2, FW - 44, 4, "#C4C7C5", 2)
            + rect(30, yb - 2, (FW - 44) * bar, 4, PRIMARY, 2) + circle(30 + (FW - 44) * bar, yb, 6, PRIMARY))


now = (.34, .38, .42, .46)
save("linux/apps/assets/vaapi-av1-frames-out-of-order.svg", strip(
    [(film(t, b), k, n) for t, b, k, n in ((.34, .34, None, "Right moment"), (.95, .38, "bad", "Much later"), (.42, .42, None, "Right moment"), (.04, .46, "bad", "Much earlier"))]
    + [(film(t, t), "good", "Right moment") for t in now], FW, FH, 4,
    "Eight numbered frames of a balloon drifting to the right. Before the fix it jumps far ahead in frame 2 and far back in frame 4, while the player's progress bar moves evenly. After the fix it drifts steadily.",
    [("Hidden frames sent too late", "bad", 0), ("Hidden frames sent at once", "good", 4)]))
