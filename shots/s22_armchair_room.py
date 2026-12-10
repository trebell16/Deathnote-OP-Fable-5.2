"""Shot 22: the room behind the figures (wall, sconces, picture frame, clock, glass lamp, panelling)."""
import math

from dn import *
import skia

from .s22_armchair_cam import _WALL, from_frame

# art extent of the wall layer over the whole camera move (key coords)
X0, Y0, X1, Y1 = -30, -320, 1950, 1400

# ---------------------------------------------------------------------------------------- sconce
# typed on frame 2841 (left sconce, screen coords); the right one is the same casting 690 px to the right
SC_SPIKE = path("570,212 574,260 580,330 588,400 596,450 600,475 604,450 612,400 620,330 626,260 630,212 614,204 588,204")
SC_BODY = path("600,36 604,50 606,70 610,90 626,100 630,120 632,150 628,180 620,205 600,215 580,205 572,180 "
               "568,150 570,120 574,100 590,90 594,70 596,50")
SC_ARM_L = "504,160 504,186 512,212 526,232 542,238 556,226 568,206"
SC_ARM_R = "706,156 704,184 696,212 680,232 664,238 648,226 634,206"
SC_SCROLL_L = "520,236 532,224 546,214 560,212"
SC_SCROLL_R = "684,236 670,224 656,214 642,212"
SC_CUP_L = path("484,148 522,148 518,160 488,160")
SC_CUP_R = path("690,146 724,146 720,158 694,158")
CANDLE_L = path("488,150! 488,60 490,40 497,28 503,26 509,32 514,48 516,70 517,150!")
CANDLE_R = path("693,148! 693,62 696,40 703,28 709,26 715,34 719,50 721,72 721,148!")
SC_BEADS = [(597, 48, 4), (600, 63, 4), (597, 77, 4), (592, 88, 5), (602, 100, 5), (572, 103, 6), (623, 103, 6),
            (575, 123, 7), (622, 122, 7), (597, 130, 5), (579, 160, 7), (617, 158, 7), (572, 175, 6), (630, 177, 6),
            (599, 165, 5), (592, 195, 5), (607, 195, 5), (550, 200, 5), (659, 205, 6)]


def _sconce(c, dx):
    with xf(c, dx, 0):
        stroke(c, SC_ARM_L, "#3a2414", 9)
        stroke(c, SC_ARM_R, "#3a2414", 9)
        stroke(c, SC_ARM_L, "#9a6a34", 2.5, a=0.5)
        stroke(c, SC_ARM_R, "#9a6a34", 2.5, a=0.5)
        stroke(c, SC_SCROLL_L, "#4a2c16", 7)
        stroke(c, SC_SCROLL_R, "#4a2c16", 7)
        fill(c, SC_SPIKE, shader=lin((572, 0), (628, 0), ["#2a170e", "#3a2212", "#4a2e16", "#36200f", "#26150c"],
                                     [0, 0.3, 0.48, 0.7, 1]))
        taper(c, "599,196,6 598,260,5 598,330,3 599,400,1.5 600,440,0.5", color="#d9b245", a=0.8)
        fill(c, SC_BODY, shader=lin((570, 0), (630, 0), ["#3a2414", "#55381c", "#6a4a24", "#55381c", "#3a2414"]))
        for (x, y, r) in SC_BEADS:
            fill(c, circle(x, y, r * 0.7), "#f4c860", a=0.85)
        fill(c, SC_CUP_L, "#3c2414")
        fill(c, SC_CUP_R, "#3c2414")
        fill(c, ellipse(502, 70, 24, 62), "#ffc860", a=0.35, blur=12)
        fill(c, ellipse(707, 70, 24, 62), "#ffc860", a=0.35, blur=12)
        fill(c, CANDLE_L, shader=lin((0, 30), (0, 150), ["#f0a030", "#f4cc6a", "#ecc874", "#d6b070"], [0, 0.25, 0.6, 1]))
        fill(c, CANDLE_R, shader=lin((0, 30), (0, 150), ["#f0a030", "#f4cc6a", "#ecc874", "#d6b070"], [0, 0.25, 0.6, 1]))


