"""stair railing lower left, riveted iron bridge truss at the right. The lamp post (four corners), the truss chord (two curves through a few points, rivets generated at an even pitch) and the uprights (straight strips, two points per edge, the earlier lists of per-row extents are gone. See s34_misastreet.py."""
from dn import *
import numpy as np
import skia


def mist(c):
    c.drawPaint(paint("#33474f"))
    fill(c, rect(-50, -50, 400, 1200), shader=lin((0, 0), (0, 1080),
         ["#647c80", "#5e7884", "#3f5a5e", "#466570", "#47667d"], [0.06, 0.31, 0.57, 0.7, 0.86]), blur=30)
    fill(c, rect(110, 120, 200, 140), "#7397a2", a=0.55, blur=60)
    fill(c, rect(90, 700, 220, 300), "#4b6f7e", a=0.6, blur=50)
    fill(c, rect(-40, -50, 70, 1200), "#33444c", a=0.6, blur=20)
    fill(c, poly("380,-50 760,-50 800,300 780,700 760,1100 380,1100"), shader=lin((0, 0), (0, 1080),
         ["#a8c6cb", "#a5bfc5", "#7bacaf", "#5f7b81", "#3f5b6a"], [0.04, 0.17, 0.37, 0.59, 0.91]), blur=50)
    fill(c, poly("760,-50 1200,-50 1200,1100 760,1100"), shader=lin((760, 0), (1180, 0),
         ["#647f87", "#45595e", "#354248", "#282d37"], [0.1, 0.4, 0.71, 0.98]), blur=40)
    fill(c, poly("870,500 1110,500 1110,1100 870,1100"), shader=lin((0, 520), (0, 1080),
         ["#2d4049", "#2f4550", "#2d4e5e"], [0.07, 0.5, 0.93]), a=0.8, blur=50)
    fill(c, rect(1000, 560, 120, 520), "#2b404c", a=0.7, blur=30)
    fill(c, poly("640,150 760,150 790,500 780,900 650,900 620,500"), shader=lin((0, 150), (0, 900),
         ["#769a9b00", "#769a9b", "#81b2b9", "#6da0a9", "#6a9397"], [0, 0.04, 0.24, 0.41, 0.76]), a=0.5, blur=70)
    fill(c, ellipse(200, 300, 110, 170), "#6f8f97", a=0.5, blur=60)
    fill(c, ellipse(660, 80, 90, 110), "#7fa0a6", a=0.45, blur=50)
    fill(c, ellipse(990, 720, 90, 200), "#2f474e", a=0.45, blur=60)
    fill(c, ellipse(250, 930, 130, 110), "#48678a", a=0.3, blur=60)
    # faint building blocks in the fog left of her (soft darker patches)
    for (x, y, w, h, a) in [(430, 300, 90, 120, 0.18), (520, 330, 70, 200, 0.15), (440, 560, 160, 120, 0.2),
                            (400, 720, 220, 160, 0.25), (430, 880, 180, 200, 0.3)]:
        fill(c, rect(x, y, w, h), "#2f4a52", a=a, blur=18)
    fill(c, rect(580, 900, 120, 200), "#3d5d6c", a=0.5, blur=20)
    # a building in the fog between the lamp and the girl: faint rows of windows (3760: x 430..650, y 250..880)
    for i in range(26):
        y = 262 + i * 23.5
        a = 0.03 + 0.04 * rnd("s34row", i)
        for k in range(4):
            x0 = 436 + k * 52 + 10 * rnd("s34x", i, k)
            fill(c, rect(x0, y, 30 + 18 * rnd("s34w", i, k), 9), "#c4dfe2", a=a * (0.5 + rnd("s34a", i, k)), blur=6)
        fill(c, rect(436, y + 11, 200, 6), "#2c4850", a=a * 0.8, blur=6)
    fill(c, rect(640, 250, 14, 640), "#2c4850", a=0.08, blur=8)
    fill(c, poly("425,240 655,246 655,900 425,900"), "#35525a", a=0.10, blur=22)
    fill(c, rect(425, 236, 232, 10), "#2a444c", a=0.10, blur=10)
    full = rect(0, 0, 1920, 1080)
    tex_fill(c, full, noise(0.016, 0.0011, 3, seed=5, gain=1.5), a=0.17, blend="soft")
    tex_fill(c, full, noise(0.05, 0.0025, 2, seed=17, gain=1.3), a=0.07, blend="soft")
    for i in range(46):
        x = 40 + 1140 * rnd("s34st", i)
        y0 = -40 + 700 * rnd("s34sy", i)
        ln = 260 + 520 * rnd("s34sl", i)
        w = 6 + 26 * rnd("s34sw", i)
        light = rnd("s34sc", i) > 0.45
        fill(c, rect(x, y0, w, ln), "#cfe6ea" if light else "#22363d", a=0.025 + 0.04 * rnd("s34sa", i), blur=10 + w * 0.4)


