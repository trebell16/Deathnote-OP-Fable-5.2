"""s30, the lift-off and the tilt up to the moon (3221..3269). One tall background (towers seen from below, (wings level, clawed arms, feather kilt, legs) and E = 3227 (legs and hands hanging from the top of the frame, Tower art is typed in the screen coordinates of 3227, the moon in those of 3266 (S27 / S66 below). The figure wears the soft layered look of the view-2 keys (_paint_soft, palette and blurs from s30_ryukflight_rc), is cached as an image per drawing and softness, and blurs away as he leaves (FIG_SOFT)."""
import math

from dn import *
import numpy as np
import skia

from .s30_ryukflight_bgc import facade, red_light
from .s30_ryukflight_rc import (fringe, ruff_spikes, C_BODY, C_ROOT, C_TIP, C_HALO, B_HALO, B_TIP, B_BODY,
                                B_SPIKE)

_T = {3221: (1.0067, -125.0, -632.0), 3222: (1.0067, -125.0, -600.0), 3223: (1.0067, -125.0, -578.0),
      3224: (1.0067, -125.0, -508.0), 3225: (1.0067, -125.0, -490.0),
      3226: (1.0067, -125.0, -483.0), 3227: (1.0067, -125.2, -483.1), 3228: (1.0081, -128.0, -484.0),
      3229: (1.0094, -110.9, -392.7), 3230: (1.0132, -106.6, -337.9),
      3231: (1.0051, -83.5, -314.0), 3232: (1.0035, -78.7, -293.2), 3233: (1.0037, -72.6, -262.6),
      3234: (1.0042, -63.1, -234.2), 3235: (1.0036, -57.2, -217.8), 3236: (1.0035, -48.2, -193.0),
      3237: (1.0037, -44.4, -180.7), 3238: (1.0034, -35.9, -155.8), 3239: (1.0033, -30.5, -128.4),
      3240: (1.0028, -27.1, -113.7), 3241: (1.0023, -21.4, -89.6), 3242: (1.0009, -17.8, -77.9),
      3243: (1.0012, -11.6, -55.0), 3244: (0.9999, -3.8, -31.9), 3245: (1.0003, -0.5, -20.6),
      3246: (1.0, 0.0, 0.0), 3247: (1.0001, -2.9, 7.4), 3248: (0.9999, -8.1, 28.8), 3249: (0.9990, -10.2, 47.7),
      3250: (0.9989, -11.9, 56.6), 3251: (0.9984, -12.7, 73.4), 3252: (0.9984, -12.7, 80.7),
      3253: (0.9982, -12.3, 95.8), 3254: (0.9976, -13.3, 111.9), 3255: (0.9976, -14.1, 119.5),
      3256: (0.9973, -16.4, 133.0), 3257: (0.9970, -17.3, 138.3), 3258: (0.9964, -19.8, 150.6),
      3259: (0.9963, -19.6, 153.9), 3260: (0.9961, -19.8, 162.1), 3261: (0.9959, -20.5, 170.7),
      3262: (0.9964, -22.0, 174.7), 3263: (0.9956, -22.7, 185.2), 3264: (0.9960, -24.4, 189.6),
      3265: (0.9955, -26.4, 201.4), 3266: (0.9954, -27.5, 206.6)}
CAM_T = Cam([(f, s, 0.0, tx, ty) for f, (s, tx, ty) in sorted(_T.items())], smooth=False)

# key-coordinate art rectangle of the cached background
KX0, KY0, KW, KH = -20.0, -250.0, 2110.0, 1990.0
# transforms that carry art typed on a frame's screen into key coordinates: p_key = (p - t) / s
S27 = (125.2 / 1.0067, 483.1 / 1.0067, 1.0 / 1.0067)
S66 = (27.5 / 0.9954, -206.6 / 0.9954, 1.0 / 0.9954)


# ---------------------------------------------------------------------------------------------- sky + moon
MOON_C = (1009.0, 359.0)          # 3266
MOON = ellipse(1009, 359, 245, 252)
MARIA = [
    ("990,172 1060,160 1082,210 1062,242 1010,242 986,206", 0.85, 9),
    ("960,286 1000,276 1011,311 986,331 960,316", 0.6, 8),
    ("880,331 930,330 941,360 900,376 870,361", 0.45, 10),
    ("800,281 836,286 831,311 800,311", 0.4, 8),
    ("820,351 846,360 841,400 815,396", 0.4, 8),
    ("1000,371 1060,361 1100,391 1091,441 1061,470 1081,500 1040,516 990,481 980,441 1010,411", 0.75, 11),
    ("1130,241 1180,250 1201,300 1181,331 1140,311 1121,271", 0.7, 10),
    ("1150,431 1200,441 1211,481 1170,500 1140,471", 0.65, 9),
    ("860,500 920,511 960,541 930,571 880,561 850,531", 0.75, 10),
    ("1060,300 1100,291 1111,331 1080,346", 0.4, 8),
    ("860,171 930,151 960,181 930,216 880,216", 0.6, 10),
    ("1000,521 1090,521 1131,561 1060,600 990,586", 0.8, 11),
    ("1080,150 1130,140 1180,170 1170,200 1110,196", 0.7, 10),
    ("905,420 950,412 968,440 945,462 910,455", 0.35, 9),
    ("1175,340 1215,330 1232,370 1215,405 1180,395", 0.5, 9),
]
# bright cream areas between them
CREAM = [(900, 280, 60, 50), (950, 430, 55, 45), (1160, 375, 55, 40), (1120, 210, 40, 28), (840, 440, 40, 40),
         (1040, 300, 34, 30), (960, 235, 36, 26)]


