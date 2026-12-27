"""AGSL on the Lenovo TB522FU. Run with python3 figures/agsl.py."""
from figlib import PW, PANEL, OUTLINE, INK, QUIET, TONE, rect, path, text, pair, save

# Red read back from the isolated product on 28 December 2026.
inputs = (238, 239)
sampled = (255, 119)
uniform = (134, 119)


def swatch(x, y, v, red=False):
    fill = f'#{v:02x}' + ('0000' if red else f'{v:02x}'*2)
    ink = '#fff' if red and v < 255 else '#000'
    return (rect(x, y, 170, 78, fill, 12, OUTLINE if v > 230 and not red else None)
            + text(x+85, y+49, str(v), 28, ink, 600, 'middle'))


def product_panel(values):
    body = rect(0, 0, PW, 238, PANEL, 18)
    body += text(105, 33, 'Input gray', 19, QUIET, 500, 'middle')
    body += text(343, 33, 'Red channel', 19, QUIET, 500, 'middle')
    for y, x, v in zip((48, 140), inputs, values):
        body += swatch(20, y, x) + swatch(258, y, v, red=True)
        body += path(f'M209 {y+39}h30m-10 -10l10 10l-10 10', stroke=QUIET, sw=3)
    return body


save("graphics/adreno/assets/agsl-sampled-red.svg", pair(
    product_panel(sampled), product_panel(uniform), 238, "From the image", "From a uniform",
    "Isolated product. For input grays 238 and 239, the red channel is 255 and 119 "
    "when sampled from the image, and 134 and 119 with a uniform."))

# Measured red for the full effect at 80% lift, in input order from black to white.
original = [0, 2] + [255] * 237 + [240, 241, 242, 243, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255]
normalized = [
    0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19, 21, 22, 24, 26,
    27, 29, 30, 32, 34, 35, 37, 38, 40, 41, 43, 44, 46, 47, 49, 50,
    52, 53, 54, 56, 57, 59, 60, 61, 63, 64, 65, 67, 68, 69, 71, 72,
    73, 75, 76, 77, 78, 80, 81, 82, 83, 84, 86, 87, 88, 89, 90, 92,
    93, 94, 95, 96, 97, 98, 99, 101, 102, 103, 104, 105, 106, 107, 108, 109,
    110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125,
    126, 127, 128, 129, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 138, 139,
    140, 141, 142, 143, 144, 144, 145, 146, 147, 148, 149, 149, 150, 151, 152, 153,
    153, 154, 155, 156, 157, 157, 158, 159, 160, 160, 161, 162, 163, 163, 164, 165,
    166, 167, 167, 168, 169, 170, 170, 171, 172, 173, 173, 174, 175, 176, 176, 177,
    178, 179, 179, 180, 181, 181, 182, 183, 184, 184, 185, 186, 187, 187, 188, 189,
    190, 190, 191, 192, 192, 193, 194, 195, 195, 196, 197, 198, 198, 199, 200, 201,
    201, 202, 203, 204, 204, 205, 206, 207, 207, 208, 209, 210, 211, 211, 212, 213,
    214, 215, 215, 216, 217, 218, 219, 219, 220, 221, 222, 223, 223, 224, 225, 226,
    227, 227, 228, 229, 230, 231, 232, 233, 233, 234, 235, 236, 237, 238, 239, 240,
    241, 242, 243, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255,
]
assert len(original) == len(normalized) == 256
width = PW - 4
edges = [round(i * width / 256) + 2 for i in range(257)]
mid = (edges[85]+edges[86])/2


def ramp_panel(output, kind):
    body = ""
    for y, row, label, tone in [(36, range(256), "Input", "note"), (144, output, "Output", kind)]:
        body += text(0, y-15, label, 19, INK, 500)
        if label == "Output":
            body += text(PW, y-15, "80% lift", 18, QUIET, 400, "end")
        accent = TONE[tone][2]
        body += text(mid, y-15, str(row[85]), 20, accent, 600, "middle")
        body += path(f"M{mid-7} {y-10}h14l-7 10Z", accent)
        body += rect(1, y-1, width+2, 58, OUTLINE)
        body += '<g shape-rendering="crispEdges">'
        for j, v in enumerate(row):
            body += rect(edges[j], y, edges[j+1]-edges[j], 56, "#" + f"{v:02x}"*3)
        body += '</g>'
    return body


alt = ("Full shadow lift at 80% on the TB522FU GPU. All 256 red values are shown as gray. "
       "The original shader turns gray 85 white (255). The corrected shader lifts it to 115.")
markup = pair(ramp_panel(original, "bad"), ramp_panel(normalized, "good"), 201, "On 0–255", "On 0–1", alt)
save("android/video/assets/camera-lift-ramp.svg", markup)