POST_TL, POST_TR, POST_BR, POST_BL = (340, -10), (381, -10), (377, 870), (331, 870)
POST = poly("%d,%d %d,%d %d,%d %d,%d" % (POST_TL + POST_TR + POST_BR + POST_BL))
BASE =path("309,1090! 310,890 312,879 322,872 340,869 362,868 384,868 402,869 412,874 415,890 416,1090!")
POST_MARKS = ["348,488,0.5 350,494,3 349,500,0.5", "352,535,0.5 356,545,4 353,556,0.5", "347,600,0.5 352,606,3 350,614,0.5",
              "352,700,0.5 355,712,3 353,722,0.5", "344,750,0.5 350,762,4 347,775,0.5", "360,820,0.5 362,840,3 360,858,0.5"]


def lamp(c):
    # wide glow round the post (the brightest light of the frame)
    fill(c, rect(280, -40, 170, 700), "#bcd6da", a=0.25, blur=50)
    fill(c, rect(325, -40, 70, 600), "#d9e9ec", a=0.35, blur=14)
    fill(c, POST, shader=lin((0, 0), (0, 870), ["#eceef3", "#e3e9ee", "#d2e3e3", "#bcd6d4", "#9fc1c0"],
                             [0, 0.25, 0.55, 0.8, 1]), blur=1.5)
    # the right edge of the post is a little shaded (a strip 10 px in from the right edge)
    fill(c, poly("%d,%d %d,%d %d,%d %d,%d" % (POST_TR[0] - 10, POST_TR[1], *POST_TR, *POST_BR, POST_BR[0] - 9, POST_BR[1])),
         "#b9d0d2", a=0.35, blur=3)
    stroke(c, line(*POST_TL, *POST_BL), "#5d8286", 2.0, a=0.8)
    stroke(c, line(*POST_TR, *POST_BR), "#6b8f93", 1.6, a=0.6)
    for m in POST_MARKS:
        taper(c, m, color="#7c9aa0", a=0.7, blur=1.2)
    fill(c, BASE, shader=lin((0, 870), (0, 1080), ["#a9cbbf", "#93b8aa", "#86ad9f"]), blur=1.5)
    for (x, y, rx, ry, a) in [(330, 905, 12, 20, 0.35), (395, 900, 10, 16, 0.3), (333, 952, 10, 12, 0.45),
                              (380, 990, 12, 18, 0.3), (350, 1035, 14, 10, 0.3), (402, 1050, 8, 20, 0.3),
                              (320, 1000, 8, 30, 0.3)]:
        fill(c, ellipse(x, y, rx, ry), "#5f8a80", a=a, blur=4)
    fill(c, path("314,880 330,872 360,874 395,870 410,878 400,886 360,882 330,886"), "#c3dbd2", a=0.6, blur=2)
    stroke(c, BASE, "#4f7470", 2.0, a=0.8, closed=True)


RAIL = path("0,800! 14,800 30,806 44,820 58,838 70,850 120,888 180,924 240,960 300,1000 340,1030 380,1056 414,1082! "
            "372,1082! 340,1060 300,1032 240,992 180,952 120,916 70,882 50,866 32,852 14,846 0,846!")
RAIL_TOP = "4,806,2 30,812,5 50,830,6 72,856,6 120,893,6 180,929,6 240,965,6 300,1005,6 340,1035,5 380,1060,4 408,1080,2"
RAIL_END = path("0,836! 18,842 30,852 34,862 26,864 12,858 0,852!")
UNDER = path("0,850! 40,862 70,888 160,942 250,998 320,1044 372,1084! 0,1084!")
BALUSTERS = [path("48,852! 70,866! 71,1090! 50,1090!"), path("160,948! 178,958! 178,1090! 161,1090!"),
             path("250,1004! 263,1012! 263,1090! 251,1090!")]