def draw_moon(c):
    """the full moon in 3266 screen coordinates: olive ground, cloudy cream mottling, olive rim"""
    cx, cy = MOON_C
    fill(c, circle(cx, cy, 330), "#000",
         shader=rad((cx, cy), 330, [col("#c9cfa0", 0.0), col("#c9cfa0", 0.55), col("#9a9eb4", 0.25),
                                    col("#8084aa", 0.0)], [0, 0.74, 0.84, 1.0]))
    with layer(c, blur=3.5):
        fill(c, MOON, "#000", shader=rad((cx - 10, cy - 6), 256,
                                         ["#eef0d1", "#d3d9a6", "#a9b566", "#8e9a52", "#96a164"],
                                         [0.17, 0.37, 0.56, 0.88, 0.96]))
        with clip(c, MOON):
            for sp, a, b in MARIA:
                fill(c, path(sp), "#a3aa62", a=a * 0.9, blur=b * 0.7)
            # cloudy cream: two octaves of noise used as opacity of a near-white, strongest away from the rim
            with layer(c, a=1.0):
                fill(c, MOON, "#000", shader=noise(0.0105, 0.0105, 4, 66.0, color="#fcfeee", gain=5.6, bias=0.3))
                fill(c, MOON, "#000", shader=noise(0.022, 0.022, 3, 68.0, color="#fcfeee", gain=3.2, bias=0.0))
                fill(c, MOON, "#000", blend="dstin",
                     shader=rad((cx, cy), 252, ["#000000ff", "#000000ff", "#00000066", "#00000000"],
                                [0, 0.7, 0.88, 1.0]))
            for x, y, rx, ry in CREAM:
                fill(c, ellipse(x, y, rx, ry), "#fbfce8", a=0.45, blur=16)
            for sp, a, b in MARIA[:1] + MARIA[5:9] + MARIA[11:13]:
                fill(c, path(sp), "#a2ac5c", a=a * 0.42, blur=b * 0.9)
            # the olive rim is wide at the bottom and upper right, thin at the left
            fill(c, ellipse(1010, 618, 190, 50), "#a9af68", a=0.75, blur=14)
            fill(c, ellipse(1226, 330, 36, 150), "#a9af68", a=0.65, blur=13)
            fill(c, ellipse(1124, 128, 110, 30, 18), "#aeb46e", a=0.6, blur=13)
            fill(c, ellipse(876, 146, 90, 26, -24), "#b4ba78", a=0.45, blur=13)
            fill(c, ellipse(778, 390, 18, 110), "#b0b672", a=0.45, blur=11)


def draw_sky(c):
    fill(c, rect(KX0, KY0, KW, KH), "#000",
         shader=lin((0, -167), (0, 1330), ["#43447f", "#3c407d", "#444471", "#313667", "#21255d"],
                    [0, 0.3, 0.58, 0.78, 1.0]))
    mx, my = 1041.0, 153.0
    fill(c, rect(KX0, KY0, KW, KH), "#000",
         shader=rad((mx, my), 1050, [col("#7a7ea6", 0.6), col("#6f7299", 0.5), col("#5e6090", 0.22),
                                     col("#5e6090", 0.0)], [0, 0.3, 0.62, 1.0]))
    fill(c, rect(KX0, KY0, KW, KH), "#000",
         shader=rad((2050, 760), 760, [col("#5c5a6c", 0.55), col("#5c5a6c", 0.0)]))
    fill(c, rect(KX0, KY0, KW, KH), "#000",
         shader=rad((40, 900), 560, [col("#4c4c72", 0.4), col("#4c4c72", 0.0)]))


# ---------------------------------------------------------------------------------------------- towers (S27)
TA2 = poly("-160,96 118,410 100,700 86,1290 -160,1290")
B2 = ((96, 690), (300, 678), (306, 1290), (90, 1290))
B2_SIDE = ((300, 678), (376, 762), (404, 1290), (306, 1290))
CT_L = ((555, 650), (725, 572), (722, 1290), (552, 1290))
CT_R = ((725, 572), (900, 642), (898, 1290), (722, 1290))
RT_W = ((1163, 438), (1443, 268), (1440, 1290), (1150, 1290))
RT_O = ((1443, 268), (1690, 612), (1704, 1290), (1440, 1290))
TE2 = poly("1790,-320 1748,-40 1763,130 1803,330 1823,510 1838,800 1852,1290 2140,1290 2140,-320")
SM2 = ((985, 1002), (1140, 986), (1142, 1290), (985, 1290))
DOME2 = path("1436,1292! 1444,1090 1470,1012 1530,962 1600,946 1700,950 1760,985 1794,1042 1808,1110 1814,1292!")
D2_DABS = [(1490, 1040, 6, 14, -8), (1510, 1062, 5, 12, -6), (1540, 1012, 6, 10, 0), (1552, 1000, 6, 13, 6),
           (1566, 1042, 5, 16, -4), (1536, 1062, 5, 12, 0), (1640, 992, 6, 14, -8), (1656, 1032, 6, 18, -6),
           (1630, 1052, 5, 12, 0), (1686, 986, 5, 8, 0), (1600, 1072, 4, 10, 0), (1716, 1020, 4, 8, 0),
           (1590, 1004, 4, 7, 0), (1476, 1070, 4, 9, 0), (1746, 1056, 4, 7, 0)]
D2_RIM = [("1500,985 1510,979 1522,974", 5), ("1620,948 1636,946 1652,946", 5), ("1700,950 1708,952 1716,956", 4),
          ("1735,965 1741,968 1746,972", 4)]
LIGHTS = [(302, 676, 9), (374, 764, 9), (558, 634, 8), (725, 566, 9), (903, 640, 9), (1213, 258, 11),
          (1458, 183, 11), (1626, 405, 11), (1724, 48, 11), (1163, 436, 7), (118, 412, 8)]


