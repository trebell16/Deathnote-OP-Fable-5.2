"""Shot 19 part A: the dark grey face in profile behind the apple and the blurred moonlit background. pointed mouth OPEN with teeth and the yellow background seen through it, closed eye, chin rim) and 2418 (the head tipped in: chevron-shaped profile, mouth SHUT, typed in 2418 screen coordinates and carried into face coordinates by the inverse of the face move). (FACE_M / FACE_T in s19_ryukapple.py) carries both."""
from dn import *
import skia

# ---------------------------------------------------------------------------------------- background
def draw_bg(c):
    c.drawPaint(paint("#f6f7b2"))
    # brighter, paler glow towards the top middle, white-cream low down
    c.drawPaint(paint(shader=rad((500, 60), 700, ["#fbfdc0", "#f6f7b200"])))
    c.drawPaint(paint(shader=lin((0, 760), (0, 1080), ["#efeee000", "#f1eee6"])))
    # soft green blotches (out-of-focus foliage / moon texture)
    for (x, y, rx, ry, a) in ((40, 700, 110, 170, 0.8), (130, 560, 70, 90, 0.4), (620, 90, 120, 90, 0.35),
                              (1380, 1060, 120, 50, 0.5), (1640, 1050, 90, 40, 0.45), (1820, 1060, 80, 40, 0.4),
                              (1270, 900, 40, 70, 0.35)):
        fill(c, ellipse(x, y, rx, ry), "#b9be6e", a=a, blur=45)


# ---------------------------------------------------------------------------------------- face (f2404 coords)
# lit rim along the silhouette (pale band inside the outline)
RIM_CHIN = path("1283,560 1293,617 1313,677 1340,743 1360,803 1380,883 1407,963 1440,1003 1487,1020 1540,1017 "
                "1607,1000 1687,973 1753,943 1820,909! 1807,903 1753,923 1687,950 1620,970 1553,980 1500,970 "
                "1453,937 1427,883 1407,803 1387,730 1363,670 1337,603 1300,566")
BACK = path("1833,-80! 1835,0 1850,167 1875,417 1883,533 1867,583 1830,650 1783,700 1740,780 1700,858 "
            "1780,920! 1920,950! 2100,950! 2100,-80!")
JAW_LINE = "1820,909,1 1870,880,3 1920,850,3"


FACE_M = (1.1012, -0.0855, -188.9, -0.0256, 1.0708, 115.0)      # face coords (2404) -> screen at 2418
_M18 = skia.Matrix.MakeAll(FACE_M[0], FACE_M[1], FACE_M[2], FACE_M[3], FACE_M[4], FACE_M[5], 0, 0, 1)
INV18 = skia.Matrix()
_M18.invert(INV18)

A_UPLIP = path("1152,300 1162,297 1181,279 1200,275 1258,273 1333,271! 1317,278 1275,287 1233,298 1200,310 "
               "1175,323 1160,318")
A_UPLINE = "1333,272,2 1380,268,3 1440,266,4 1500,264,3 1560,264,3 1600,264,5 1626,264,2"
A_TEETH = path("1175,323! 1200,310 1233,298 1275,287 1317,278 1333,273! 1440,268 1560,266 1626,264! 1610,268 "
               "1580,275 1540,285 1500,293 1467,297 1420,305 1380,312 1340,320 1318,318! 1300,330 1282,338 "
               "1260,340 1242,350 1222,360 1203,362 1196,345!")
A_ZIG = "1200,342,1 1203,360,3 1222,360,3 1242,350,3 1256,344,2.5 1252,331,2 1260,340,3 1282,338,3 1300,330,3 1316,320,2.5 1325,316,1"
A_LOWTEETH = path("1203,362 1222,362 1242,352 1256,346 1262,342 1282,340 1300,332 1318,320 1330,330 1340,346 "
                  "1326,368 1320,362 1300,366 1260,372 1215,378 1208,372")
A_DARK = path("1318,318! 1340,320 1380,312 1420,305 1467,297 1500,293 1540,285 1580,275 1610,268 1626,264! "
              "1567,281 1483,314 1400,360 1345,390 1320,402! 1326,372 1340,346 1330,330!")
A_DARK_TOP = "1325,322,10 1400,312,16 1483,300,16 1560,284,10 1622,266,1"      # darkest along its upper edge
A_GAP = path("1213,378 1260,372 1300,366 1318,362 1322,385 1310,405 1290,422 1265,436 1250,442 1235,420 1222,398")
A_GAPLINE = "1255,428,1 1280,414,2 1296,396,1.5 1302,380,0.5"
A_LOWLIP = "1245,447,3 1270,436,5 1298,420,6 1318,402,5 1328,372,4 1342,350,3 1358,340,1"
A_LEAF = path("1292,540 1310,527 1345,508 1385,490 1425,479 1452,476! 1440,492 1410,512 1375,530 1340,545 "
              "1315,555 1300,556")