LOW_RAIL = path("72,1010! 120,1028 165,1046 200,1062 240,1080! 228,1088! 160,1058 118,1040 72,1020!")


def railing(c):
    # the dark wall under the rail
    fill(c, UNDER, shader=lin((0, 860), (0, 1080), ["#34444e", "#2e3b44", "#2b3740"]), a=0.92, blur=5)
    fill(c, LOW_RAIL, "#6f8c8f", blur=1.2)
    for i, b in enumerate(BALUSTERS):
        x0 = (48, 160, 250)[i]
        fill(c, b, shader=lin((x0, 0), (x0 + 22, 0), ["#5c7a7d", "#86a3a5", "#6b888b"]), blur=1.2)
    fill(c, RAIL, shader=lin((0, 800), (420, 1080), ["#7f9d9f", "#789698", "#84a1a3", "#7c999c"]), blur=1.2)
    taper(c, RAIL_TOP, color="#a9c6c6", a=0.7, blur=1.6)                     # lit top face
    taper(c, "14,846,1 50,866,4 70,884,5 120,918,5 180,954,5 240,994,5 300,1034,5 340,1062,4 370,1082,1",
          color="#3d5756", a=0.85, blur=1.4)                                 # shaded under edge
    for sh in [RAIL, LOW_RAIL] + BALUSTERS:
        stroke(c, sh, "#3d5c5b", 1.6, a=0.7, closed=True)
    # worn paint: darker chips along the bar, bolts on the posts
    for i in range(16):
        t = rnd("s34chip", i)
        x = 30 + 360 * t
        y = 826 + (x - 44) * 0.66 + 10 * rnd("s34chipy", i)
        fill(c, ellipse(x, y, 3 + 5 * rnd("s34chipr", i), 2 + 2 * rnd("s34chiph", i), 33), "#4f6b6b", a=0.5, blur=1.4)
    for (x, y) in [(56, 975), (166, 1040), (254, 1050)]:
        fill(c, circle(x, y, 4), "#2f4443", a=0.8, blur=1.2)


CHORD_OUT = "1323,-10 1308,55 1277,135 1251,235 1231,330 1204,450 1180,560 1155,680 1136,780 1117,930 1100,1090"
# (the face is about 25 px wide down to the splice at y 131..137 and about 17 px below it: the two corner points)
CHORD_IN = ("1349,-10 1331,55 1306,131! 1293,137! 1269,235 1251,330 1222,430 1203,530 1186,630 1171,720 1160,800 "
            "1158,940 1158,1090")
CHORD_WEB = "1361,-10 1341,60 1315,135 1278,235 1259,330 1231,430 1208,530 1189,620"
RIVET_PITCH = 7.0          # along the chord: the two rows alternate, so each row has a rivet every 14 px
RIVET_END = 560            # below this height the mist hides them


def _band(a, b):
    """closed shape between two open curves typed top to bottom (sharp corners at the four ends)"""
    pa, pb = a.split(), b.split()[::-1]
    for p in (pa, pb):
        p[0] += "!"
        p[-1] += "!"
    return path(" ".join(pa + pb))


def _x_of(curve):
    """x of an open curve typed top to bottom, as a function of height"""
    xy = sample_spline(curve, False, 2.0)[0]
    return lambda y: float(np.interp(y, xy[:, 1], xy[:, 0]))


def _rivets():
    """two staggered rows of rivets on the chord face, at an even pitch along the chord"""
    xy = sample_spline(CHORD_OUT, False, 1.0)[0]
    d = np.concatenate([[0.0], np.cumsum(np.hypot(np.diff(xy[:, 0]), np.diff(xy[:, 1])))])
    xo, xi = _x_of(CHORD_OUT), _x_of(CHORD_IN)
    out = []
    for k, s in enumerate(np.arange(RIVET_PITCH, d[-1], RIVET_PITCH)):
        y = float(np.interp(s, d, xy[:, 1]))
        if y > RIVET_END:
            break
        t = 0.70 if k % 2 else 0.28                      # which row: a fraction of the way across the face
        out.append((xo(y) + t * (xi(y) - xo(y)), y))
    return out