def draw_towers(c):
    """the towers in 3227 screen coordinates"""
    with layer(c, blur=6.5):
        fill(c, TA2, "#000", shader=lin((0, 120), (0, 1200), ["#d4d4e2", "#c6c6d8", "#b4b6c8", "#a6abbb"]))
        with clip(c, TA2):
            tex_fill(c, TA2, noise(0.006, 0.012, 3, 71.0, gain=1.6), a=0.55, blend="soft")
            for i in range(26):          # faint slanted storey lines
                y = 240 + i * 44
                stroke(c, line(-160, y - 110, 120, y + 60), "#8e90a6", 7, a=0.3, cap="butt")
        facade(c, B2, lin((0, 690), (0, 1250), ["#c2c2d2", "#b1b1c4", "#a4a6ba", "#9c9eb4"]), rows=14, cols=4,
               row_c="#6c6f84", col_c="#dedeea", row_w=17, col_w=12, row_a=0.55, col_a=0.5,
               cells=(18, "#5c5f74", 0.55), seed=81, mottle=0.7)
        stroke(c, line(96, 706, 300, 694), "#e2e2ee", 16, a=0.8, cap="butt")
        facade(c, B2_SIDE, lin((300, 0), (404, 0), ["#252a1e", "#1d211b", "#191d16"]), rows=0, cols=0, seed=82,
               mottle=0.3)
        taper(c, "372,940,4 400,1006,30 432,1084,56 470,1190,70", color="#b4b6c8", a=0.7)
        facade(c, CT_L, lin((0, 590), (0, 1250), ["#a6a8ba", "#9a9cae", "#888b9c", "#7c7e90"]), rows=13, cols=3,
               row_c="#5e6074", col_c="#c8c8d8", row_w=15, col_w=10, row_a=0.55, col_a=0.4,
               cells=(12, "#55586c", 0.5), seed=83, mottle=0.7)
        facade(c, CT_R, lin((0, 580), (0, 1250), ["#33343c", "#26262c", "#18171b", "#1c1c22"]), rows=16, cols=4,
               row_c="#5c5e6a", col_c="#0e0e12", row_w=6, col_w=7, row_a=0.4, col_a=0.4,
               cells=(16, "#70727e", 0.5), seed=84, mottle=0.6)
        facade(c, SM2, lin((0, 990), (0, 1250), ["#7c7e8e", "#666878", "#4c4e5c"]), rows=6, cols=4,
               row_c="#3c3e4a", col_c="#b4b6c4", row_w=6, col_w=12, row_a=0.4, col_a=0.6, seed=85, mottle=0.4)
        # right tower: white face with bright pilasters, olive face with one pale strip
        facade(c, RT_W, lin((1150, 0), (1443, 0), ["#b9bccd", "#a2a7bb", "#989bb1", "#8f91a8", "#a2a4be"]),
               rows=22, cols=0, row_c="#787a92", row_w=9, row_a=0.35, fore=0.9, cells=None, seed=86, mottle=0.6)
        with clip(c, poly("1163,438 1443,268 1440,1290 1150,1290")):
            for x0, x1, w, a in ((1158, 1150, 20, 0.75), (1218, 1206, 44, 0.8), (1312, 1298, 40, 0.6),
                                 (1262, 1252, 12, 0.35), (1392, 1382, 26, 0.4)):
                stroke(c, line(x0, 260, x1, 1290), "#dcdcea", w, a=a, cap="butt")
            for i in range(30):          # storey lines converge to the right-hand vanishing point
                y = 330 + i * 34
                stroke(c, line(1150, y + 62, 1443, y - 100 + i * 2.2), "#74768e", 5, a=0.3, cap="butt")
        facade(c, RT_O, lin((1440, 0), (1704, 0), ["#23261a", "#292b1d", "#2a2c1e", "#34372a", "#2c2e22"],
                            [0, 0.3, 0.55, 0.8, 1]), rows=0, cols=0, seed=87, mottle=0.35)
        with clip(c, poly("1443,268 1690,612 1704,1290 1440,1290")):
            stroke(c, line(1606, 500, 1616, 1290), "#74788a", 16, a=0.75, cap="butt")
            stroke(c, line(1540, 420, 1548, 1290), "#3a3e2e", 22, a=0.6, cap="butt")
        stroke(c, line(1458, 186, 1455, 272), "#8a8c9c", 6)
        fill(c, TE2, "#000", shader=lin((0, -300), (0, 1200), ["#c8cad4", "#c0c2cb", "#a2a6b2", "#848a97",
                                                               "#8a8e9e"], [0, 0.35, 0.55, 0.72, 1]))
        with clip(c, TE2):
            tex_fill(c, TE2, noise(0.008, 0.008, 3, 73.0, gain=1.7), a=0.6, blend="soft")
            for i in range(60):          # slanted storey lines
                y = -330 + i * 30
                stroke(c, line(1740, y + 70, 2140, y - 120), "#7c8090", 6, a=0.35, cap="butt")
    # glass tower top at the lower right
    with layer(c, blur=3.0):
        fill(c, DOME2, "#000", shader=lin((0, 946), (0, 1290), ["#17142a", "#2b2843", "#3d3a5c", "#5a5784",
                                                                "#8a88b0"], [0, 0.2, 0.45, 0.75, 1]))
        with clip(c, DOME2):
            tex_fill(c, DOME2, noise(0.02, 0.006, 3, 43.0, gain=1.5), a=0.45, blend="soft")
            fill(c, poly("1700,950 1830,950 1830,1292 1760,1292"), "#000",
                 shader=lin((1730, 0), (1812, 0), [col("#12101a", 0.0), col("#12101a", 0.9)]))
    with layer(c, blur=1.7):
        with clip(c, DOME2):
            r = rng_for("d2-dabs")
            for x, y, rx, ry, rot in D2_DABS:
                fill(c, ellipse(x, y, rx, ry, rot), "#eceaf6", a=0.92)
            for i in range(40):
                x = 1470 + r.rand() * 280
                y = 1085 + r.rand() * 190
                fill(c, ellipse(x, y, 3 + 3 * r.rand(), 6 + 12 * r.rand(), -8 + 10 * r.rand()), "#e4e2f2",
                     a=0.5 + 0.4 * r.rand())
        for sp, w in D2_RIM:
            taper(c, sp, w, "#b9b7c9", a=0.8, w0=0.3, w1=0.3)
    for x, y, r_ in LIGHTS:
        red_light(c, x, y, r=r_)


def draw_bg2_art(c):
    """sky, moon and towers in key coordinates"""
    draw_sky(c)
    with xf(c, S66[0], S66[1], s=S66[2]):
        draw_moon(c)
    with xf(c, S27[0], S27[1], s=S27[2]):
        draw_towers(c)


def draw_bg2(c, ctx, f):
    def fn(cv):
        cv.translate(-KX0, -KY0)
        draw_bg2_art(cv)
    img, ppa = ctx.cache("s30up_bg", KW, KH, fn, res=1.0)
    with xf(c, m=CAM_T.matrix(f)):
        draw_image(c, img, KX0, KY0, KW, KH)


# ---------------------------------------------------------------------------------------------- Ryuk, drawing D
INK = "#07090c"
D_LW_SPEC = ("760,130! 640,150 560,195 480,215 400,232 300,246 200,258 100,270 -60,285! -60,505! 60,490 "
             "140,475! 120,450! 220,445 300,430 380,410 450,380 520,330 600,280 760,250!")