# ---------------------------------------------------------------------------------------- clock (key coords)
CLOCK_TOP = path("1612,200! 1616,170 1630,150 1652,138 1680,134 1708,138 1730,150 1744,170 1748,200!")
CLOCK_CORNICE = path("1552,212! 1810,212! 1806,262! 1556,262!")
CLOCK_BODY = path("1562,260! 1800,260! 1796,572! 1566,572!")
CLOCK_GLASS = path("1592,288! 1772,288! 1770,532! 1594,532!")
SHADOW_R = path("1792,262! 1830,280 1862,330 1900,420 1950,470! 1950,700! 1796,700!")


def _clock(c):
    fill(c, SHADOW_R, "#170c0b", blur=10)
    fill(c, CLOCK_BODY, "#2c1612", blur=3)
    fill(c, CLOCK_CORNICE, "#2a140f", blur=3)
    fill(c, CLOCK_TOP, "#36201a", blur=4)
    stroke(c, "1622,196 1630,170 1650,150 1680,141 1712,146 1734,162 1744,190", "#8a6a54", 4, a=0.6, blur=3)
    stroke(c, "1640,186 1660,166 1690,160 1716,170", "#6a4a3a", 3, a=0.6, blur=3)
    fill(c, CLOCK_GLASS, shader=lin((1680, 288), (1680, 532), ["#4f3127", "#553a28", "#47302a", "#3d2a24"]), blur=4)
    stroke(c, path("1630,345 1660,318 1720,325 1745,350 1750,382 1745,420 1735,455 1700,476 1660,470 1630,440 1622,390",
                   closed=True), "#8a6a42", 7, a=0.35, blur=5)
    fill(c, ellipse(1690, 316, 26, 17), "#9a7448", a=0.6, blur=4)
    taper(c, "1676,330,2 1677,365,8 1680,400,7 1690,460,2", color="#8a6a42", a=0.4, blur=4)
    taper(c, "1690,395,1 1715,405,3 1742,422,1", color="#3a2618", a=0.7, blur=1.5)
    fill(c, ellipse(1678, 372, 6, 6), "#b08858", a=0.5, blur=3)
    stroke(c, "1576,262 1576,568", "#4a2a20", 6, a=0.6, blur=3)
    stroke(c, "1556,214 1806,214", "#5a3426", 3, a=0.6, blur=2)
    fill(c, circle(1600, 160, 5), "#c9a07a", a=0.6, blur=2)
    fill(c, circle(1590, 200, 5), "#c9a07a", a=0.5, blur=2)


# ---------------------------------------------------------------------------------------- glass lamp (key coords)
BOTTLE = path("150,282 204,282 200,300 198,340 202,380 214,410 232,450 242,500 244,560 240,574! 120,574! "
              "116,560 120,500 132,450 148,410 156,380 156,340 154,300")


def _bottle(c):
    fill(c, BOTTLE, "#3a2219", a=0.45, blur=3)
    with clip(c, BOTTLE):
        fill(c, rect(110, 430, 140, 150), shader=lin((0, 430), (0, 575), ["#5a2a1e00", "#5a2a1e88", "#4a2018aa"]), blur=4)
    stroke(c, "148,286 205,286", "#c8b0a0", 5, a=0.85, blur=1.5)
    stroke(c, "150,292 150,400 128,450 120,520 125,565", "#6a4434", 2.5, a=0.6, blur=2)
    stroke(c, "202,300 205,380 222,430 232,480 238,540 236,572", "#8a5a40", 2.5, a=0.6, blur=2)
    taper(c, "192,330,1 195,360,5 199,395,8 204,425,8 208,445,3 212,455,1", color="#f0a040", blur=2)
    taper(c, "196,370,0.5 199,400,3 203,425,3 206,440,0.5", color="#ffe0a0", a=0.8, blur=1.5)
    fill(c, ellipse(218, 478, 5, 8, -15), "#d88a50", a=0.85, blur=2)
    fill(c, ellipse(154, 443, 7, 5, -20), "#c09080", a=0.7, blur=2)
    stroke(c, "160,450 161,500 162,540", "#7a5a4a", 2, a=0.6, blur=1.5)
    stroke(c, "150,545 200,548", "#6a4030", 3, a=0.5, blur=2)