CHORD = _band(CHORD_OUT, CHORD_IN)
CHORD_SHADE = _band(" ".join(CHORD_IN.split()[:9]), CHORD_WEB)          # down to the point at y 630
TRUSS = _band(CHORD_OUT, "1930,-10 1930,1090")           # everything right of the chord's outer edge
RIVETS = _rivets()

U1_L, U1_R = ((1204, 580), (1200, 1040)), ((1224, 580), (1220, 1040))      # first lit upright (rises to the chord)
U2_L, U2_R = ((1258, 580), (1255, 1040)), ((1282, 580), (1278, 1040))      # second lit upright
U3_L, U3_R = ((1340, 100), (1330, 1040)), ((1385, 100), (1378, 1040))      # third, the widest of the near ones
U4_L, U4_R = ((1469, 100), (1465, 1040)), ((1546, 100), (1543, 1040))      # fourth, greyer
WALL_L = ((1715, 245), (1700, 1030))                                       # far wall, out of focus: soft left edge
FRAME_R = ((1930, 0), (1930, 1080))
LIT = [(U1_L, U1_R), (U2_L, U2_R), (U3_L, U3_R), (U4_L, U4_R)]
T_SHADE = "#2b4240"        # shaded steel: the recesses and side faces between the lit uprights
T_SHADE_TOP = "#222c2c"    # ... the same, darker and greyer high up
T_LIT = "#465e5d"          # lit face of an upright near its edges
T_LITHI = "#5f7774"        # ... and along its middle
T_DARK = "#182425"         # the dark column with the tall openings
T_BLACK = "#0c1113"        # the near-black frame round the big windows
T_STREAK = "#a8bcb8"       # pale brushed streaks
BRIGHT = [(0, 0.0, 0.25, 0.22), (0, 0.42, 0.8, 0.16), (1, 0.13, 0.58, 0.24), (1, 0.68, 1.0, 0.12),
          (2, 0.0, 0.16, 0.30), (2, 0.34, 0.5, 0.16), (2, 0.56, 0.98, 0.20), (3, 0.0, 0.09, 0.22), (3, 0.3, 0.42, 0.10)]


def _x_at(edge, y):
    """x of the straight line through an edge's two points, at height y"""
    (x0, y0), (x1, y1) = edge
    return x0 + (x1 - x0) * (y - y0) / (y1 - y0)


def _between(left, right, t):
    """the straight line a fraction t of the way from one edge to another"""
    return tuple((lerp(_x_at(left, y), _x_at(right, y), t), y) for y in (0, 1080))


def _strip(left, right, y0=-10, y1=1090):
    """a straight strip between two edges"""
    return poly("%.1f,%d %.1f,%d %.1f,%d %.1f,%d" % (_x_at(left, y0), y0, _x_at(right, y0), y0,
                                                     _x_at(right, y1), y1, _x_at(left, y1), y1))


def bridge(c):
    with clip(c, TRUSS):
        _uprights(c)
    _chord(c)
    with clip(c, TRUSS):
        tex_fill(c, rect(1090, -10, 460, 1100), noise(0.09, 0.004, 3, seed=31, gain=1.6), a=0.42, blend="soft")
        tex_fill(c, rect(1090, -10, 460, 1100), noise(0.02, 0.02, 3, seed=41, gain=1.4), a=0.20, blend="soft")


def _chord(c):
    # the riveted top chord: lit face (brightest a quarter of the way down, sinking into the mist at its foot),
    # the shaded web beside it, the rivets
    fill(c, CHORD_SHADE, "#3a4d4c", a=0.8, blur=1.2)
    fill(c, CHORD, shader=lin((0, 0), (0, 1080), ["#56696c", "#73878a", "#4f6c6d", "#3a514f"], [0, 0.27, 0.6, 1]),
         blur=1.2)
    for (x, y) in RIVETS:
        fill(c, circle(x, y, 2.0), "#26363a", a=0.85 - 0.4 * y / RIVET_END, blur=0.8)
    # a little mist over the foot
    fill(c, poly("1080,700 1240,700 1280,1090 1080,1090"), "#56736f", a=0.12, blur=60)