D_RW_SPEC = ("1040,130! 1160,150 1250,185 1330,205 1420,215 1560,228 1700,238 1820,244 1980,250! 1980,560! "
             "1880,560 1800,560 1700,548 1600,530 1500,490 1420,450 1330,400 1260,350 1200,300 1040,250!")
D_LWING = path(D_LW_SPEC)
D_RWING = path(D_RW_SPEC)
D_HEAD = path("600,-60! 1190,-60! 1214,40 1196,120 1120,172 1000,176 900,168 800,172 690,176 610,130 580,50")
D_HEAD_P = np.array([[600.0, -40.0], [1200.0, -40.0], [1210.0, 130.0], [590.0, 130.0]])
D_BODY = path("740,100! 1040,100! 1052,200 1034,300 1062,400 1120,520 1180,640 1232,705! 1205,760 1210,900! "
              "1170,800 1150,765! 1124,772 1100,960! 1062,800 1020,760 980,730 940,780! 930,740 905,715 880,700! "
              "860,715 835,740 820,790! 790,760 760,740 722,772 700,960! 668,822 660,960! 640,800! 610,930! "
              "612,782 600,780! 592,760 600,650 640,520 700,400 730,300 728,200")
D_LLEG = path("620,740! 790,740! 800,900 800,1120! 600,1120! 606,900")
D_RLEG = path("960,740! 1150,740! 1186,900 1218,1120! 1028,1120! 1000,900")
D_HAIR = [("640,120 575,100 522,96", 22), ("650,90 590,66 544,59", 22), ("660,60 606,36 566,29", 20),
          ("670,34 628,14 596,7", 18), ("1120,40 1152,22 1176,15", 18), ("1140,70 1178,56 1206,51", 20),
          ("1150,100 1196,90 1235,88", 22), ("1168,146 1228,146 1280,154", 22), ("700,172 660,196 630,222", 16),
          ("1100,178 1136,200 1160,226", 16)]
D_ARMS = ["548,330,62 500,400,54 452,500,46 420,580,42 408,640,46", "1272,330,62 1320,410,54 1362,520,46 "
          "1392,600,42 1404,650,46"]
D_HANDS = [path("392,606 430,606 452,636 454,680 438,706 402,710 376,690 372,648"),
           path("1384,620 1422,616 1456,636 1474,672 1466,708 1432,722 1396,708 1378,668")]
D_CLAWS = [("384,652 362,668 358,694", 20), ("392,684 372,736 374,782", 24), ("416,694 420,754 427,804", 24),
           ("440,680 452,712 450,742", 21), ("398,622 372,628 356,646", 16),
           ("1388,676 1366,706 1358,738", 20), ("1404,700 1408,768 1420,828", 24), ("1436,708 1456,766 1464,812", 24),
           ("1464,684 1482,712 1486,740", 21), ("1452,632 1480,640 1496,658", 16)]
D_BLADES = [("420,430 300,470 180,505 70,535", 44), ("560,330 520,400 500,450", 26), ("1330,400 1290,440 1270,476", 26),
            ("1500,500 1620,560 1740,590 1850,596", 40), ("240,440 180,470 120,476", 30)]
D_RIMS = [("507,191,2 580,150,5 660,104,6 735,74,3", 0.8), ("30,220,1 120,238,3 206,250,3 338,243,1", 0.6),
          ("1250,176,2 1323,206,5 1470,235,5 1617,235,2", 0.7), ("1015,59,2 1038,66,4 1059,74,2", 0.6)]


def _paint_soft(c, wings, body, crisp, soft):
    rec = skia.PictureRecorder()
    wings(rec.beginRecording(skia.Rect.MakeLTRB(-600.0, -600.0, 2600.0, 1800.0)))
    pic = rec.finishRecordingAsPicture()
    with layer(c, blur=B_HALO * soft, a=0.5, cf=skia.ColorFilters.Blend(col(C_HALO), skia.BlendMode.kSrcIn)):
        c.drawPicture(pic)
    with layer(c, blur=B_TIP * soft):
        c.drawPicture(pic)
    with layer(c, blur=B_BODY * soft):
        body(c)
    with layer(c, blur=B_SPIKE * soft):
        crisp(c)


def _d_wings(c):
    sh = rad((950, 300), 1000, [C_ROOT, C_ROOT, C_TIP], [0.0, 0.3, 1.0])
    for shp in (D_LWING, D_RWING):
        fill(c, shp, "#000", shader=sh)
    for sp, w in D_BLADES:
        taper(c, sp, w, "#000", w0=1.0, w1=0.0, peak=0.0, shader=sh)
    lw, rw = pts(D_LW_SPEC)[0], pts(D_RW_SPEC)[0]
    fringe(c, lw, 1, 8, 9, 62.0, -24.0, "d-lwt", w=0.2, inward=8.0)      # barbs along the upper edges
    fringe(c, rw, 1, 8, 9, 62.0, 24.0, "d-rwt", w=0.2, inward=8.0)
    fringe(c, lw, 9, 19, 11, 96.0, -150.0, "d-lwb", w=0.3, inward=16.0)  # feather ends along the trailing edges
    fringe(c, rw, 9, 19, 11, 96.0, 150.0, "d-rwb", w=0.3, inward=16.0)


def _d_body(c):
    for shp in (D_HEAD, D_BODY, D_LLEG, D_RLEG):
        fill(c, shp, C_BODY)
    for sp in D_ARMS:
        taper(c, sp, color=C_BODY)
    for shp in D_HANDS:
        fill(c, shp, C_BODY)
    # the head is a shock of spikes; kilt sides are ragged
    ruff_spikes(c, D_HEAD_P, 34, 96.0, "d-head", 150.0, 390.0)
    r = rng_for("d-fringe")
    for i in range(9):
        t = i / 8.0
        x = 600 + 20 * math.sin(i * 1.7)
        y = 560 + t * 300
        taper(c, [(x + 30, y - 30), (x - 6, y + 10), (x - 26 - 18 * r.rand(), y + 44 + 30 * r.rand())],
              20, C_BODY, w0=1.0, w1=0.0, peak=0.0)
        x2 = 1170 + 62 * t
        y2 = 540 + t * 260
        taper(c, [(x2 - 30, y2 - 30), (x2 + 6, y2 + 10), (x2 + 22 + 20 * r.rand(), y2 + 44 + 30 * r.rand())],
              20, C_BODY, w0=1.0, w1=0.0, peak=0.0)