B_PALE = path("1205,412 1240,398 1270,388 1300,381 1340,377 1380,373 1425,370! 1410,379 1380,389 1340,406 "
              "1300,426 1260,446 1228,462 1212,448 1203,430")
B_ZIG = "1203,440,3 1235,429,7 1262,424,10 1284,413,7 1300,403,12 1320,398,7 1345,391,4 1372,385,4 1400,378,3 1422,372,1"
B_UPLINE = "1213,412,2 1240,398,3 1270,388,4 1300,381,5 1340,377,5 1380,373,5 1420,368,6 1460,364,7 1500,360,7 1540,356,5 1575,354,1"
B_LOWLINE = "1226,462,2 1260,446,3 1300,426,3.5 1340,406,3.5 1380,389,3 1410,379,2 1425,372,0.5"
B_CORNER = path("1492,345 1530,340 1565,348 1572,356 1540,358 1500,358")
B_LEAF = path("1268,632 1285,610 1318,582 1350,561 1382,548 1414,542! 1402,562 1375,588 1345,610 1312,628 "
              "1285,640")

SLATE_DARK = "#263441"
SLATE_LINE = "#252d39"


def draw_mouth_open(c):
    fill(c, A_TEETH, shader=lin((1200, 0), (1600, 0), ["#556670", "#4a5661"]), blur=0.8)
    fill(c, A_LOWTEETH, "#3d4d57", blur=0.8)
    fill(c, A_DARK, "#33424d", blur=0.8)
    with clip(c, A_DARK):
        taper(c, A_DARK_TOP, color=SLATE_DARK, blur=3)
    fill(c, A_GAP, shader=lin((1215, 0), (1320, 0), ["#8a9448", "#b8bc62"]), blur=1.0)
    taper(c, A_GAPLINE, color="#5a6430", a=0.7)
    taper(c, A_LOWLIP, color="#a9b4bf", blur=0.7)
    taper(c, A_ZIG, color="#a9b4bf", blur=0.6)
    fill(c, A_UPLIP, shader=lin((1160, 0), (1330, 0), ["#a4aeb8", "#8e97a4"]), blur=0.8)
    taper(c, A_UPLINE, color=SLATE_LINE, blur=0.8)
    fill(c, A_LEAF, SLATE_DARK, blur=3)


def draw_mouth_shut(c):
    with xf(c, m=INV18):
        fill(c, B_PALE, shader=lin((1210, 0), (1420, 0), ["#56636e", "#434f5a"]), blur=0.9)
        taper(c, B_ZIG, color="#2a3540", blur=0.8)
        taper(c, B_LOWLINE, color="#2a3540", blur=0.7)
        fill(c, B_CORNER, "#2b3540", a=0.7, blur=4)
        taper(c, B_UPLINE, color=SLATE_LINE, blur=1.0)
        fill(c, B_LEAF, SLATE_DARK, blur=4)


def draw_mouth(c, t):
    k = ramp(t, 0.2, 0.4)
    if k < 1:
        draw_mouth_open(c)
    if k > 0:
        with layer(c, a=k):
            fill(c, MOUTH_PATCH, "#3f4c57", blur=6)       # face tone over the open mouth
            draw_mouth_shut(c)


MOUTH_PATCH = path("1150,262! 1340,258 1640,252! 1640,276 1400,372 1300,420 1240,456! 1140,330!")


def mp(spec, M):
    """a point string carried through a matrix (keeps the corner marks)"""
    out = []
    for tok in spec.split():
        x, y = [float(v) for v in tok.rstrip("!").split(",")[:2]]
        q = M.mapXY(x, y)
        out.append("%.1f,%.1f%s" % (q.x(), q.y(), "!" if tok.endswith("!") else ""))
    return " ".join(out)


PROFILE_A = "818,-80! 818,20 825,45 840,68 865,92 900,112 945,135 990,155 1018,165 1035,200 1052,235 1062,255"
PROFILE_B = mp("748,-80! 746,5 733,30 716,62 702,88 699,100 707,128 722,152 748,174 785,197 830,218 875,238", INV18)
FACE_REST = ("1080,262 1110,292 1140,312 1160,335 1180,370 1195,410 1210,445 1228,500 1255,560 1293,617 1313,677 "
             "1340,743 1360,803 1380,883 1407,963 1440,1003 1487,1020 1540,1017 1607,1000 1687,973 1753,943 "
             "1820,909! 1920,957! 2100,1040! 2100,-80!")
