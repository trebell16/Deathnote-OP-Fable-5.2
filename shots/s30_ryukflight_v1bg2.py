"""(3158..3160) and what stands behind and under the figure through 3162..3193. S30_BG2=0 switches back to the old city (s30_ryukflight_a.draw_sky_a's blocks, s30_ryukflight_v1.draw_bg_towers). WHY. moves (3159 / 3160) ... with one lit face that passes behind the arm, lit floor bands and a dark roof. OPENING, typed on 3158 (the only sharp frame): lit block A x 30..212, y 600..738 with five dark floor lines; lit block B x 0..150, y 760..1040 with a column of dark window marks; the dark tower C: front x 215..385 and side 385..445 from y 598 down, rows of pale window dots 24 px apart; low pale blocks D 448..520 / E 610..650 from y ~880; white ground haze under y 1040. The group stands 178 px lower and 85 px further left on 3159 and 195 / 95 on 3160, soft on both (tower C's top: y 598 -> 776 -> 793), with a pale haze low in the middle (500..800 x 880..1060). The sky of 3158 is still darker (500,600: #26266b against #3b3d82 on 3160). VIEW 1: tower T1 (typed on 3190: apex 590,675, lit strip 548..600 wide at the top leaning right, dark face to 832..884) passes right to left. The lit face's x extent read per frame off a strip of the lower half (zoom 1235..1300 below y 880; 3165 a white piece 1126..1142; 3168 1430..1500; 3170 1510..1550 with a soft pale building 1230..1480 left of it; 3173 1290..1480 (wide, sharp); 3175 1143..1238; 3178 ~990..1110; 3180 870..985; 3183 730..880; 3185 690..830; 3188 560..700; 3190 548..690; 3193 480..600. typed tower on these (its width scale and the width of its dark face follow the same readings); the values on which tower is which there is my reading, not a certainty. Lit floor bands low in the window from 3176 (3180: slope 0.28, 3190: 0.5, 3193: 0.7) and a dark roof under them from 3183. THE ENTRY (3149..3157): the same towers stand higher and rise into place (lit block's top y ~390 on 3155 and ~110 px further right, 550 on 3156, 588 on 3157, 603 on 3158); s30_ryukflight_ka.draw_entry draws them (towers_entry) over its dark veil instead of its one pale block. Sky inside the window is deeper than the old sky gave: 3180 #343789 at 1350,720, #312f75 at 1400,900."""
import math
import os

from dn import *
import numpy as np
import skia

ON = os.environ.get("S30_BG2", "1") != "0"

# ================================================================================================ the opening
SKY_VEIL = Track([(3156, 0.0), (3157, 0.2), (3158, 0.55), (3159, 0.3), (3160, 0.18), (3161, 0.0)])
SKY_GLOW = Track([(3160, 0.0), (3161, 0.5), (3162, 1.0)])
A_ALPHA = Track([(3158, 1.0), (3159, 0.95), (3162, 0.8)])
# towers' offset from their 3158 places (x, y) and softness (px)
A_POS = Track([(3149, (110.0, -213.0)), (3155, (110.0, -213.0)), (3156, (25.0, -53.0)), (3157, (0.0, -15.0)),
               (3158, (0.0, 0.0)), (3159, (-85.0, 178.0)), (3160, (-95.0, 195.0)),
               (3161, (-120.0, 440.0)), (3162, (-140.0, 600.0))])
A_BLUR = Track([(3155, 6.0), (3157, 4.0), (3158, 2.2), (3159, 10.0), (3160, 11.0), (3162, 14.0)])
A_HAZE = Track([(3157, 0.0), (3158, 0.4), (3159, 0.8), (3160, 1.0), (3162, 1.0)])

W1_A = Track([(3158, 1.0), (3159, 0.0)])
TW2 = Track([(3157, (1578.0, 760.0)), (3158, (1575.0, 775.0)), (3159, (1562.0, 862.0)), (3160, (1558.0, 878.0)),
             (3161, (1552.0, 1010.0)), (3162, (1548.0, 1110.0))])
TW2_P = poly("0,0 20,26 30,60 30,460 -30,460 -30,60 -20,26")
A_LIT1 = poly("24,606 212,600 212,738 24,746")
A_LIT2 = poly("-20,762 150,758 152,1040 -20,1044")
A_C_FRONT = poly("215,598 385,598 385,1120 215,1120")
A_C_SIDE = poly("385,598 445,648 445,1120 385,1120")
A_C_LEFT = poly("150,742 215,716 215,1120 150,1120")
A_D = poly("448,897 520,892 522,1120 448,1120")
A_MID = poly("520,906 610,900 610,1120 520,1120")
A_E = poly("610,872 652,868 654,1120 610,1120")
A_F = poly("654,905 720,900 722,1120 654,1120")
A_FOAM = path("330,1120 352,1052 392,1040 430,1050 470,1036 520,1046 566,1034 610,1044 652,1030 700,1046 "
              "742,1040 770,1120")