def _d_crisp(c):
    for sp, w in D_HAIR + D_CLAWS:
        taper(c, sp, w, C_BODY, w0=1.0, w1=0.0, peak=0.0)
    for sp, a in D_RIMS:
        taper(c, sp, color="#8e92a8", a=a)


def draw_fig_d(c, soft=1.0):
    _paint_soft(c, _d_wings, _d_body, _d_crisp, soft)


E_LWING = path("400,-60! 340,40 294,88 220,170 147,250 0,368 -60,410! -60,540! 0,485 80,440 147,397 294,294 "
               "368,220 440,140 500,60 530,-60!")
E_RWING = path("1440,-60! 1545,62 1652,177 1729,254 1806,346 1883,462 1990,620! 1990,700! 1875,538 1806,477 "
               "1729,415 1652,362 1545,308 1452,254 1360,177 1291,69 1240,-60!")
E_BODY = path("610,-60! 1200,-60! 1196,60 1186,88! 1180,60 1120,70 1096,100! 1104,180 1124,260 1150,300 1160,340 "
              "1150,400 1140,450 1128,500! 1050,500! 1062,440 1072,380 1060,320 1040,262 1010,214 986,180! 966,186 "
              "960,215! 944,166 925,125! 908,158 895,195! 882,172 866,142 850,115! 828,128 800,152 770,202 742,252 "
              "722,300 730,350 722,400 716,452 742,500! 664,500! 654,440 648,380 640,320 646,262! 645,240! 640,200 "
              "634,160! 624,200! 616,150 612,80")
# legs: left 632..735 wide at y 368, 662..735 at 588, 720..816 at 809, foot down to ~950 (it ran on to 1088);
# right 1051..1162 at y 368, 1074..1162 at 560 (the knee bows out), 1029..1103 at 735, 985..1059 at 912, toe 1015,978
E_LLEG = "684,368,104 690,470,92 698,588,76 724,662,82 750,740,92 768,809,96 772,870,84 768,920,60 764,950,24"
E_RLEG = "1106,368,110 1118,470,96 1118,560,88 1100,650,82 1066,735,76 1040,830,76 1022,912,74 1016,955,50 " \
         "1015,980,10"
E_KSPK = [("618,130 620,170 622,202", 16), ("640,150 644,200 645,242", 18), ("662,160 666,196 668,224", 16),
          ("680,140 683,166 684,187", 14), ("1188,84 1194,120 1199,152", 12), ("1214,98 1223,146 1231,192", 13),
          ("1150,90 1160,150 1166,196", 16)]
# left arm: 559,59 / 515,176 / 500,235 (it came in from 660,30); the hands sit where they were typed (palms
# 470..545 and 1250..1324 at y 220..300)
E_ARMS = ["575,20,50 552,80,48 530,140,46 512,190,42 500,235,44", "1176,30,60 1228,104,52 1260,196,46 1296,270,42 "
          "1312,300,44"]
E_HANDS = [path("456,250 502,240 542,258 552,296 526,322 480,328 450,300"),
           path("1282,282 1322,270 1356,286 1370,318 1352,344 1308,348 1280,322")]
E_CLAWS = [("460,296 446,348 452,398", 22), ("484,314 478,358 488,396", 22), ("508,318 514,350 518,378", 20),
           ("540,290 549,324 545,352", 19), ("456,266 438,298 436,336", 17),
           ("1290,318 1276,350 1282,380", 20), ("1312,336 1308,354 1312,370", 18), ("1338,330 1348,362 1347,392", 22),
           ("1358,300 1367,326 1362,350", 18), ("1296,290 1272,300 1262,322", 15)]
E_BLADES = [("1290,140 1400,222 1486,254 1560,262", 20), ("430,232 500,214 560,202", 12),
            ("1790,400 1850,470 1900,560 1930,660", 46), ("1740,420 1800,500 1850,600 1870,690", 40),
            ("1680,380 1740,450 1790,520 1820,600", 36), ("90,330 40,390 -20,430", 34),
            ("330,300 250,356 150,400 60,470", 26), ("420,262 340,318 250,372 170,420", 22)]
E_BODY_P = np.array([[618.0, 90.0], [700.0, 96.0], [790.0, 100.0], [900.0, 96.0], [1010.0, 100.0], [1100.0, 96.0],
                     [1200.0, 84.0]])
E_RIMS = [("130,232,1 190,190,3 250,150,3 300,104,1", 0.6), ("1300,150,1 1370,200,3 1440,234,3 1480,250,1", 0.6)]


# The held drawing of 3229 / 3230 (and, fading, 3231): the figure ~640 px higher, only the lower legs hang into the
# frame (bottoms at y ~316), and beside them the arms, lower and larger than in E (two dark shapes 353..485 and
# 1265..1485 down to y ~290).  Drawn as E with the arm groups moved against the legs by E_ARM_OFF (arm_k = 1).
E_ARM_OFF = ((-70.0, 530.0), (70.0, 545.0))
E_HAND_C = ((500.0, 290.0), (1325.0, 310.0))


def _e_wings(c):
    sh = rad((900, 100), 1100, [C_ROOT, C_ROOT, C_TIP], [0.0, 0.3, 1.0])
    for shp in (E_LWING, E_RWING):
        fill(c, shp, "#000", shader=sh)
    for sp, w in E_BLADES:
        taper(c, sp, w, "#000", w0=1.0, w1=0.0, peak=0.0, shader=sh)
    r = rng_for("e-fringe")
    for i in range(10):                       # feather tips along the trailing edges of the wings
        t = (i + 0.5) / 10.0
        x = 500 - 500 * t
        y = 70 + 410 * t
        taper(c, [(x + 30, y - 40), (x - 4, y - 4), (x - 30 - 30 * r.rand(), y + 30 + 30 * r.rand())], 24, C_ROOT,
              w0=1.0, w1=0.0, peak=0.0)
        x2 = 1300 + 600 * t
        y2 = 90 + 520 * t
        taper(c, [(x2 + 10, y2 - 50), (x2 + 4, y2 - 6), (x2 + 10 + 30 * r.rand(), y2 + 40 + 30 * r.rand())], 24,
              C_ROOT, w0=1.0, w1=0.0, peak=0.0)


