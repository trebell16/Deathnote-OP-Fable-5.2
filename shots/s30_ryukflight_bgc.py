"""s30 view 2, background of part C (3196..3218): towers at night seen from below, drawn once in the screen 255 px) and moved by CAM_C. Everything here is typed / generated: faces are 2D-perspective quads with generated window rows, the two glass towers in front carry typed glints."""
import math

from dn import *
import skia

# art rectangle of the cached background, in 3205 screen coordinates
AX0, AY0, AW, AH = -60.0, -340.0, 2040.0, 1490.0


def _lp(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def _qp(q, s, t):
    """point of a face: s across (left -> right), t down (top -> bottom); q = (TL, TR, BR, BL)"""
    return _lp(_lp(q[0], q[1], s), _lp(q[3], q[2], s), t)


def _qpath(q):
    return poly(" ".join("%.1f,%.1f" % p for p in q))


def facade(c, q, base, rows=0, cols=0, row_c="#70738a", col_c="#d4d4e4", row_w=6.0, col_w=6.0, fore=1.0,
           row_a=0.5, col_a=0.4, cells=None, seed=0, mottle=0.0):
    """One tower face as a 2D-perspective quad: base tone (colour or shader), window rows whose spacing shrinks
    toward the far (top) end by `fore`, pilaster columns, optional lit / dark window cells
    cells = (count, colour, alpha) and a soft mottling of the whole face."""
    shp = _qpath(q)
    with clip(c, shp):
        if isinstance(base, str):
            fill(c, shp, base)
        else:
            fill(c, shp, "#000", shader=base)
        if mottle > 0:
            tex_fill(c, shp, noise(0.004, 0.011, 3, seed + 3.0, gain=1.6), a=mottle, blend="soft")
        ts = [(i / float(rows)) ** fore for i in range(rows + 1)] if rows else []
        if cells and rows and cols:
            n, ccol, ca = cells
            r = rng_for("cells", seed)
            for _ in range(n):
                i = int(r.randint(0, rows))
                j = int(r.randint(0, cols))
                s0, s1 = (j + 0.18) / cols, (j + 0.82) / cols
                t0 = ts[i] + (ts[i + 1] - ts[i]) * 0.2
                t1 = ts[i] + (ts[i + 1] - ts[i]) * 0.85
                pp = [_qp(q, s0, t0), _qp(q, s1, t0), _qp(q, s1, t1), _qp(q, s0, t1)]
                fill(c, _qpath(pp), ccol, a=ca * (0.5 + 0.5 * r.rand()))
        for i in range(1, rows):
            t = ts[i]
            a, b = _qp(q, 0.0, t), _qp(q, 1.0, t)
            stroke(c, line(a[0], a[1], b[0], b[1]), row_c, row_w * (0.45 + 0.55 * t), a=row_a, cap="butt")
        for j in range(1, cols):
            s = j / float(cols)
            a, b = _qp(q, s, 0.0), _qp(q, s, 1.0)
            stroke(c, line(a[0], a[1], b[0], b[1]), col_c, col_w, a=col_a, cap="butt")


def red_light(c, x, y, r=9.0, a=1.0):
    with glow_layer(c, r * 1.1, 0.9 * a):
        fill(c, circle(x, y, r * 1.5), "#ff3d86")
    fill(c, circle(x, y, r * 0.55), "#ff86b4", a=0.9 * a, blur=1.5)


# ------------------------------------------------------------------------------------------------ far towers
SKY_STOPS = ["#30327a", "#2a2c6a", "#21225b", "#181c54", "#151848"]
SKY_POS = [0.0, 0.2, 0.42, 0.62, 1.0]

T_A = ((-60, -340), (96, -340), (104, 700), (-60, 700))            # far-left white tower
T_B = ((98, -22), (292, -34), (276, 660), (94, 660))               # white tower with window bands (roof at y -30)
T_OL = path("266,960! 264,300 268,100 282,20 308,-14 334,-24 360,-14 384,20 398,62 401,220 404,960!")
T_CL = ((605, -76), (748, -150), (746, 580), (566, 580))           # central tower, lit left face
T_CR = ((748, -150), (928, -72), (926, 580), (746, 580))           # central tower, shaded right face
T_S = ((1000, 300), (1160, 305), (1158, 580), (1002, 580))         # small tower under the sky slit
T_S_ROOF = path("1000,302! 1004,286 1036,270 1090,263 1140,277 1168,299! 1160,314 1100,302 1040,299")
T_R = ((1165, -340), (1336, -340), (1338, 620), (1167, 620))       # pale tower right of the sky slit
T_W = ((1336, -340), (1502, -340), (1500, 640), (1338, 640))       # white tower behind the right wing
T_P = ((1086, 300), (1140, 296), (1142, 720), (1088, 720))         # pale strip (visible from 3214 on)
T_D = ((1500, -340), (1742, -340), (1740, 520), (1500, 520))       # olive tower, upper right
T_E = ((1850, -340), (1990, -340), (1990, 1150), (1856, 1150))     # far-right pale tower
OLIVE_PATCH = path("92,560 106,532 138,517 168,524 181,548 186,600 181,670! 92,670!")


def draw_far(c):
    fill(c, rect(AX0, AY0, AW, AH), "#000", shader=lin((0, -340), (0, 700), ["#12150f", "#0d100b", "#0a0c0a"]))
    # sky slits
    sky = lin((0, -340), (0, 620), SKY_STOPS, SKY_POS)
    fill(c, poly("925,-340 1170,-340 1170,580 925,580"), "#000", shader=sky)
    fill(c, poly("628,-340 927,-340 927,-50 628,-50"), "#000", shader=sky)
    fill(c, poly("96,-340 630,-340 640,560 398,560 398,-26 96,-26"), "#000", shader=sky)
    fill(c, poly("1740,-340 1852,-340 1856,300 1740,300"), "#000",
         shader=lin((0, -340), (0, 300), ["#3a3e70", "#2e3457", "#272d52"]))
    with layer(c, blur=9.0):
        facade(c, T_A, lin((0, -340), (0, 700), ["#dcdcea", "#d0d0e2", "#b9bccd", "#a6a8bc"]), rows=30, cols=3,
               row_c="#8e90a6", col_c="#eeeef8", row_w=12, col_w=16, row_a=0.5, col_a=0.4, seed=11, mottle=0.8)
        facade(c, T_B, lin((0, -30), (0, 660), ["#c2c3d5", "#b4b6c8", "#a3a5ba", "#aeb0c4"]), rows=16, cols=3,
               row_c="#62657a", col_c="#e6e6f2", row_w=21, col_w=18, row_a=0.7, col_a=0.6, fore=0.92,
               cells=(22, "#55586e", 0.6), seed=12, mottle=0.85)
        fill(c, poly("98,-22 164,-26 160,660 94,660"), "#4e5168", a=0.22)        # darker zone x 100..160
        fill(c, OLIVE_PATCH, "#14180f", blur=7)
        fill(c, T_OL, "#000", shader=lin((266, 0), (404, 0), ["#161b10", "#12160e", "#0f120c", "#151912"]))
        taper(c, "270,640 268,420 270,200 284,40", 5, "#2a321e", a=0.6, w0=0.6, w1=0.3)
        fill(c, T_G, "#000", shader=lin((350, 300), (500, 300), ["#22261f", "#2c3038", "#333850", "#262a58"]),
             blur=12, a=0.9)
        taper(c, "388,224,2 400,256,8 430,330,11 465,378,8 482,396,2", color="#9296ac", a=0.6, blur=7)
        fill(c, T_X, "#d2d2e4", blur=3)
        # central tower
        facade(c, T_CL, lin((0, -150), (0, 560), ["#9c9ab0", "#a8a8bc", "#a2a2b6", "#8a8a9e"]), rows=15, cols=2,
               row_c="#6a6c80", col_c="#c8c8da", row_w=17, col_w=10, row_a=0.5, col_a=0.4, fore=0.95,
               cells=(8, "#d6d6e6", 0.5), seed=13, mottle=0.5)
        facade(c, T_CR, lin((0, -150), (0, 560), ["#585c6a", "#484b5a", "#3f4251", "#2a2c38", "#181a20"],
                            [0, 0.25, 0.5, 0.75, 1]), rows=22, cols=5, row_c="#8a8c9c", col_c="#1c1e28",
               row_w=6, col_w=7, row_a=0.33, col_a=0.4, fore=0.95, cells=(26, "#9a9cac", 0.5), seed=14,
               mottle=0.6)
        fill(c, ellipse(828, 160, 44, 16, 4), "#9c9cae", a=0.55, blur=8)          # light patch read on 3205
        stroke(c, line(747, -150, 746, 580), "#d0d0de", 3, a=0.35)
        # small tower: violet haze, dark roof cap, striped body
        fill(c, ellipse(985, 335, 70, 60), "#43206e", a=0.5, blur=26)
        facade(c, T_S, lin((0, 300), (0, 560), ["#5f5f72", "#57576a", "#3a3a48", "#282834"]), rows=9, cols=0,
               row_c="#2e2e3c", row_w=5, row_a=0.35, seed=15)
        for x, w, colr, a in ((1066, 17, "#c6c6d4", 0.85), (1120, 13, "#a2a2b6", 0.7), (1030, 12, "#75659c", 0.45),
                              (1092, 8, "#2a2a36", 0.5), (1146, 9, "#8a8a9e", 0.5)):
            fill(c, poly("%d,306 %d,306 %d,570 %d,570" % (x - w / 2, x + w / 2, x + w / 2 - 1, x - w / 2 - 1)),
                 colr, a=a)
        fill(c, ellipse(1064, 334, 20, 13, -8), "#dcdce8", a=0.85, blur=3)
        fill(c, T_S_ROOF, "#1e1e2a")
        taper(c, "1010,300 1060,292 1120,300 1164,304", 6, "#8c8ca0", a=0.6, w0=0.4, w1=0.4)
        # right of the sky slit
        facade(c, T_R, lin((1165, 0), (1338, 0), ["#8e90ac", "#c2c4da", "#b6b8ce", "#9498ae", "#767a8c"],
                           [0, 0.2, 0.45, 0.75, 1]), rows=26, cols=0, row_c="#7c7e96", row_w=11, row_a=0.3,
               seed=16, mottle=0.45)
        facade(c, T_W, lin((0, -340), (0, 640), ["#9ea2ba", "#aaafc7", "#b4b8d0"]), rows=24, cols=3,
               row_c="#8286a0", col_c="#c8cce0", row_w=10, col_w=10, row_a=0.4, col_a=0.35, seed=17, mottle=0.5)
        facade(c, T_P, "#8e8ea2", rows=10, cols=0, row_c="#6a6a80", row_w=8, row_a=0.4, seed=18)
        fill(c, poly("1146,470 1250,400 1300,345 1445,300 1445,900 1140,900"), "#0e110b", blur=8)
        taper(c, "1400,372 1402,450 1400,536", 20, "#20251a", a=0.8, w0=0.5, w1=0.5, blur=6)
        facade(c, T_D, lin((1500, 0), (1742, 0), ["#222518", "#2e3028", "#525757", "#2e2f28", "#272a1d"],
                           [0.08, 0.46, 0.6, 0.75, 0.89]), rows=0, cols=0, seed=19, mottle=0.3)
        facade(c, T_E, lin((0, -340), (0, 1100), ["#8c8ea0", "#7d7f8e", "#8e90a4", "#a4a4c0"]), rows=34, cols=2,
               row_c="#5e6074", col_c="#b4b4c8", row_w=9, col_w=10, row_a=0.4, col_a=0.4, seed=20, mottle=0.6)
    red_light(c, 748, -152)
    red_light(c, 928, -72)
    red_light(c, 396, 56, r=8)
    red_light(c, 292, -34, r=7)
    red_light(c, 240, -90, r=7, a=0.8)


# ------------------------------------------------------------------------------------------------ left glass tower
DL_OUT = path("352,1160! 356,960 366,880 385,800 410,720 440,640 470,585 502,550 540,535 600,535 642,546 690,575 "
              "730,620 760,670 775,740 781,820 778,1000 776,1160!")
DL_IN = path("532,546 494,580 479,640 465,700 451,760 433,830 413,900 399,960 392,1160! 776,1160! 778,1000 781,820 "
             "775,740 760,670 730,620 690,575 642,546 600,538 562,538")
# dark window dashes on the white strip (x, y, w, h, rot)
DL_DASH = [(497, 552, 13, 8, -30), (471, 570, 12, 8, -40), (500, 606, 10, 7, -50), (452, 600, 11, 8, -55),
           (421, 658, 26, 12, 10), (462, 655, 12, 8, -60), (437, 700, 10, 8, -65), (404, 725, 12, 8, -70),
           (447, 742, 9, 7, -70), (425, 775, 10, 7, -72), (392, 790, 11, 8, -72), (414, 836, 10, 7, -75),
           (383, 842, 9, 8, -75), (434, 868, 8, 16, 10), (400, 905, 9, 18, 8), (420, 930, 8, 14, 8)]
# white glints on the dark face (x, y, rx, ry, rot)
DL_GLINT = [(552, 546, 6, 4, 0), (625, 575, 11, 5, 10), (535, 620, 5, 4, 0), (585, 625, 5, 4, 0),
            (600, 652, 5, 5, 0), (626, 641, 5, 4, 0), (530, 676, 7, 5, -20), (690, 626, 6, 4, 20),
            (620, 716, 6, 6, 0), (592, 722, 4, 4, 0), (735, 700, 5, 9, 0), (742, 748, 12, 8, 0),
            (588, 806, 17, 8, 18), (630, 790, 8, 5, 0), (624, 822, 6, 8, 0), (641, 842, 6, 5, 0),
            (736, 792, 5, 6, 0), (721, 862, 4, 5, 0), (592, 890, 9, 5, 0), (656, 846, 5, 4, 0), (736, 906, 4, 7, 0),
            (566, 700, 4, 3, 0), (668, 690, 4, 3, 0), (700, 760, 4, 4, 0), (548, 760, 5, 4, 0), (512, 790, 5, 6, 0),
            (662, 600, 5, 3, 15), (706, 660, 4, 4, 0), (610, 760, 4, 3, 0), (680, 820, 4, 4, 0), (560, 850, 5, 4, 0)]


def draw_dome_l(c):
    with layer(c, blur=3.2):
        fill(c, DL_OUT, "#d7d5e7")
        with clip(c, DL_OUT):
            for x, y, w, h, rot in DL_DASH:
                fill(c, ellipse(x, y, w * 0.6, h * 0.6, rot), "#4a4868", a=0.8)
            fill(c, DL_IN, "#000", shader=lin((0, 590), (0, 1050), ["#2f2e45", "#171632", "#2a2d52", "#272d55",
                                                                    "#505382"],
                                              [0, 0.3, 0.59, 0.8, 1]))          # the end tones hold outside
            tex_fill(c, DL_IN, noise(0.012, 0.02, 3, 41.0, gain=1.5), a=0.5, blend="soft")
            # white glow welling up from the lower left
            fill(c, ellipse(470, 950, 250, 250), "#000",
                 shader=rad((470, 950), 250, [col("#dedcf2", 0.97), col("#cfcee9", 0.8), col("#a8aad6", 0.0)],
                            [0, 0.5, 1]))
            fill(c, ellipse(650, 1080, 220, 150), "#a6a8d2", a=0.55, blur=40)
            r = rng_for("dl-streak")
            for i in range(26):
                x = 440 + r.rand() * 180
                y0 = 780 + r.rand() * 90
                taper(c, "%.0f,%.0f %.0f,%.0f" % (x, y0, x - 14 * r.rand(), y0 + 70 + 120 * r.rand()),
                      4 + 7 * r.rand(), "#e6e4f6", a=0.25 + 0.3 * r.rand(), w0=0.2, w1=0.6)
            taper(c, "482,790 470,850 456,905 446,962", 5, "#f2f0fc", a=0.9, w0=0.5, w1=0.3)
            taper(c, "752,650 770,700 779,760 780,822", 6, "#8c8ab4", a=0.75, w0=0.2, w1=0.3)
            taper(c, "640,548 690,578 730,622", 4, "#6c6a94", a=0.6, w0=0.2, w1=0.3)
    with layer(c, blur=1.8):
        with clip(c, DL_IN):
            for x, y, rx, ry, rot in DL_GLINT:
                fill(c, ellipse(x, y, rx, ry, rot), "#c9c8e2", a=0.85)
    fill(c, ellipse(372, 990, 60, 150), "#b6b8de", a=0.5, blur=30)      # the glow spills past the left edge


# ------------------------------------------------------------------------------------------------ right glass tower
DR_OUT = path("1474,1160! 1460,900 1453,760 1446,640 1440,520 1436,440 1446,380 1470,330 1500,300 1540,270 1590,250 "
              "1650,238 1720,235 1765,240 1802,255 1840,290 1870,340 1886,400 1896,470 1901,560 1906,700 1912,1160!")
DR_SEAMS = [("1585,256,7 1592,300,12 1602,345,9 1610,400,8 1622,442,7 1634,490,5 1642,532,3", "#e8e6f2", 0.95),
            ("1622,442,6 1638,446,7 1652,444,4", "#e8e6f2", 0.9),
            ("1680,268,5 1688,300,9 1694,340,8 1704,385,7 1718,428,5 1730,470,2", "#b9b6d0", 0.85),
            ("1700,250,3 1703,300,5 1712,380,4", "#8c8aa6", 0.6),
            ("1604,470,3 1612,520,5 1622,580,3", "#8c8aa6", 0.6),
            ("1545,330,4 1552,400,5 1560,470,3", "#7c7a98", 0.5),
            ("1742,300,3 1752,380,5 1764,470,3", "#6c6a8a", 0.5)]
DR_DABS = [(1503, 328, 6, 22, -8), (1522, 340, 6, 20, -6), (1538, 360, 7, 28, -8), (1557, 362, 6, 20, -5),
           (1574, 312, 7, 22, -6), (1569, 352, 5, 12, 0), (1596, 278, 8, 12, 10), (1612, 290, 6, 10, 30),
           (1688, 272, 6, 14, -8), (1671, 296, 12, 6, 10), (1746, 280, 5, 12, -10), (1726, 365, 7, 11, -15),
           (1582, 412, 7, 6, 0), (1536, 442, 5, 8, -20), (1472, 503, 5, 9, 0), (1461, 402, 4, 9, 0),
           (1455, 392, 3, 8, 10), (1560, 432, 4, 5, 0), (1652, 482, 6, 5, 0), (1656, 548, 5, 7, 0),
           (1641, 560, 4, 6, 0), (1708, 318, 4, 9, 0), (1782, 366, 8, 4, 10), (1734, 300, 4, 6, 0),
           (1500, 566, 3, 5, 0), (1690, 480, 4, 4, 0), (1668, 404, 4, 5, 0)]
DR_RIM = [("1516,288 1532,278 1546,272", 6), ("1600,246 1622,241 1642,238", 6), ("1700,233 1712,233 1722,236", 5),
          ("1756,237 1764,239 1772,243", 5)]


def draw_dome_r(c):
    with layer(c, blur=3.4):
        fill(c, DR_OUT, "#000", shader=lin((0, 330), (0, 1040), ["#191820", "#1d1d32", "#a9a8c8", "#d4d0e4",
                                                                 "#9da3cd"],
                                           [0, 0.27, 0.45, 0.69, 1]))
        with clip(c, DR_OUT):
            tex_fill(c, DR_OUT, noise(0.02, 0.006, 3, 43.0, gain=1.5), a=0.45, blend="soft")
            r = rng_for("dr-streak")
            # faint vertical streaks through the dark upper half
            for i in range(40):
                x = 1470 + r.rand() * 410
                y0 = 300 + r.rand() * 200
                taper(c, "%.0f,%.0f %.0f,%.0f" % (x, y0, x + 10 + 16 * r.rand(), y0 + 120 + 160 * r.rand()),
                      3 + 5 * r.rand(), "#8f8cab", a=0.12 + 0.2 * r.rand(), w0=0.2, w1=0.2)
            # the white mass rising from below: a curtain of streaks with a ragged top
            for i in range(70):
                x = 1556 + r.rand() * 340
                if 1716 < x < 1772:
                    top = 690 + r.rand() * 60
                elif x < 1716:
                    top = 628 + r.rand() * 70 + max(0.0, 1600 - x) * 0.5
                else:
                    top = 585 + r.rand() * 80
                taper(c, "%.0f,%.0f %.0f,%.0f %.0f,%.0f" % (x, top, x + 5, top + 90, x + 12, top + 260),
                      10 + 16 * r.rand(), "#e9e6f7", a=0.35 + 0.4 * r.rand(), w0=0.25, w1=0.8, peak=0.4)
            fill(c, poly("1556,760 1905,740 1912,1160 1474,1160 1500,900"), "#d9d5ee", a=0.75, blur=26)
            for i in range(34):
                x = 1570 + r.rand() * 320
                y0 = 640 + r.rand() * 260
                taper(c, "%.0f,%.0f %.0f,%.0f" % (x, y0, x + 6 + 10 * r.rand(), y0 + 60 + 150 * r.rand()),
                      3 + 4 * r.rand(), "#6a6890", a=0.25 + 0.3 * r.rand(), w0=0.2, w1=0.2)
            # shaded flanks
            fill(c, poly("1430,360 1500,330 1548,560 1566,760 1560,1160 1440,1160"), "#000",
                 shader=lin((1452, 0), (1572, 0), [col("#191b2d", 0.97), col("#1c1a31", 0.9), col("#2f2c4c", 0.0)],
                            [0, 0.45, 1]))
            fill(c, poly("1822,250 1920,250 1920,600 1840,620"), "#000",
                 shader=lin((1826, 0), (1900, 0), [col("#12101a", 0.0), col("#12101a", 0.92)]))
            fill(c, poly("1722,560 1770,555 1764,668 1730,672"), "#2f2c4c", a=0.8, blur=10)
            # window dashes in the lit lower right
            for x in (1798, 1814, 1830, 1862, 1876):
                y = 800 + (x % 7) * 3
                while y < 1010:
                    if rnd("dr-w", x, y) > 0.25:
                        fill(c, rect(x - 3, y, 6, 15, 2), "#57557c", a=0.7)
                    y += 23
            taper(c, "1878,430 1890,480 1897,530", 5, "#9c9ab8", a=0.7, w0=0.2, w1=0.2)
            taper(c, "1436,440 1444,385 1466,335", 5, "#8684a0", a=0.6, w0=0.2, w1=0.2)
    with layer(c, blur=1.9):
        with clip(c, DR_OUT):
            for sp, colr, a in DR_SEAMS:
                taper(c, sp, color=colr, a=a)
            for x, y, rx, ry, rot in DR_DABS:
                fill(c, ellipse(x, y, rx, ry, rot), "#eceaf6", a=0.92)
        for sp, w in DR_RIM:
            taper(c, sp, w, "#b9b7c9", a=0.8, w0=0.3, w1=0.3)


# ------------------------------------------------------------------------------------------------ foreground bits
BAR = poly("-60,392 0,440 60,500 140,610 230,760 332,922 348,1160 -60,1160")
CLOUD = path("1050,862 1096,846 1140,851 1163,882 1192,906 1230,900 1262,876 1300,861 1342,862 1382,871 1422,902 "
             "1470,962 1502,1012 1524,1160! 1170,1160! 1150,1050 1112,975 1078,915")
CLOUD_UP = path("1396,770 1420,752 1462,742! 1468,900 1484,980 1440,930 1410,880 1392,830")   # white notch by the tower
# dark diagonal beam on the right (mirror of the bar at the lower left); its upper end is lost in the dark mass
BAR_R = "1180,500,40 1270,640,46 1350,760,52 1420,860,54 1480,960,54 1530,1050,52 1580,1150,50"
# the pale-grey patch with a highlight streak between the olive tower and the blue slit, and the white patch that
# shows between the left wing's feathers just above the left glass tower (3205)
T_G = path("345,205 372,196 398,215 425,270 455,325 482,375 500,420 505,470 492,530 430,545 380,520 350,440 343,300")
T_X = path("528,372 556,385 584,430 620,484 664,528 668,566 540,566 524,470")


def draw_front(c):
    with layer(c, blur=2.5):
        fill(c, BAR, "#000", shader=lin((230, 560), (-20, 1000), ["#272749", "#1f1e38", "#12142a", "#0c0f1b"]))
        tex_fill(c, BAR, noise(0.01, 0.01, 2, 47.0, gain=1.3), a=0.4, blend="soft")
        taper(c, "104,588 160,662 230,764 300,866 329,908", 6, "#a2a2c8", a=0.85, w0=0.35, w1=0.9)
        fill(c, ellipse(326, 905, 6, 5), "#dcdcf0", a=0.9)
        fill(c, ellipse(190, 792, 7, 4, 30), "#b9b9d6", a=0.8)
    with layer(c, blur=5):
        fill(c, CLOUD_UP, "#cfcfe4")
        fill(c, CLOUD, "#000", shader=lin((0, 850), (0, 1100), ["#d3d3e7", "#c2c4dc", "#b5b7d0", "#8f93bb",
                                                                "#6f74a4"], [0, 0.25, 0.42, 0.75, 1]))
        with clip(c, CLOUD):
            fill(c, ellipse(1330, 1075, 190, 40), "#6a70a0", a=0.6, blur=22)
            fill(c, ellipse(1220, 960, 90, 34), "#e2e2f2", a=0.6, blur=18)
    taper(c, BAR_R, color="#0b0d10", blur=3)
    draw_dome_l(c)
    draw_dome_r(c)


def draw_bg_art(c):
    """the whole background in 3205 coordinates (canvas origin = 3205 screen origin)"""
    draw_far(c)
    draw_front(c)


def draw_bg(c, ctx, m):
    def fn(cv):
        cv.translate(-AX0, -AY0)
        draw_bg_art(cv)
    img, ppa = ctx.cache("s30c_bg", AW, AH, fn, res=1.0)
    with xf(c, m=m):
        draw_image(c, img, AX0, AY0, AW, AH)