A_C_COLS = (238, 266, 296, 338, 362)             # window-dot columns on the front of C (x), 24 px rows from y 622


def sky_a(c, f):
    """the opening's sky (the gradient and moon glow of s30_ryukflight_a.draw_sky_a, without its city)"""
    fill(c, rect(-60, -60, 2040, 1200), "#000",
         shader=lin((0, 290), (0, 960), ["#6b7597", "#4f5588", "#3b3e80", "#1b1856"], [0, 0.28, 0.49, 1.0]))
    fill(c, rect(-60, -60, 2040, 1200), "#000",
         shader=rad((0, 0), 760, [col("#c6d0b6", 0.95), col("#a6b3ae", 0.7), col("#8a93a8", 0.0)], [0, 0.32, 1]))
    g = float(SKY_GLOW(f))
    if g > 0.01:                                 # the glow at the upper left grows into the next framing's
        fill(c, rect(-60, -60, 2040, 1200), "#000",
             shader=rad((0, 0), 330, [col("#e4eacc", 0.6 * g), col("#e4eacc", 0.0)]))
    fill(c, rect(-60, -60, 2040, 1200), "#000",
         shader=lin((500, 0), (1500, 0), [col("#1c2050", 0.0), col("#1c2050", 0.5)]))
    v = float(SKY_VEIL(f))
    if v > 0.01:                                 # 3158: the dark of the entry has not lifted yet
        fill(c, rect(-60, -60, 2040, 1200), "#000",
             shader=lin((0, 250), (0, 600), [col("#100c58", 0.4 * v), col("#100c58", v)]))


def _towers_a(c):
    # lit block A: white-lavender face with dark floor lines, fading into the haze at the left
    fill(c, A_LIT1, "#000", shader=lin((20, 0), (215, 0), ["#6d71b4", "#8e91d2", "#8386c8"]))
    for i in range(6):
        y = 621 + 21.5 * i
        stroke(c, line(40, y + 2, 212, y), "#42458a", 5.5, a=0.8, cap="butt")
    stroke(c, line(212, 600, 212, 738), "#b9bbee", 3, cap="butt")
    # lit block B with its column of dark window marks
    fill(c, A_LIT2, "#000", shader=lin((0, 760), (0, 1040), ["#9da2d6", "#adb2e2", "#c6cbf2"]))
    for i in range(11):
        y = 790 + 23 * i
        fill(c, rect(92, y, 44, 7), "#5b5f9e", a=0.9)
        fill(c, rect(40, y + 3, 30, 5), "#8e92c8", a=0.6)
    # the dark tower C: left side, front, right side, pale window dots
    fill(c, A_C_LEFT, "#0d0e1e")
    fill(c, A_C_FRONT, "#130f1c")
    fill(c, A_C_SIDE, "#17192f")
    taper(c, "60,722,6 180,746,10 300,778,5", color="#15142c")           # the ledge between A and B
    for j in range(20):
        y = 622 + 24 * j
        for k, x in enumerate(A_C_COLS):
            a = (0.8, 0.35, 0.7, 0.9, 0.4)[k] * (0.6 + 0.4 * rnd("s30bg2-c", j, k))
            fill(c, rect(x, y, 12, 6, 2), "#7b80b6", a=0.85 * a)
        fill(c, rect(398, y + 22, 8, 5, 2), "#6d72a8", a=0.45)
        fill(c, rect(422, y + 40, 8, 5, 2), "#6d72a8", a=0.35)
    # low blocks at the right and the white ground haze
    fill(c, A_D, "#000", shader=lin((0, 895), (0, 1060), ["#3f4379", "#565b95"]))
    fill(c, A_MID, "#14153a")
    fill(c, A_E, "#000", shader=lin((0, 870), (0, 1060), ["#5a66aa", "#4b5798"]))
    fill(c, A_F, "#181a44")
    fill(c, A_FOAM, "#aab2de", a=0.9, blur=10)