def _e_arm_xf(c, i, k):
    return xf(c, E_ARM_OFF[i][0] * k, E_ARM_OFF[i][1] * k, s=1.0 + 0.3 * k, about=E_HAND_C[i])


def _e_body(c, k):
    fill(c, E_BODY, C_BODY)
    taper(c, E_LLEG, color=C_BODY)
    taper(c, E_RLEG, color=C_BODY)
    for sp, w in E_KSPK:
        taper(c, sp, w, C_BODY, w0=1.0, w1=0.0, peak=0.0)
    fringe(c, E_BODY_P, 0, 6, 22, 120.0, 86.0, "e-kilt", w=0.3, inward=50.0, spread=44.0)
    for i in (0, 1):
        with _e_arm_xf(c, i, k):
            taper(c, E_ARMS[i], color=C_BODY)
            fill(c, E_HANDS[i], C_BODY)


def _e_crisp(c, k):
    for i in (0, 1):
        with _e_arm_xf(c, i, k):
            for sp, w in E_CLAWS[5 * i:5 * i + 5]:
                taper(c, sp, w, C_BODY, w0=1.0, w1=0.0, peak=0.0)
    # toes
    for sp, w in (("996,940 986,960 984,978", 12), ("1014,944 1016,966 1012,984", 12), ("1024,930 1034,950 1036,966", 10),
                  ("752,930 742,952 738,972", 14), ("778,930 784,954 782,974", 14)):
        taper(c, sp, w, C_BODY, w0=1.0, w1=0.0, peak=0.0)
    for sp, a in E_RIMS:
        taper(c, sp, color="#8e92a8", a=a)


def draw_fig_e(c, soft=1.0, arm_k=0.0):
    _paint_soft(c, _e_wings, lambda cv: _e_body(cv, arm_k), lambda cv: _e_crisp(cv, arm_k), soft)


E_RISE = Track([(3224, 0.0), (3228, 0.0), (3229, -640.0), (3230, -648.0), (3231, -690.0), (3232, -900.0),
                (3233, -1100.0)])
# drift of drawing D (screen px against 3223) and its size while he comes up toward the camera
D_DY = Track([(3221, 34.0), (3222, 14.0), (3223, 0.0)])
D_S = Track([(3221, 1.05), (3223, 1.0)])
E_IN = Track([(3224, -30.0), (3225, -12.0), (3226, 0.0)])
# softness of the figure (x the blurs of the view-2 keys): soft after the smear and on the change of drawing, as
# in view 2 while a drawing is held, and blurring away as he leaves
FIG_SOFT = Track([(3221, 1.6), (3222, 1.3), (3223, 1.0), (3224, 1.8), (3225, 1.5), (3226, 1.1), (3227, 1.0),
                  (3228, 1.0), (3229, 2.4), (3234, 2.4)])
# the figure is painted into its own image (half the output resolution when the output is large: every blur
# layer costs ~0.4 s at 1080p) and cached per drawing and softness
UP_BOX = (-80.0, -80.0, 2080.0, 1260.0)


def _up_fig(ctx, which, soft, arm_k=0.0):
    x0, y0, w, h = UP_BOX

    def fn(cv):
        cv.translate(-x0, -y0)
        if which == "D":
            draw_fig_d(cv, soft)
        else:
            draw_fig_e(cv, soft, arm_k)

    return ctx.cache(("s30up_fig", which, soft, arm_k), w, h, fn, res=0.5 if ctx.scale > 0.75 else 1.0)[0]


def _put(c, img, dy=0.0, s=1.0, about=(0.0, 0.0), a=1.0):
    x0, y0, w, h = UP_BOX
    draw_image(c, img, about[0] + (x0 - about[0]) * s, about[1] + (y0 - about[1]) * s + dy, w * s, h * s, a=a)


def draw_ryuk_up(c, f, ctx=None):
    soft = round(float(FIG_SOFT(f)), 2)
    arm_k = 1.0 if f >= 3228.5 else 0.0
    if ctx is None:                                   # no cache at hand: draw directly
        if f < 3223.5:
            with xf(c, 0, D_DY(f), s=D_S(f), about=(900, 300)):
                draw_fig_d(c, soft)
        elif f < 3234:
            with xf(c, 0, E_IN(f) + E_RISE(f)):
                draw_fig_e(c, soft, arm_k)
        return
    if f < 3223.5:
        _put(c, _up_fig(ctx, "D", soft), D_DY(f), D_S(f), (900.0, 300.0))
    elif f < 3234:
        blend = f < 3224.5
        if blend:
            _put(c, _up_fig(ctx, "D", soft), -130.0, a=0.75)
        _put(c, _up_fig(ctx, "E", soft, arm_k), E_IN(f) + E_RISE(f), a=0.5 if blend else 1.0)
        if 3231.5 <= f < 3234.5:
            # the last trailing toe tips at the top of the frame
            a = ramp(f, 3233, 3234.4, 1.0, 0.0)
            for x, y1 in ((745, 340), (1132, 356)):
                taper(c, "%d,-20 %d,%d %d,%d" % (x, x + 4, y1 * 0.5, x + 2, y1), 13, INK, a=a, w0=1.0, w1=0.0,
                      peak=0.0, blur=2)