FACE_A = PROFILE_A + " " + FACE_REST
FACE_B = PROFILE_B + " " + FACE_REST
RIM_A = ("818,-80! 818,20 822,40 830,58 848,78 870,95 900,112 930,128 960,142 990,155 1018,165 1035,200 1052,235 "
         "1060,252! 1076,255 1084,240 1085,205 1078,180! 1060,190 1045,170 1030,160 1005,145 975,125 940,105 "
         "910,85 885,65 868,45 858,20 858,-80!")
RIM_B = mp("748,-80! 746,5 738,20 730,35 721,53 712,70 704,85 699,95 700,104 705,125 720,150 745,172 775,192 "
           "830,218! 875,214 860,205 825,190 790,172! 760,150 740,128 728,105 735,95 745,80 755,65 765,48 775,30 "
           "784,15 792,0 792,-80!", INV18)
EYE_A = "975,56 995,48 1012,42 1030,44 1050,56 1070,68 1090,78 1065,74 1040,68 1010,62 990,60"
EYE_B = mp("868,154 888,146 905,138 922,138 940,148 958,157 980,168 960,165 935,160 905,156 885,156", INV18)
_KEYS = {}


def _key(k):
    """face outline, rim band and eye for drawing weight k (0 = key 2404, 1 = key 2418)"""
    kk = round(k, 3)
    if kk not in _KEYS:
        if len(_KEYS) > 40:
            _KEYS.clear()
        _KEYS[kk] = (path(tween(FACE_A, FACE_B, kk)), path(tween(RIM_A, RIM_B, kk)), path(tween(EYE_A, EYE_B, kk)))
    return _KEYS[kk]


def draw_face(c, t=0.0):
    """t: progress of the move to the 2418 pose (the chin rim light and the open mouth go as the head turns in)"""
    lit = 1.0 - ramp(t, 0.25, 0.6)
    face, rim, eye = _key(ramp(t, 0.2, 0.4))
    fill(c, face, shader=lin((900, 100), (1700, 700), ["#43515b", "#3a4852", "#33404a"]))
    with clip(c, face):
        fill(c, BACK, "#1b242b", blur=14)
        fill(c, ellipse(1300, 330, 200, 120), "#56636c", a=0.45, blur=50)
        fill(c, rim, "#aaaeb0", blur=1.0)
        if lit > 0:
            fill(c, RIM_CHIN, "#aaaeb0", a=lit, blur=1.4)
        fill(c, eye, "#27333c", blur=1.6)
        draw_mouth(c, t)
        taper(c, JAW_LINE, color="#141b20")
    stroke(c, face, "#1b2227", 2.2, a=0.85, closed=True)


# ---------------------------------------------------------------------------------------- late pose (f2418 screen)
# from ~2410 the jaw has turned further than the rigid face move gives: the lower right is redrawn in screen
# coordinates of 2418 and faded in over the face (2407..2410)
LOW_B = path("1235,935 1320,905 1450,880 1600,850 1760,820 1920,790! 1920,1100! 1260,1100!")
BACK_B = path("1765,-20! 1770,100 1785,200 1800,300 1815,420 1820,560 1810,640 1790,700 1760,760 1720,820 "
              "1710,845 1800,830 1920,800! 1920,-20!")
JAWB_LINE = "1490,1082,2 1600,1003,3 1700,940,3 1800,878,3 1920,812,2"
SLIVER = path("1545,1082! 1600,1040 1680,985 1750,935 1786,905! 1700,958 1625,1006 1580,1045 1562,1082!")
CHIN_GAP = path("1238,940 1250,975 1270,1030 1290,1082! 1200,1082! 1200,940!")
HAIR = ["530,-10,30 560,60,40 590,140,30 615,210,10", "585,-10,24 615,70,30 640,150,22 660,215,6",
        "640,-10,18 660,60,16 672,120,8", "470,-10,30 500,60,30 520,120,12"]


def draw_late(c, w, wh):
    """w: weight of the 2418 lower-right redraw; wh: weight of the out-of-focus hair at the top"""
    if w > 0:
        with layer(c, a=w):
            fill(c, LOW_B, "#3a4652", blur=6)
            fill(c, BACK_B, "#141c22", blur=10)
            fill(c, CHIN_GAP, "#c9cbc0", blur=3)
            taper(c, "1556,1082,3 1640,1022,5 1730,962,5 1810,912,4 1872,878,2", color="#b9c0c4", a=0.8, blur=0.8)   # thin lit jaw rim
            taper(c, JAWB_LINE, color="#141b20")
    if wh > 0:
        with layer(c, a=wh * 0.8, blur=14):
            for h in HAIR:
                taper(c, h, color="#8e8f55")
