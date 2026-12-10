"""Shot 26 (frames 3017..3036): a pale clawing hand pressed on a grey-green wall with ruled height lines and stencilled "130" / "120"; blood on the palm and dark streaks running up the wall from the fingertips."""
from dn import *
import skia

from .s26_handwall_hand import draw_hand, draw_hand_shadow, draw_streaks


# per-frame shake (dx, dy) of the wall and of the hand, relative to 3026
SHAKE_WALL = {3017: (-1.84, 4.12), 3018: (-1.84, 4.12), 3019: (-1.84, 4.13), 3020: (-0.07, 1.02),
              3021: (0.93, -0.37), 3022: (1.86, -2.02), 3023: (1.89, -2.21), 3024: (1.90, -2.50),
              3025: (0.07, -0.86), 3026: (0.0, 0.0), 3027: (-0.19, 0.92), 3028: (-0.21, 0.92),
              3029: (-0.23, 0.93), 3030: (-0.54, 2.29), 3031: (-0.27, 3.23), 3032: (-0.32, 4.04),
              3033: (-0.41, 4.07), 3034: (-0.40, 4.09), 3035: (-2.12, 4.26), 3036: (-2.94, 4.67)}
SHAKE_HAND = {3017: (-1.90, 3.98), 3018: (-1.90, 3.98), 3019: (-1.90, 3.98), 3020: (-0.04, 0.90),
              3021: (0.97, -0.53), 3022: (1.93, -2.15), 3023: (1.95, -2.46), 3024: (1.99, -2.82),
              3025: (0.68, -0.98), 3026: (0.0, 0.0), 3027: (-0.95, 0.93), 3028: (-1.08, 0.90),
              3029: (-1.18, 0.87), 3030: (-0.87, 2.44), 3031: (-0.58, 3.33), 3032: (-0.31, 4.20),
              3033: (-0.79, 4.20), 3034: (-0.91, 4.28), 3035: (-2.26, 4.74), 3036: (-3.06, 4.90)}


def shake(table, f):
    i = int(math.floor(f))
    i = min(max(i + 1, 3017), 3036)
    j = min(i + 1, 3036)
    t = min(max(f - i, 0.0), 1.0)
    a, b = table[i], table[j]
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t


import math  # noqa: E402

RULE_XL, RULE_XR = 1100, 1900
RULE_Y0, RULE_PITCH = 98, 90
#             shift tilt width strength
RULE_LINES = [(-1, -7, 7, 0.12), (0, 0, 8, 0.28), (-4, -3, 8, 0.30), (2, -2, 8, 0.25),
              (9, -6, 14, 0.42),                                   # the heavy line of the "130" mark
              (4, -7, 9, 0.30), (-1, 4, 10, 0.38), (-7, -6, 8, 0.28), (-12, -1, 10, 0.30),
              (-2, 1, 15, 0.28)]                                   # the broad soft line of the "120" mark
# one more faint line just under the top edge, off the pitch: (y at the left end, y at the right end, width, strength)
RULE_EXTRA = [(26, 24, 8, 0.07)]
# vertical stripes, each a straight line: (x at the top edge, x at the bottom edge, width, strength)
VSTRIPES = [(139, 137, 11, 0.40), (766, 772, 17, 0.34), (1090, 1091, 20, 0.36)]


def rule_lines():
    """[(y at RULE_XL, y at RULE_XR, width, strength)] for every ruled line"""
    out = list(RULE_EXTRA)
    for k, (shift, tilt, w, a) in enumerate(RULE_LINES):
        y = RULE_Y0 + k * RULE_PITCH + shift
        out.append((y, y + tilt, w, a))
    return out


N130_1 = path("879,440! 893,437! 895,525! 881,526!")
N130_3 = "913,456,11 919,444,13 932,437,13 946,438,13 956,447,13 958,460,12 951,471,12 938,477,12"
N130_3B = "925,474,9 938,476,12 952,482,13 960,496,14 957,511,14 944,521,13 927,521,12 915,511,10"
N130_0 = (998.5, 477.5, 20.5, 38.5, 16)

N120_1 = path("880,866! 893,863! 895,948! 882,949!")
N120_2 = "922,884,11 930,868,12 944,862,12 957,868,12 961,884,12 955,903,12 941,920,12 927,938,12 924,946,8"
N120_2B = "922,945,10 945,946,11 966,944,10"
N120_0 = (1010.0, 905.0, 17.5, 39.0, 15)


# faint "140" cut by the top edge (x 880..1030, y < 35)
N140 = [("884,-10,10 886,25,10 887,32,6", None), ("930,-10,8 918,15,10 950,18,10 965,18,6", None),
        ("950,-10,9 951,30,8", None)]
MARK = path("1716,508 1728,504 1738,512 1740,528 1733,542 1720,546 1712,536 1716,524")


def wall(c):
    c.drawPaint(paint(shader=lin((0, 0), (0, 1080),
                                 ["#090b0b", "#172628", "#456152", "#86a48e", "#acbab0"],
                                 [0.0, 0.22, 0.47, 0.80, 1.0])))
    # the left side is a little darker, and the wall above/around the hand darker still
    c.drawPaint(paint(shader=rad((470, 120), 520, ["#00000060", "#00000040", "#00000000"], [0, 0.55, 1])))
    c.drawPaint(paint(shader=lin((0, 0), (900, 0), ["#00000030", "#00000010", "#00000000"], [0, 0.5, 1])))
    for (xt, xb, w, a) in VSTRIPES:
        k = (xb - xt) / 1080.0
        stroke(c, line(xt - 10 * k, -10, xt + 1090 * k, 1090), "#d4ddd8", w, a=a, blur=2.2)
    for (yl, yr, w, a) in rule_lines():
        k = (yr - yl) / float(RULE_XR - RULE_XL)
        x0, x1 = RULE_XL - 8, 1930
        stroke(c, line(x0, yl + (x0 - RULE_XL) * k, x1, yl + (x1 - RULE_XL) * k), "#d4ddd8", w, a=a, blur=2.0)
    # stencilled numbers
    with layer(c, a=0.42, blur=1.4):
        fill(c, N130_1, "#dfe8e2")
        taper(c, N130_3, color="#dfe8e2")
        taper(c, N130_3B, color="#dfe8e2")
        cx, cy, rx, ry, w = N130_0
        stroke(c, ellipse(cx, cy, rx, ry), "#dfe8e2", w, closed=True)
    with layer(c, a=0.08, blur=2.5):
        for spec, _ in N140:
            taper(c, spec, color="#e0e8e2")
        stroke(c, ellipse(1005, 0, 20, 34), "#e0e8e2", 14, closed=True)
    fill(c, MARK, "#2f453c", a=0.35, blur=4)
    with layer(c, a=0.16, blur=2.0):
        fill(c, N120_1, "#e8f0ea")
        taper(c, N120_2, color="#e8f0ea")
        taper(c, N120_2B, color="#e8f0ea")
        cx, cy, rx, ry, w = N120_0
        stroke(c, ellipse(cx, cy, rx, ry), "#e8f0ea", w, closed=True)


_WALL = {}


def draw(c, f, ctx):
    wx, wy = shake(SHAKE_WALL, f)
    hx, hy = shake(SHAKE_HAND, f)
    c.drawPaint(paint("#0b0f10"))
    with xf(c, wx, wy):
        wall(c)
        draw_streaks(c)
    with xf(c, hx, hy):
        draw_hand_shadow(c)
        draw_hand(c)