# ---------------------------------------------------------------------------------------- panelling
def _panels(c):
    # dado rail and its shadow, left and right (key y 572..600, second band 650..668)
    for (x0, x1) in ((X0, 300), (1560, X1)):
        fill(c, rect(x0, 572, x1 - x0, 12), "#5a3423", blur=2)
        fill(c, rect(x0, 584, x1 - x0, 50), "#14090a", blur=4)
        fill(c, rect(x0, 648, x1 - x0, 18), "#3a1e17", blur=3)
        fill(c, rect(x0, 668, x1 - x0, 40), "#1a0d0b", blur=6)
    # thin highlight on the lower rail, middle moulding band (y 880..895)
    for (x0, x1) in ((X0, 300), (1560, X1)):
        stroke(c, "%d,660 %d,660" % (x0, x1), "#6a3a28", 2.5, a=0.7, blur=1.5)
        fill(c, rect(x0, 880, x1 - x0, 16), "#2c1712", blur=3)
    for (x, y, w, h) in ((62, 700, 150, 178), (62, 915, 150, 420), (1745, 700, 190, 175), (1745, 905, 190, 430)):
        stroke(c, "%g,%g! %g,%g! %g,%g!" % (x, y + h, x, y, x + w, y), "#33190f", 4, a=0.45, blur=3)
        stroke(c, "%g,%g! %g,%g! %g,%g!" % (x, y + h, x + w, y + h, x + w, y), "#0c0605", 4, a=0.45, blur=3)


def draw_wall(c):
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(X0, Y0, X1, Y1))
    xs_top = [257, 605, 933, 1295, 1650]           # art x; the two pool tones sit on the sconce centres; ends hold
    top = ["#502419", "#be7436", "#6f2915", "#b5662d", "#6b2518"]
    xs_low = [235, 650, 1380, 1530, 1870]          # the end tones hold out to X0 and X1
    low = ["#3b1b13", "#622218", "#5a2419", "#5a2417", "#311d14"]
    pos_t = [(x - X0) / float(X1 - X0) for x in xs_top]
    pos = [(x - X0) / float(X1 - X0) for x in xs_low]
    fill(c, rect(X0, Y0, X1 - X0, Y1 - Y0), shader=lin((X0, 0), (X1, 0), low, pos))
    with layer(c):
        fill(c, rect(X0, Y0, X1 - X0, Y1 - Y0), shader=lin((X0, 0), (X1, 0), top, pos_t))
        fill(c, rect(X0, Y0, X1 - X0, Y1 - Y0), blend="dstin",
             shader=lin((0, -260), (0, 160), ["#000000ff", "#000000c0", "#00000000"], [0, 0.45, 1]))
    fill(c, rect(X0, 120, X1 - X0, 470), shader=lin((0, 120), (0, 580), ["#00000000", "#00000050"]))
    # lower wall below the rail is darker
    fill(c, rect(X0, 584, X1 - X0, Y1 - 584), shader=lin((0, 584), (0, 1380), ["#1e0f0c", "#160d0a", "#0b0604"]))
    _panels(c)
    # picture frame, top right (typed on 2841)
    with xf(c, m=from_frame(_WALL, 2841)):
        fill(c, rect(1718, -20, 240, 392), "#3a2418", blur=4)
        fill(c, rect(1748, -20, 210, 356), "#24130e", blur=4)
        stroke(c, "1722,-20! 1722,366! 1950,366!", "#5a4030", 5, a=0.8, blur=2.5)
        stroke(c, "1744,-20! 1744,338! 1950,338!", "#140a08", 5, a=0.8, blur=2.5)
        stroke(c, "1766,-20! 1766,320! 1950,320!", "#3a2418", 4, a=0.6, blur=3)
        with layer(c, blur=4.0):
            _sconce(c, 0)
            _sconce(c, 690)
    _clock(c)
    _bottle(c)
    c.restore()


def draw_flames(c, f):
    """candle flames above the four candles (wall cam, typed on 2841); in frame only from ~2820; slight flicker.
    Glows are radial gradients (a blurred layer over the frame was too slow)."""
    if f < 2815:
        return
    with xf(c, m=from_frame(_WALL, 2841)):
        for i, (x, y) in enumerate(((502, 26), (707, 26), (1192, 24), (1395, 26))):
            k = 1.0 + 0.08 * math.sin(f * 1.3 + i * 2.1) + 0.05 * math.sin(f * 2.9 + i)
            fill(c, rect(x - 130, y - 90, 260, 260), shader=rad((x, y + 40), 120 * k, ["#ffc86040", "#ffb05018", "#ffa04000"], [0, 0.45, 1]))
            fill(c, ellipse(x, y + 20, 16 * k, 40 * k), "#ffd070", a=0.35, blur=8)
            fill(c, ellipse(x, y + 4, 6, 15 * k), "#fff0b0", a=0.9, blur=3)