FEATHER_TRACKS = [
    [(3231, 1366, 469, 158, 43, -44), (3233, 1372, 469, 177, 52, -44), (3235, 1352, 540, 200, 50, -30),
     (3236, 1331, 592, 230, 56, -36), (3238, 1342, 591, 247, 61, -36), (3240, 1309, 714, 300, 60, -25),
     (3242, 1283, 745, 367, 73, -30), (3246, 1236, 883, 452, 88, -26), (3248, 1232, 883, 465, 90, -26),
     (3250, 1262, 1064, 300, 60, -8), (3254, 1267, 1100, 280, 40, -1)],
    [(3231, 1887, 273, 118, 39, -44), (3233, 1891, 271, 100, 38, -46), (3234, 1895, 290, 100, 38, -46)],
    [(3236, 1867, 572, 163, 38, 26), (3238, 1872, 563, 150, 37, 26), (3240, 1880, 848, 200, 58, 61),
     (3242, 1859, 813, 280, 80, 59), (3243, 1870, 900, 280, 80, 59)],
    [(3233, 533, 578, 116, 23, -17), (3236, 628, 831, 94, 32, -18), (3238, 641, 824, 99, 30, -18)],
    [(3233, 227, 197, 74, 17, -34), (3236, 258, 487, 61, 14, -43), (3238, 268, 482, 63, 15, -42)],
    [(3250, 65, 247, 393, 85, 68), (3252, 89, 300, 512, 126, 68), (3254, 95, 365, 518, 133, 65),
     (3256, 100, 428, 505, 142, 63), (3258, 99, 428, 506, 141, 63)],
    [(3260, 386, 812, 622, 94, 47), (3262, 418, 848, 653, 147, 44), (3264, 456, 889, 635, 128, 42),
     (3266, 554, 988, 600, 148, 30)],
    [(3262, 1725, 354, 305, 65, -58), (3264, 1590, 450, 330, 68, -58), (3266, 1446, 540, 356, 72, -59)],
    [(3242, 331, 766, 102, 15, -43)], [(3242, 78, 334, 78, 19, -74)],
    [(3246, 375, 1020, 126, 24, -32), (3248, 368, 1019, 125, 23, -33)],
    [(3246, 263, 110, 124, 19, -72), (3248, 256, 108, 125, 19, -72)],
    [(3246, 156, 557, 78, 18, -75), (3248, 148, 556, 77, 18, -75)],
    [(3250, 186, 508, 66, 27, 66)], [(3250, 123, 614, 46, 15, -68), (3252, 110, 643, 94, 21, -73),
                                     (3254, 95, 688, 50, 14, -76), (3256, 76, 733, 100, 21, -76),
                                     (3258, 71, 734, 106, 22, -78), (3260, 63, 797, 52, 17, -87),
                                     (3262, 60, 809, 67, 22, -84), (3266, 85, 950, 100, 22, -84)],
    [(3252, 1088, 671, 71, 15, -67), (3256, 1015, 672, 60, 14, -52), (3258, 1009, 670, 60, 14, -51)],
    [(3256, 1914, 271, 56, 12, -87), (3258, 1912, 269, 66, 16, -89)],
    [(3260, 7, 326, 140, 21, 86)], [(3260, 694, 1067, 68, 17, 20)],
    [(3262, 992, 770, 72, 17, -79), (3266, 980, 868, 82, 20, 77)], [(3262, 1809, 426, 53, 10, -53)],
    [(3262, 169, 124, 63, 9, -31), (3266, 82, 207, 94, 16, -46)],
    [(3262, 480, -60, 230, 80, -42), (3264, 474, -20, 230, 80, -42), (3266, 469, 28, 230, 80, -42)], [(3266, 1913, 360, 149, 15, -89)], [(3266, 1678, 36, 54, 12, 57)],
    [(3266, 1726, 485, 64, 15, -58)], [(3266, 1332, 551, 48, 12, -74)], [(3266, 1147, 20, 45, 9, 65)],
    # + the feather that crosses the moon and falls past the right tower
    [(3234, 938, 70, 100, 22, -72), (3236, 960, 180, 110, 24, -74), (3238, 968, 188, 110, 24, -74),
     (3240, 1050, 330, 90, 20, -72), (3242, 1094, 437, 70, 18, -75), (3246, 1180, 666, 80, 19, -77),
     (3248, 1172, 665, 80, 19, -76), (3250, 1210, 820, 70, 18, -70)],
    # + right of the moon, down onto the right tower
    [(3234, 1250, 250, 76, 16, -80), (3236, 1265, 360, 80, 17, -78), (3238, 1270, 366, 80, 17, -78),
     (3242, 1415, 597, 75, 13, -70), (3246, 1520, 830, 60, 14, -66), (3248, 1524, 836, 60, 14, -66),
     (3252, 1600, 1030, 60, 14, -60)],
    [(3234, 1700, 560, 50, 11, -86), (3236, 1705, 640, 52, 11, -86), (3238, 1706, 646, 52, 11, -86),
     (3241, 1712, 760, 50, 11, -84)],                                                             # +
    [(3235, 1310, 660, 44, 12, -30), (3236, 1320, 710, 44, 12, -30), (3238, 1324, 716, 44, 12, -28),
     (3241, 1350, 840, 44, 12, -24)],                                                             # +
    [(3246, 510, 265, 80, 18, 58), (3248, 506, 268, 80, 18, 58), (3251, 520, 380, 70, 16, 64)],    # +
    [(3246, 1505, 255, 70, 18, -40), (3248, 1500, 258, 70, 18, -40), (3251, 1470, 370, 66, 16, -50)],  # +
    [(3246, 155, 545, 100, 18, -74), (3248, 150, 548, 100, 18, -74)],
    # + the one that crosses the moon late in the shot
    [(3252, 1200, 160, 60, 14, -70), (3256, 1140, 340, 64, 15, -66), (3258, 1140, 340, 64, 15, -66),
     (3260, 1080, 408, 70, 16, -72), (3262, 1060, 440, 80, 17, -74), (3266, 1010, 555, 100, 20, -76)],
    [(3258, 550, 10, 60, 13, -80), (3262, 560, 80, 66, 14, -80), (3264, 560, 90, 66, 14, -80),
     (3266, 515, 190, 70, 15, -82)],                                                              # +
    [(3256, 556, 190, 70, 15, -78), (3258, 555, 200, 70, 15, -78), (3262, 560, 280, 76, 16, -78),
     (3266, 575, 345, 80, 16, -76)],                                                              # +
    [(3254, 390, 120, 70, 14, -84), (3258, 385, 230, 74, 15, -84), (3262, 380, 340, 78, 15, -84),
     (3266, 375, 455, 80, 16, -84)],                                                              # +
    [(3258, 705, 480, 60, 13, -80), (3262, 700, 560, 66, 14, -80), (3266, 695, 630, 70, 14, -82)],  # +
    [(3262, 1350, 10, 54, 12, -70), (3266, 1345, 85, 60, 13, -70)],                               # +
    [(3260, 1660, 480, 54, 12, -50), (3262, 1672, 560, 56, 12, -50), (3266, 1740, 640, 60, 13, -46)],  # +
]
FEATHER_COL = "#13152c"
_FTR = [(tr[0][0], tr[-1][0], Track([(t[0], t[1:]) for t in tr]) if len(tr) > 1 else None, tr) for tr in
        FEATHER_TRACKS]