def towers_entry(c, f, a=0.85):
    """the same towers during the entry (3149..3157), drawn by s30_ryukflight_ka.draw_entry over its dark veil in
    place of its one pale block: the lit block's top read at y ~390 on 3155 (110 px further right), 550 on 3156,
    588 on 3157, 603 on 3158"""
    dx, dy = [float(v) for v in A_POS(f)]
    b = float(A_BLUR(f))
    with layer(c, a=a, blur=b, bounds=(-60, 300 + dy, 900 + dx, 1140)):
        with xf(c, dx, dy):
            _towers_a(c)


def draw_bg_a(c, f, ctx):
    """sky + towers of the opening framing (3158..3162); before 3158 only the sky (towers: towers_entry)"""
    sky_a(c, f)
    if f < 3157.5:
        return
    dx, dy = [float(v) for v in A_POS(f)]
    b = float(A_BLUR(f))
    hz = float(A_HAZE(f))
    img, _ = ctx.cache("s30bg2_towers_a", 900, 1180, _towers_a)
    with layer(c, a=float(A_ALPHA(f)), blur=b, bounds=(-60, 520 + dy - 3 * b, 900 + dx, 1140)):
        draw_image(c, img, dx, dy, 900, 1180)
    if hz > 0.01:                                # the pale haze that fills the lower middle once the towers sink
        fill(c, ellipse(690, 1000, 200, 90), "#7f88cc", a=0.6 * hz, blur=44)
        fill(c, ellipse(740, 1020, 110, 46), "#b9c0ea", a=0.5 * hz, blur=28)
    # through the window between arm and leg: on 3158 a dark tower with a lit edge and haze under it, then sky
    w1 = float(W1_A(f))
    if w1 > 0.01:
        with layer(c, a=w1, blur=3, bounds=(1040, 700, 1300, 1140)):
            fill(c, poly("1096,762 1250,756 1250,1130 1096,1130"), "#171821")
            fill(c, poly("1084,760 1100,758 1100,892 1086,896"), "#6f6f98", blur=1.5)
            fill(c, ellipse(1170, 1080, 120, 60), "#7e80aa", blur=18)
    fill(c, rect(1060, 1010, 220, 120), "#3a3d74", a=0.7 * hz, blur=14)
    # through the slit further right: a lit tower with a pointed top (apex position per frame)
    tx, ty = [float(v) for v in TW2(f)]
    with layer(c, blur=2.6, bounds=(tx - 70, ty - 20, tx + 70, 1140)):
        with xf(c, tx, ty):
            fill(c, TW2_P, "#5a639e")
            for i in range(26):
                stroke(c, line(-24, 46 + 15 * i, 24, 46 + 15 * i), "#aeb4ea", 5, a=0.75, cap="butt")
            for x in (-10, 8):
                stroke(c, line(x, 40, x, 440), "#454c86", 3, a=0.7, cap="butt")


# ================================================================================================ view 1
# tower T1 in the screen coordinates of 3190
T1_LIT = poly("548,700 590,675 600,690 625,800 650,900 670,1000 694,1130 618,1130 598,1000 578,900 558,800")
T1_DARK = poly("590,675 700,690 800,720 832,760 842,800 856,900 870,1000 888,1130 694,1130 670,1000 650,900 "
               "625,800 600,690")
T1_LOW = poly("430,992 640,985 660,1130 430,1130")            # a lower block in front of it
T1_LOWLIT = poly("330,1006 430,996 430,1130 342,1130")
T1_X0 = 548.0
# offset (x, y), width scale about the lit strip's left edge, alpha, softness
T1 = Track([(3162, (720.0, 70.0, 1.0, 0.55, 6.0)), (3163, (700.0, 75.0, 1.0, 0.6, 4.0)),
            (3165, (482.0, 100.0, 1.0, 0.6, 7.0)), (3166, (440.0, 105.0, 1.0, 0.45, 9.0)),
            (3167, (882.0, 95.0, 1.3, 0.35, 9.0)), (3168, (882.0, 90.0, 1.3, 1.0, 5.0)),
            (3170, (947.0, 30.0, 1.0, 1.0, 8.0)), (3171, (880.0, 0.0, 1.5, 0.7, 8.0)),
            (3172, (760.0, -40.0, 2.0, 0.85, 6.0)), (3173, (742.0, -50.0, 2.0, 1.0, 1.6)),
            (3174, (690.0, -48.0, 1.5, 1.0, 2.6)), (3175, (595.0, -45.0, 1.0, 1.0, 3.0)),
            (3178, (430.0, -40.0, 1.0, 1.0, 2.2)), (3180, (338.0, -35.0, 1.0, 1.0, 2.6)),
            (3183, (215.0, -25.0, 1.0, 1.0, 1.6)), (3185, (170.0, -18.0, 1.0, 1.0, 1.6)),
            (3188, (40.0, -5.0, 1.0, 1.0, 1.6)), (3190, (0.0, 0.0, 1.0, 1.0, 1.6)),
            (3193, (-50.0, 25.0, 1.0, 1.0, 2.2))])