def _uprights(c):
    # shaded steel behind everything, then the dark column, the black frame and the far wall, then the lit uprights
    fill(c, rect(1090, -10, 840, 1100), shader=lin((0, 150), (0, 620), [T_SHADE_TOP, T_SHADE]))
    fill(c, _strip(U3_R, U4_L), shader=lin((1385, 0), (1469, 0), [T_DARK, "#131d1e"]), blur=1.2)
    fill(c, _strip(U4_R, FRAME_R), T_BLACK, blur=1.2)
    fill(c, _strip(WALL_L, FRAME_R), shader=lin((1700, 0), (1920, 0),
         ["#11181a", "#222b2c", "#293839", "#202b2c", "#070a0a"], [0, 0.18, 0.41, 0.66, 0.84]), blur=10)
    for (left, right) in LIT:
        fill(c, _strip(left, right), shader=lin((_x_at(left, 540), 0), (_x_at(right, 540), 0),
                                                 [T_LIT, T_LITHI, T_LIT]), blur=1.2)
    for (i, t0, t1, a) in BRIGHT:
        fill(c, _strip(_between(*LIT[i], t0), _between(*LIT[i], t1)), T_STREAK, a=a, blur=2)
    # openings in the dark columns (sky seen through)
    wins = [
        (1420, 150, 46, 131, "#141c27", "#1a2430"), (1420, 394, 46, 125, "#151d2a", "#1b2533"),
        (1419, 625, 47, 140, "#2b4762", "#33536f"), (1418, 850, 45, 150, "#2c4a66", "#35567a"),
        (1304, 560, 32, 130, "#273f55", "#2f4b63"), (1305, 765, 31, 130, "#2a455d", "#31506b"),
        (1305, 985, 31, 110, "#2b475f", "#32516b"), (1302, 370, 36, 115, "#141c20", "#182226"),
        (1236, 575, 20, 75, "#1d2a30", "#223038"), (1236, 740, 20, 80, "#1d2a30", "#223038"),
        (1236, 890, 20, 90, "#1d2a30", "#223038"),
        (1592, 30, 140, 170, "#0b0a14", "#0e0d1a"), (1592, 260, 140, 160, "#0b0b14", "#0e0f1a"),
        (1592, 525, 140, 170, "#1b2840", "#22344c"), (1592, 800, 140, 160, "#203852", "#284460"),
    ]
    for (x, y, w, h, c0, c1) in wins:
        fill(c, rect(x, y, w, h), shader=lin((x, y), (x + w, y + h), [c0, c1]), blur=1.2)
        # thin lit lip at the top and the right side
        fill(c, rect(x - 2, y - 3, w + 4, 3), "#8aa09c", a=0.5, blur=1)
        fill(c, rect(x + w - 2, y, 3, h), "#7a908c", a=0.35, blur=1)
    # brush texture: irregular vertical streaks on the lit uprights (procedural, seeded)
    for u, (left, right) in enumerate(LIT):
        x0, x1 = _x_at(left, 540), _x_at(right, 540)
        for i in range(int((x1 - x0) / 5)):
            x = x0 + 2 + (x1 - x0 - 4) * rnd("s34tx", u, i)
            ya = 1080 * rnd("s34ty", u, i)
            ln = 120 + 420 * rnd("s34tl", u, i)
            light = rnd("s34tc", u, i) > 0.5
            fill(c, rect(x, ya, 1.5 + 2.0 * rnd("s34tw", u, i), ln), "#b4c8c4" if light else "#22302f",
                 a=0.10 + 0.14 * rnd("s34ta", u, i), blur=1.6)
    # bolts 4 px inside both edges of the second, third and fourth lit uprights, one every 64 px
    for (left, right) in LIT[1:]:
        for k in range(17):
            y = 30 + k * 64
            for x in (_x_at(left, y) + 4, _x_at(right, y) - 4):
                fill(c, circle(x, y, 2.4), "#263433", a=0.6, blur=0.8)
    # rust / chipped paint marks on the two widest uprights
    for i in range(14):
        left, right = LIT[2] if i % 2 else LIT[3]
        y = 40 + 1000 * rnd("s34ry", i)
        x = lerp(_x_at(left, y) + 5, _x_at(right, y) - 5, rnd("s34rx", i))
        fill(c, ellipse(x, y, 2 + 3 * rnd("s34rr", i), 4 + 9 * rnd("s34rh", i)), "#1e2a2a", a=0.45, blur=1.5)


def draw_bg(c):
    mist(c)
    lamp(c)
    railing(c)
    bridge(c)