def feather(c, cx, cy, L, w, ang, bend, blur, a=1.0, seed=0):
    """one black feather: a curved vane, widest a little past the middle, with a pointed tip, a notch or two in
    the edge and a short quill"""
    r = math.radians(ang)
    ux, uy = math.cos(r), math.sin(r)
    nx, ny = -uy, ux
    prof = [0.08, 0.46, 0.84, 1.0, 0.94, 0.70, 0.34, 0.0]
    n = len(prof)
    P = []
    for i in range(n):
        t = i / (n - 1.0) - 0.5
        b = bend * L * (0.25 - t * t)
        P.append((cx + ux * L * t + nx * b, cy + uy * L * t + ny * b, w * prof[i]))
    vane = taper_path(P)
    rr = rng_for("fnotch", seed)
    for k in range(0 if L > 250 else 2):         # split barbs: thin wedges cut out of the vane's edge
        i = 3 + int(rr.rand() * 3)
        side = 1.0 if rr.rand() > 0.5 else -1.0
        px, py, pw = P[i]
        ex, ey = px + nx * side * pw * 0.6, py + ny * side * pw * 0.6
        ix, iy = px + nx * side * pw * 0.22, py + ny * side * pw * 0.22
        cut = poly("%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (ix + ux * L * 0.03, iy + uy * L * 0.03,
                                                       ex + ux * L * 0.07, ey + uy * L * 0.07,
                                                       ex - ux * L * 0.01, ey - uy * L * 0.01))
        vane = diff(vane, cut)
    fill(c, vane, FEATHER_COL, a=a, blur=blur)
    q0 = P[0]
    taper(c, [(q0[0] - ux * L * 0.12, q0[1] - uy * L * 0.12), (q0[0], q0[1])], max(2.0, w * 0.1), FEATHER_COL, a=a,
          w0=0.4, w1=1.0, blur=blur * 0.6)


F_FLAT = pts("-50,0! -44,-6 -32,-11 -16,-13.5 2,-12.5 20,-9 36,-4.5 50,0! 36,3.5 20,7 2,10 -16,11.5 -30,9.5 -40,6 "
             "-46,3 -49,1")
F_CURL = pts("-50,0! -45,-7 -38,-13 -24,-16 -10,-15.5 6,-13.5 22,-10 50,0! 35,-4 20,-6.5 10,-7 -2,-3 -12,1 -24,3.5 "
             "-35,4.7 -45,3")
F_EDGE = pts("-50,0! -44,-2 -32,-4 -16,-5.5 2,-5.5 20,-4.5 36,-2.5 50,0! 36,-0.5 20,-1.5 2,-2 -16,-2 -30,-1.2 "
             "-40,-0.4 -46,0.4 -49,0.4")
F_HOOK = pts("-50,0! -48,-16 -36,-30 -16,-36 6,-33 26,-24 42,-11 50,0! 38,-6 24,-13 8,-17 -8,-17 -22,-13 -34,-7 "
             "-42,-2 -48,1")
F_SEQ = (F_FLAT, F_CURL, F_EDGE, F_HOOK)
F_TUMBLE = {0: (3.0, 3236.0, 0.2, -1.0, True), 5: (0.0, 3256.0, 0.03, 1.0, False), 6: (0.0, 3264.0, 0.04, 1.0, False),
            7: (1.0, 3262.0, 0.05, 1.0, False)}


def feather_shape(phase):
    """outline of the tumbling feather at a phase (in-between of the two neighbouring typed views)"""
    k = int(math.floor(phase)) % 4
    u = phase - math.floor(phase)
    u = u * u * (3.0 - 2.0 * u)
    A, B = F_SEQ[k], F_SEQ[(k + 1) % 4]
    return A[0] + (B[0] - A[0]) * u, A[1]


def feather2(c, cx, cy, L, w, ang, phase, blur, a=1.0, flip=1.0):
    """a typed feather: length L along the angle ang, about w across when seen flat"""
    P, C = feather_shape(phase)
    sx = L / 100.0
    sy = min(max(w / 25.0, 0.6 * sx), 1.3 * sx) * flip
    r = math.radians(ang)
    ux, uy = math.cos(r), math.sin(r)
    X = cx + P[:, 0] * sx * ux - P[:, 1] * sy * uy
    Y = cy + P[:, 0] * sx * uy + P[:, 1] * sy * ux
    fill(c, path((np.stack([X, Y], axis=1), C, None)), FEATHER_COL, a=a, blur=blur)
    q = (cx - 50.0 * sx * ux, cy - 50.0 * sx * uy)                 # the quill
    taper(c, [(q[0] - ux * L * 0.1, q[1] - uy * L * 0.1), q], max(2.0, abs(sy) * 2.4), FEATHER_COL, a=a, w0=0.4,
          w1=1.0, blur=blur * 0.6)


def draw_feathers(c, f):
    f = min(f, 3266.0)
    for i, (f0, f1, trk, tr) in enumerate(_FTR):
        if trk is None:
            if abs(f - f0) > 1.0:
                continue
            k = tr[0][1:]
        else:
            if f < f0 - 0.5 or f > f1 + (1.0 if f1 < 3266 else 9.0):
                continue
            k = trk(f)
        x, y, L, w, ang = [float(v) for v in k]
        big = L > 250
        if i in F_TUMBLE:
            p0, fr, rate, flip, rev = F_TUMBLE[i]
        else:                                    # the others: own start view and speed, seeded per feather
            p0, fr, rate = 4.0 * rnd("fph", i), 3231.0, 0.11 + 0.12 * rnd("frt", i)
            flip, rev = (1.0 if (i * 7) % 3 else -1.0), False
        phase = p0 + rate * (f - fr) + 400.0
        feather2(c, x, y, L * 1.04, w * (1.0 if big else 1.08), ang + (180.0 if rev else 0.0), phase,
                 7.0 if big else (2.6 if L > 140 else 1.5), a=0.93 if big else 1.0, flip=flip)


# ---------------------------------------------------------------------------------------------- frame
def draw_up(c, f, ctx):
    fk = min(max(f, 3221.0), 3266.0)
    draw_bg2(c, ctx, fk)
    if f < 3234.5:
        draw_ryuk_up(c, f, ctx)
    if f >= 3230.5:
        draw_feathers(c, f)