# width of the dark face against the 3190 drawing (the tower turns as it passes: 3163 ~125 px wide at mid height,
# 3175 ~190, 3190 ~240)
T1_DARK_W = Track([(3162, 0.5), (3166, 0.5), (3175, 0.8), (3180, 0.7), (3188, 1.0)])
# the soft pale mass left of the lit face on 3168..3172
MASS = Track([(3166, 0.0), (3168, 0.7), (3170, 1.0), (3172, 0.5), (3173, 0.0)])
# pale ground haze low at the left right after the change of framing, and the small dark block in the corner
HAZE_L = Track([(3162, 1.0), (3164, 0.9), (3166, 0.4), (3168, 0.0)])
# the lower sky is still as dark as the opening's right after the change of framing (3163: #302f6f at 100,900 and
# #222267 at 400,980 against #3b3d8f / #383990 on 3180)
LOWDARK = Track([(3162, 1.0), (3164, 1.0), (3167, 0.6), (3170, 0.2), (3174, 0.0)])
# ... and the pale green glow at the upper left is wider than s30_ryukflight_v1.draw_sky's (3163: #bec9bb at
# 100,150, #8697a8 at 250,300)
GLOW2 = Track([(3162, 1.0), (3165, 1.0), (3170, 0.5), (3176, 0.0)])

# lit floor bands low in the window: four bands (left end, right end, thickness) per key
FLOOR_KEYS = {
    3178: ((1520, 968, 1600, 960, 11), (1530, 992, 1596, 984, 11), (1300, 1040, 1560, 985, 15),
           (1380, 1066, 1575, 1012, 20)),
    3180: ((1500, 962, 1582, 950, 12), (1515, 990, 1575, 972, 12), (1290, 1062, 1505, 1000, 16),
           (1375, 1062, 1552, 1016, 22)),
    3190: ((1300, 928, 1470, 845, 13), (1250, 980, 1470, 870, 13), (1080, 1090, 1470, 895, 14),
           (1100, 1105, 1470, 920, 14)),
    3193: ((1150, 905, 1300, 800, 13), (1100, 980, 1300, 832, 13), (1030, 1070, 1300, 865, 14),
           (1010, 1130, 1300, 900, 14)),
}
FLOOR = Track([(k, np.array(v, float)) for k, v in sorted(FLOOR_KEYS.items())])
FLOOR_A = Track([(3175, 0.0), (3177, 0.7), (3178, 1.0)])
# the dark roof under the bands (four corners) and its alpha
ROOF = Track([(3183, np.array((1262, 1030, 1500, 1016, 1500, 1130, 1262, 1130), float)),
              (3190, np.array((1245, 975, 1470, 958, 1470, 1130, 1245, 1130), float)),
              (3193, np.array((1150, 1000, 1310, 985, 1310, 1130, 1150, 1130), float))])
ROOF_A = Track([(3181, 0.0), (3184, 0.7), (3188, 1.0)])


def _t1(c, kd=1.0):
    # the dark face, narrowed toward the lit strip's slanted edge (x = 600 + 0.2136 (y - 690)) by kd
    md = skia.Matrix.MakeAll(kd, (1.0 - kd) * 0.2136, (1.0 - kd) * (600.0 - 690.0 * 0.2136), 0.0, 1.0, 0.0, 0.0, 0.0,
                             1.0)
    with xf(c, m=md):
        fill(c, T1_DARK, "#000", shader=lin((600, 700), (880, 1000), ["#141430", "#0d0d1c"]))
    fill(c, T1_LIT, "#000", shader=lin((548, 0), (700, 0), ["#e9e8ff", "#b9b6f2", "#9693d8"]))
    # two columns of dark window marks down the lit strip, and the pale division between its two bands
    for k in range(18):
        t = k / 17.0
        y = 716 + 23.0 * k
        x = 574 + (654 - 574) * t
        fill(c, rect(x, y, 9, 11, 2), "#4a4a90", a=0.85)
        fill(c, rect(x + 26 + 10 * t, y + 6, 7, 9, 2), "#5c5ca6", a=0.6)
    taper(c, "566,716,3 600,860,5 632,1000,5 656,1120,4", color="#f4f3ff", a=0.9)
    fill(c, T1_LOW, "#16173a")
    fill(c, T1_LOWLIT, "#6a6db5")


def _floors(c, f):
    a = float(FLOOR_A(f))
    if a <= 0.01:
        return
    B = FLOOR(min(max(f, 3178), 3193))
    with layer(c, a=0.85 * a, blur=2.8, bounds=(940, 760, 1660, 1140)):
        for x0, y0, x1, y1, w in B:
            stroke(c, line(x0, y0, x1, y1), "#dcdcfb", float(w), cap="butt")
            stroke(c, line(x0, y0 + w * 0.9, x1, y1 + w * 0.9), "#5d5fa4", float(w) * 0.5, a=0.7, cap="butt")
    ar = float(ROOF_A(f))
    if ar > 0.01:
        q = ROOF(min(max(f, 3183), 3193))
        P = [(q[0], q[1]), (q[2], q[3]), (q[4], q[5]), (q[6], q[7])]
        with layer(c, a=ar, blur=2.2, bounds=(1000, 900, 1560, 1140)):
            fill(c, poly(P), "#23232c")
            for i in range(5):                   # pale marks along the roof's rail
                u = (i + 0.5) / 5.0
                x = q[0] + (q[2] - q[0]) * u
                y = q[1] + (q[3] - q[1]) * u + 26 + 9 * (i % 2)
                fill(c, rect(x - 10, y, 22, 7, 3), "#6d6f86", a=0.7)


def draw_bg_v1(c, f):
    """what stands under and behind the figure on 3162..3193 (the sky itself is s30_ryukflight_v1.draw_sky)"""
    # the sky low at the right is deeper than the general gradient
    fill(c, rect(-50, 300, 2020, 900), "#000",
         shader=rad((1400, 880), 700, [col("#1a1a5e", 0.44), col("#1a1b66", 0.3), col("#1a1b66", 0.0)], [0, 0.5, 1]))
    g2 = float(GLOW2(f))
    if g2 > 0.01:
        fill(c, rect(-50, -50, 1100, 900), "#000",
             shader=rad((-40, -40), 900, [col("#d6e2c6", 0.6 * g2), col("#a9bcb4", 0.36 * g2), col("#8fa0ac", 0.0)],
                        [0.0, 0.4, 1.0]))
    ld = float(LOWDARK(f))
    if ld > 0.01:
        fill(c, rect(-50, 100, 1500, 1100), "#000",
             shader=rad((300, 1100), 1000, [col("#0c0a40", 0.5 * ld), col("#0c0a40", 0.24 * ld), col("#0c0a40", 0.0)],
                        [0.0, 0.5, 1.0]))
    hz = float(HAZE_L(f))
    if hz > 0.01:
        d = (f - 3163.0) * 18.0
        fill(c, path("300,1130 420,1062 560,1024 700,1002 790,1004 830,1130"), "#c3c6ee", a=0.75 * hz, blur=12)
        with layer(c, a=hz, blur=4, bounds=(-40, 880, 160, 1140)):
            fill(c, rect(-20, 930 + d, 128, 220), "#17183a")
            for i in range(4):
                stroke(c, line(4, 958 + d + 30 * i, 100, 962 + d + 30 * i), "#575b94", 6, a=0.7, cap="butt")
    dx, dy, ws, a, b = [float(v) for v in T1(f)]
    ms = float(MASS(f))
    if ms > 0.01:                                # a soft building: lit top band, dark roof, lit blocks under it
        with layer(c, a=0.8 * ms, blur=18, bounds=(1150, 780, 1580, 1140)):
            fill(c, poly("1225,872 1300,862 1470,858 1480,900 1380,892 1300,930 1232,936"), "#b4b6ee", a=0.85)
            fill(c, poly("1350,890 1486,896 1490,1010 1352,1012"), "#20214e", a=0.95)
            fill(c, poly("1250,944 1330,940 1338,1062 1255,1068"), "#c9caf6", a=0.85)
            fill(c, poly("1340,1012 1470,1008 1474,1100 1344,1100"), "#8f92d6", a=0.8)
    m = skia.Matrix.Translate(dx + T1_X0, dy)
    m.preScale(ws, 1.0)
    m.preTranslate(-T1_X0, 0.0)
    with layer(c, a=a, blur=b, bounds=(dx + 250, 560 + dy, dx + T1_X0 + 400 * ws, 1140)):
        with xf(c, m=m):
            _t1(c, float(T1_DARK_W(f)))
    _floors(c, f)
