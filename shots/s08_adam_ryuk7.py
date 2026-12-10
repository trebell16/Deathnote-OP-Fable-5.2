"""Replaces ryuk4_arm / ryuk4_body / ryuk5_ruff / ryuk5_head in LAYERS (ryuk7_arm, ryuk7_body, ryuk7_ruff, ryuk7_head); the night behind the figure and the trunk to its right are drawn by s08_adam_ryuk6. flat jaw plate and no fanged grin", the collar was "a broad lavender fan of thick strands with two white ovals", "a pale splayed hand sits beside the head", the arm was "lighter, thicker and smooth, with a two-button cuff". Side by head is a dark mass in which only a few soft pale patches stand: the forehead, a dimmer temple, the cheekbone, the thin angular line of the snout, the bright arc of the jaw's rim round the ear hole with the pale drop under it, small teeth along the mouth and four slanted fangs behind them. The collar is a dark violet body with few thin pale curved feathers and thin dark strands over the fan. The raised hand exists, but dim and soft (three fingers). Colours are single picks with the shot's vignette formula divided out (frame and point beside them). Seeded procedures: pencil tremor, scumble(). Layers: ryuk7_arm    the forearm from the bracelet to the shoulder: typed outline (thinner at the wrist), five picked tones along it (pale lilac in the beam of light at the wrist, dark violet towards the shoulder), the shaded under side, 5 pale streaks, 4 sinew lines, the elbow notch. ryuk7_body   the violet body under the collar (five picked tones left to right), the dark seam and two folds, the pink wedge, the lower edge. ryuk7_ruff   the collar: 3 soft lit bands that sweep to the left under the head, 12 thin pale curved feathers (wisp()), 12 thin dark strands over the fan. ryuk7_head   10 soft hair streaks, the raised forearm and the dim hand with three fingers, the shoulder, the cord and the bead (one pale lump), the head (see above), the earring drop. ryuk7_band   NOT in LAYERS (it would have to be drawn after "ryuk_hand", which is not my layer): the rough knobby band round the wrist, for the place of the two-button cuff of s08_adam_rhand."""
import math

from dn import *
import numpy as np
import skia

from .s08_adam_base import *
from .s08_adam_wc import pencil, pencils, pool, bloom, scumble
from .s08_adam_ryuk6 import soft_line, _frame
from .s08_adam_ryuk6 import ryuk6_back, ryuk6_roots          # re-exported: s08_adam.py imports all six layers from here
from .s08_adam_ryuk5 import ROW_S, ROW_C, ROW_T, ROW_A, ROW_B, ROW_X, SPIKES5

F4 = 454
K4 = dict(F=F4)
INKV = "#2a1f30"                 # the figure's line: a dark violet (454: 1600,340 = #262336)
INKB = "#0c0a14"                 # the head's darks (454: 1440,150 = #0e0d17)


def E4(x, y, rx, ry, rot=0.0):
    ax, ay = A(x, y, F4)
    return ellipse(ax, ay, rx, ry, rot)


# ----------------------------------------------------------------------------- the arm
# top edge left -> right, round the shoulder, bottom edge right -> left with the elbow notch
ARM = ("1096,506 1128,505 1180,502 1230,500 1280,495 1320,488 1345,478 1365,466 1390,452 1420,442 1452,452! 1454,490 "
       "1442,512 1424,534 1402,548 1380,556 1340,562 1300,558 1260,548 1236,546! 1226,562! 1214,546! 1200,548 1160,552 "
       "1128,548 1096,548")
# picks 454 along the arm: 1140,520 = #a099af, 1180,532 = #9488a0, 1240,528 = #6d5c72, 1300,532 = #685368, 1380,500 = #634d61
ARM_COLS = ["#9c93aa", "#8c7f96", "#6d5c72", "#685368", "#5f4a5e"]
ARM_POS = [0.0, 0.2, 0.42, 0.64, 1.0]
# pale streaks (1272,508 = #8d788d, 1312,503 = #92798b, 1170,514 = #8d7f94, 1222,541 = #958399)
ARM_STREAKS = (("1146,516,3 1170,513,5 1196,512,3", "#aca4ba", 0.7), ("1250,506,3 1272,508,5 1292,512,3", "#93809a", 0.75),
               ("1300,500,3 1312,503,5 1324,507,3", "#957c8e", 0.75), ("1210,538,2 1222,541,4 1232,540,2", "#958399", 0.7),
               ("1340,488,3 1360,484,5 1378,476,3", "#7c667a", 0.6))
ARM_SINEWS = (("1128,520 1160,522 1200,530 1226,540", 1.2, 0.55), ("1180,508 1220,516 1262,530 1300,548", 1.2, 0.5),
              ("1240,504 1280,514 1320,530 1350,548", 1.1, 0.45), ("1300,492 1340,500 1376,516 1400,536", 1.1, 0.4))


def ryuk7_arm(c):
    with layer(c, blur=0.9):
        a_ = P(ARM, F4)
        (x0, _), (x1, _) = A(1130, 0, F4), A(1400, 0, F4)
        c.drawPath(a_, paint(shader=lin((x0, 0), (x1, 0), ARM_COLS, ARM_POS), blur=0.8))
        with clip(c, a_):
            # the under side in shade (1330,545 = #5b4959, 1150,540 = #6f6075, 1260,540 = #625266)
            wash(c, "1096,538 1160,542 1230,538 1300,546 1380,542 1440,522 1440,572 1096,572", "#4e3d50", a=0.4, blur=5, **K4)
            wash(c, "1340,470 1400,446 1452,452 1454,500 1420,530 1370,530 1340,500", "#58445a", a=0.45, blur=8, **K4)
            for spec, col_, a__ in ARM_STREAKS:
                soft_line(c, spec, col_, a=a__, blur=1.4)
            pencils(c, ARM_SINEWS, 1.1, INKV, **K4)
            scumble(c, a_, "r7arm", 8, 70, [INKV], a=0.2, length=(8, 20), width=(0.4, 0.8), jitter=10)
        pencil(c, "1096,506 1128,505 1180,502 1230,500 1280,495 1320,488 1345,478 1365,466 1390,452", 1.5, INKV, a=0.7, **K4)
        pencil(c, "1402,548 1380,556 1340,562 1300,558 1260,548 1236,546", 1.6, INKV, a=0.75, **K4)
        pencil(c, "1214,546 1200,548 1160,552 1128,548 1096,548", 1.5, INKV, a=0.7, **K4)
        pencil(c, "1236,546 1230,556 1226,562 1220,556 1214,546", 1.6, INKV, a=0.8, **K4)


# the rough band round the wrist (454 px): knobs along its outline.  Not in LAYERS, see the docstring.
BAND = ("1100,500 1108,496 1114,501 1120,497 1127,503 1128,516 1124,530 1128,544 1124,558 1116,564 1108,560 1100,563 "
        "1095,552 1098,538 1094,524 1098,512")


def ryuk7_band(c):
    with layer(c, blur=0.8):
        b_ = P(BAND, F4)
        c.drawPath(b_, paint(INKV, 0.85, None, None, 0.8, style="stroke", w=2.6))
        c.drawPath(b_, paint(shader=lin(A(1096, 500, F4), A(1128, 562, F4), ["#8a809a", "#6a5f78", "#4c4058"]), blur=0.6))
        with clip(c, b_):
            for x_, y_ in ((1108, 508), (1118, 512), (1104, 526), (1116, 534), (1108, 548), (1118, 554)):
                fill(c, E4(x_, y_, 4.2, 3.6), "#9a90a8", a=0.5, blur=1.4)
                fill(c, E4(x_ + 2.5, y_ + 3.0, 3.0, 2.0), INKV, a=0.5, blur=1.2)
        pencils(c, [("1098,512 1110,516 1127,514", 1.0, 0.6), ("1095,538 1110,541 1127,540", 1.0, 0.6)], 1.0, INKV, **K4)


# ----------------------------------------------------------------------------- the body under the collar
BODY = ("1400,296 1440,292 1480,296 1520,300 1560,298 1600,302 1616,330 1617,364 1616,392 1606,408 1590,412 1560,418 "
        "1524,428 1496,436 1484,452 1470,474 1452,492 1436,470 1420,452 1400,440 1390,420 1384,390 1384,350 1390,320")
# picks 454: 1400,350 = #6c596b, 1450,400 = #5c4a5a, 1500,360 = #3e3143, 1580,380 = #443c4e, 1600,340 = #262336
BODY_COLS = ["#6c596b", "#5c4a5a", "#473a4d", "#443c4e", "#2a2638"]
BODY_POS = [0.0, 0.28, 0.5, 0.8, 1.0]


def ryuk7_body(c):
    with layer(c, blur=1.2):
        b_ = P(BODY, F4)
        (x0, _), (x1, _) = A(1392, 0, F4), A(1612, 0, F4)
        c.drawPath(b_, paint(shader=lin((x0, 0), (x1, 0), BODY_COLS, BODY_POS), blur=4.0))
        with clip(c, b_):
            # darker under the head and the bead (1470,300 = #3d3545, 1520,310 = #363240, 1560,300 = #393445)
            wash(c, "1420,286 1620,286 1620,326 1540,330 1470,322 1420,312", "#363240", a=0.75, blur=9, **K4)
            # the lower left towards the arm (1420,430 = #50374a, 1480,440 = #45343f)
            wash(c, "1400,420 1440,412 1490,424 1486,452 1452,492 1420,452", "#4c3646", a=0.6, blur=8, **K4)
            bloom(c, b_, "r7body", ["#6a5a70", "#3a3044", "#54465a"], 26, size=(8, 22), a=(0.06, 0.16), blur=6.0)
            for spec, w_, a_ in (("1500,326 1503,360 1500,402", 3.4, 0.4), ("1540,318 1546,358 1540,400", 3.0, 0.28),
                                 ("1580,318 1586,358 1580,396", 3.0, 0.28)):
                L(c, spec, w_, INKV, a=a_, w0=0.3, w1=0.3, blur=1.8, **K4)
        # its top edge sinks into the dark under the head (1470,300 = #3d3545 just under it, the night above)
        wash(c, "1400,276 1630,280 1630,304 1560,300 1480,298 1400,300", "#221d2e", a=0.6, blur=6, **K4)
        wash(c, "1596,300 1630,300 1630,420 1606,410 1600,360", "#1c1828", a=0.7, blur=8, **K4)
        # the pink wedge and the body's lower edge
        w_ = P("1522,418 1532,410 1542,402 1549,399 1549,408 1541,416 1530,421", F4)
        fill(c, w_, "#a48a94", a=0.9, blur=0.8)
        pencil(c, "1500,428 1530,425 1560,420 1590,412 1606,400", 1.6, INKV, a=0.7, **K4)


FEATHERS7 = (
    ("1404,290 1372,294 1346,302 1322,314 1344,320 1372,316 1404,312", "#857986"),
    ("1400,316 1372,324 1342,338 1316,354 1298,372 1318,372 1344,358 1372,346 1400,338", "#806c74"),
    ("1398,342 1372,358 1350,376 1336,396 1352,392 1372,376 1398,362", "#684f5e"),
    ("1404,356 1378,378 1357,400 1346,424 1341,446 1354,436 1368,414 1388,392 1408,378", "#6c596b"),
    ("1416,378 1402,398 1393,420 1389,442 1400,436 1410,414 1422,394", "#5e4a5c"),
    ("1426,398 1414,424 1408,450 1410,470 1420,456 1428,430 1434,408", "#5a4658"),
)
# pale upper edges of the feathers, then the thin bright curved lines (1420,392 = #826f80, 1438,430 = #7b6475; the
# thin lines' lightest pixels read higher than a 1 px pick on a soft frame)
EDGES7 = (("1404,292,2 1372,296,4 1346,304,4 1324,314,2", "#a096a0", 0.8), ("1398,318,2 1372,326,4 1342,340,4.5 1316,356,4 1300,370,2", "#9a8890", 0.8),
          ("1400,360,2 1385,372,3.5 1362,392,4 1348,418,3.5 1342,442,2", "#9a8a9c", 0.8), ("1396,344,2 1372,360,3 1350,378,3 1338,394,1.5", "#7c6a78", 0.7))
WISPS = (
    "1440,335,1.5 1428,350,3 1418,370,3.5 1412,392,3 1408,412,2.5 1406,424,1.5", "1448,350,1.5 1438,370,3 1430,395,3 1426,420,2",
    "1432,340,1.5 1420,360,2.5 1410,385,2.5 1405,410,1.5", "1456,360,1.5 1447,382,2.5 1441,405,2.5 1438,425,1.5",
    "1445,395,1.5 1437,430,3 1433,460,3 1436,490,2.5 1442,502,1.5", "1470,345,1.5 1458,366,2.5 1450,392,2.5 1447,412,1.5",
    "1490,343,1.5 1478,372,2.5 1470,404,2.5 1466,432,1.5",
)
# thin dark ink lines: under the feathers, between them, and strands that hang over the fan
STRANDS = (
    "1404,312 1372,316 1344,320 1322,316", "1400,338 1372,346 1344,358 1318,372 1298,374", "1398,362 1372,376 1352,392 1336,398",
    "1408,378 1388,392 1368,414 1354,436 1341,448", "1396,385 1390,400 1385,415", "1405,385 1400,402 1396,420",
    "1392,410 1370,422 1345,432", "1340,378 1332,387 1325,395", "1348,372 1339,382 1330,392", "1422,394 1410,414 1400,436",
    "1434,408 1428,430 1420,456", "1322,314 1306,322 1294,334", "1300,372 1288,388 1282,404", "1341,446 1334,462 1332,478",
)


def wisp(c, spec, seed, pale="#9a8a9e", a=0.6):
    """One thin feather line: a soft pale curved line with a thin dark pencil line along its under side."""
    q = K(spec, F4)
    c.drawPath(stroke_path(q, step=1.5), paint(pale, a, None, None, 0.8))
    P_, C, E = q
    xy, _ = spline_xy((P_, C, None), step=1.5)
    tng, nrm, s = _frame(xy)
    rg = rng_for("s08wisp7", seed)
    pencil_draw(c, xy - nrm * 1.6, np.full(len(xy), 0.8), rg, INKV, 0.45, 0.35, 0.1)


def blade7(c, spec, w, body, seed, F=400, k=0.62, pale="#9a8a9c", pa=0.5):
    """One narrow soft feather on a typed spine (root -> tip, frame-F px; w = the old blade's width, drawn k times
    as wide): soft dark edge, body, a pale strip along its upper side, a thin pencil line under it."""
    q = K(spec, F)
    xy, _ = spline_xy(q, step=1.5)
    wid = wprofile(xy, D(w, F) * k, 0.55, 0.0, 0.3)
    tng, nrm, s = _frame(xy)
    sgn = -1.0 if nrm[len(nrm) // 2][1] > 0 else 1.0
    pb = skia.Path()
    ribbon(pb, xy, wid)
    c.drawPath(pb, paint(INKV, 0.55, None, None, 1.2, style="stroke", w=1.8))
    c.drawPath(pb, paint(body, 0.95, None, None, 0.7))
    pe = skia.Path()
    ribbon(pe, xy + nrm * sgn * (wid * 0.3)[:, None], np.maximum(wid * 0.3, 0.6))
    c.drawPath(pe, paint(pale, pa, None, None, 1.0))
    rg = rng_for("s08blade7", seed)
    pencil_draw(c, xy - nrm * sgn * (wid * 0.5)[:, None], np.full(len(xy), 0.9), rg, INKV, 0.45, 0.35, 0.1)


ROWS7 = ((ROW_S, "#6e5c6c", 0.4), (ROW_C, "#584456", 0.3), (ROW_T, "#7c6c7c", 0.6), (ROW_A, "#6a5668", 0.5), (ROW_X, "#645062", 0.4),
         (ROW_B, "#5f4f62", 0.6))


def ryuk7_ruff(c):
    with layer(c, blur=0.75):
        for spec, col_ in FEATHERS7:
            f_ = P(spec, F4)
            c.drawPath(f_, paint(col_, 0.8, None, None, 2.4))
        n = 0
        for row, body, pa in ROWS7:
            for item in row:
                blade7(c, item[0], item[1], body, n, pa=pa)
                n += 1
        for spec, col_, a_ in EDGES7:
            soft_line(c, spec, col_, a=a_ * 0.7, blur=1.6)
        for i, spec in enumerate(STRANDS):
            pencil(c, spec, 1.9, "#33232f", a=0.8, w0=0.9, w1=0.2, peak=0.25, seed=("strand7", i), **K4)
        for i, spec in enumerate(WISPS):
            wisp(c, spec, i)


# ----------------------------------------------------------------------------- hair, raised arm, head
# soft streaks of the crest (454: 1392,80 = #403946, 1366,100 = #382f36, 1500,80 = #211a31, 1700,100 = #1a1c2f, 1450,60 = #261a32)
STREAKS7 = (
    ("1394,162,10 1386,130,11 1379,95,10 1375,60,8 1372,30,4", "#4a444e", 0.9), ("1401,160,10 1404,120,11 1410,80,9 1418,40,4", "#45404c", 0.85),
    ("1409,158,10 1425,110,11 1445,70,10 1470,40,8 1490,25,4", "#3a3548", 0.85), ("1382,162,7 1370,132,8 1361,102,4", "#3a3238", 0.85),
    ("1376,150,6 1362,128,6 1352,108,3", "#342c32", 0.75), ("1420,166,8 1440,146,9 1466,128,5", "#2e2a3c", 0.8),
    ("1578,112,9 1588,72,10 1604,40,5", "#2a2840", 0.85), ("1624,96,9 1640,60,10 1660,30,5", "#28284a", 0.8),
    ("1650,102,10 1700,72,11 1760,50,6", "#262846", 0.8), ("1700,122,9 1760,102,10 1800,95,5", "#20223a", 0.8),
    ("1520,100,9 1535,60,10 1556,28,5", "#261e36", 0.8), ("1397,158,7 1394,120,8 1393,80,7 1395,45,3", "#3e3a48", 0.7),
    ("1414,156,7 1432,118,8 1456,84,7 1480,58,3", "#322e44", 0.7), ("1600,120,8 1612,84,9 1628,50,4", "#24243c", 0.7),
    ("1560,118,8 1566,80,8 1578,44,4", "#221e36", 0.7), ("1670,112,9 1720,88,9 1780,72,5", "#22243e", 0.7),
    ("1480,150,7 1520,130,9 1570,122,6", "#201c34", 0.7), ("1500,172,7 1560,162,9 1630,152,8 1700,150,5", "#1e1c32", 0.7),
)
HEAD = ("1381,166 1390,158 1402,156 1416,160 1430,166 1442,176 1452,192 1458,210 1462,228 1461,246 1455,258 1446,266 "
        "1434,272 1422,274 1410,268 1400,259 1391,250 1384,244 1379,236 1380,226 1386,218 1387,206 1384,194 1380,180")
FORE = "1384,166 1392,161 1400,163 1403,172 1403,184 1400,192 1392,194 1385,190 1382,178"
TEMPLE = "1407,166 1416,163 1424,168 1426,180 1424,192 1416,196 1408,192 1406,178"
SIDE = "1403,197 1414,194 1424,198 1426,208 1420,215 1408,214 1402,208"
SOCKET = "1386,196 1394,193 1401,196 1402,206 1400,214 1393,217 1387,214 1385,205"
MOUTH = "1386,243 1394,246 1402,250 1410,256 1418,262 1426,266 1420,268 1410,264 1400,258 1391,251"
EARHOLE = "1438,221 1442,223 1444,231 1443,238 1439,241 1437,235 1436,228"
DROP = "1431,258! 1440,262 1446,272! 1445,286 1440,296! 1433,300! 1426,296 1422,286! 1423,272"
BEAD = "1490,286 1494,272 1503,263 1514,262 1521,270 1522,284 1516,296 1505,300 1495,297"


def ryuk7_head(c):
    with layer(c, blur=1.3):
        _hair7(c)
    with layer(c, blur=0.9):
        _head7(c)


def _hair7(c):
    # a dim violet bloom in the crest, then the soft streaks
    # (454: 1500,80 = #211a31, 1450,60 = #261a32, 1620,112 = #181628, 1700,100 = #1a1c2f; black only low between
    # head and arm: 1480,130 = #080716)
    wash(c, "1384,20 1440,6 1560,14 1700,36 1820,58 1830,112 1740,140 1640,128 1560,122 1480,118 1420,146 1392,150", "#1e1930",
         a=0.5, blur=14, **K4)
    wash(c, "1440,36 1500,26 1560,50 1556,110 1490,124 1446,104", "#281c36", a=0.6, blur=14, **K4)
    for spec, w, rim, a_ in SPIKES5:
        P_, C, E = K(spec, 440)
        c.drawPath(stroke_path((P_, C, E), D(w, 440) * 1.5, 0.9, 0.0, 0.15), paint(mix(rim, "#3a3a58", 0.3), min(1.0, a_ * 0.8), None, None, 2.6))
    for spec, col_, a_ in STREAKS7:
        soft_line(c, spec, mix(col_, "#50506c", 0.2), a=a_ * 0.85, blur=2.4)
    # the raised forearm (1540,236 = #423f4f) and the dim hand: three fingers and a thumb (1603,222 = #2c2c3d,
    # 1625,215 = #303042; the dark between them 1612,205 = #0d0a1c)
    soft_line(c, "1468,206,8 1492,222,14 1524,238,16 1558,249,16 1588,250,13", "#444256", a=0.85, blur=3.6)
    soft_line(c, "1474,206,3 1500,220,5 1532,235,5 1562,244,3", "#5a586e", a=0.45, blur=2.4)
    for x_, y_, r_ in ((1506, 222, 7), (1538, 246, 8), (1566, 240, 7)):          # lumps of fuzz on it
        fill(c, E4(x_, y_, r_, r_ * 0.7, 20), "#34344a", a=0.5, blur=3.0)
    fill(c, E4(1601, 248, 13, 9), "#30303f", a=0.85, blur=3.6)
    for spec, col_ in (("1590,246,8 1587,228,9 1584,210,6 1582,200,2", "#40425a"), ("1603,248,8 1606,226,9 1607,206,6 1607,196,2", "#464860"),
                       ("1615,246,8 1621,226,9 1625,210,6 1628,202,2", "#40425a"), ("1592,254,7 1582,251,6 1574,246,3", "#34344a")):
        soft_line(c, spec, col_, a=0.8, blur=1.9)


def _head7(c):
    # ---- the shoulder beside the head, the cord, the bead: one pale lump (454: 1498,275 = #897e89, 1505,285 = #645b6c,
    # 1488,282 = #7e717c; shoulder 400: 1600,200 = #503f4d)
    fill(c, P("1456,262 1470,254 1486,256 1492,268 1484,280 1466,282 1456,274", F4), "#4c3c4a", a=0.8, blur=3.2)
    L(c, "1478,287 1488,275 1499,264", 2.4, INKV, a=0.8, w0=0.5, w1=0.5, blur=0.8, **K4)
    bd = P(BEAD, F4)
    c.drawPath(bd, paint(INKV, 0.5, None, None, 1.2, style="stroke", w=2.2))
    c.drawPath(bd, paint(shader=lin(A(1493, 266, F4), A(1520, 298, F4), ["#807580", "#70636e", "#544758"]), blur=1.6))
    fill(c, E4(1500, 272, 4.0, 3.0, -30), "#9e949e", a=0.35, blur=2.0)
    fill(c, E4(1514, 290, 9.0, 7.0, -30), "#3e3446", a=0.55, blur=3.0)
    fill(c, E4(1503, 286, 2.0, 2.2), "#3a3040", a=0.8, blur=0.9)
    # ---- the head: a dark mass (1414,180 = #3b3943 is its lightest plain part; 1420,245 = #2f2831)
    hd = P(HEAD, F4)
    c.drawPath(hd, paint(shader=lin(A(1382, 200, F4), A(1460, 220, F4), ["#3e3b46", "#2a2732", "#201d28"], [0.0, 0.5, 1.0]), blur=2.0))
    with clip(c, hd):
        # forehead (454: 1392,180 = #534f58; 400: 1502,92 = #65606a), temple (1414,180 = #3b3943), the plane beside
        # the eye (1412,205 = #4d4d56), the dark band between forehead and temple
        fill(c, P(FORE, F4), "#56515c", a=0.95, blur=1.8)
        fill(c, E4(1392, 180, 5.5, 10.0), "#6a6570", a=0.55, blur=2.0)
        fill(c, P(TEMPLE, F4), "#4c4a56", a=0.9, blur=2.2)
        fill(c, P(SIDE, F4), "#55555f", a=0.85, blur=2.0)
        soft_line(c, "1404,160,3 1405,176,4 1404,192,3", INKB, a=0.7, blur=1.4)
        # jaw and chin planes (dim), the hollow under the cheekbone
        fill(c, P("1406,228 1418,226 1430,232 1436,244 1432,254 1420,250 1410,242", F4), "#3c3842", a=0.8, blur=2.0)
        fill(c, P("1418,230 1428,228 1436,236 1438,248 1432,252 1424,244", F4), "#565360", a=0.6, blur=1.8)
        fill(c, P("1392,252 1400,260 1410,266 1420,270 1414,274 1402,270 1392,262", F4), "#3a3339", a=0.8, blur=1.6)
        # the socket and the mouth
        fill(c, P(SOCKET, F4), "#1a1016", a=0.95, blur=1.2)
        fill(c, P(MOUTH, F4), "#0f0a10", a=0.92, blur=0.8)
        fill(c, E4(1391, 233, 3.0, 4.0), "#17121a", a=0.85, blur=1.0)
        # the cheekbone (1410,221 = #6e666c)
        fill(c, E4(1411, 221, 9.5, 7.0, -20), "#655d63", a=0.9, blur=2.2)
        fill(c, E4(1410, 220, 5.0, 3.6, -20), "#7c747a", a=0.5, blur=1.6)
    # the eye: a deep red upright oval that glows (400: 1502,122 = #66202d in a 3 px box; its core is lighter)
    ex, ey = A(1394, 205, F4)
    with glow_layer(c, 3.4, 0.6):
        fill(c, ellipse(ex, ey, 4.6, 8.6), "#8e1828")
    fill(c, ellipse(ex, ey, 3.5, 8.0, -4), "#74222f", blur=0.9)
    fill(c, ellipse(ex + 0.2, ey - 0.4, 2.3, 5.6, -4), "#b02c42", blur=0.8)
    fill(c, ellipse(ex + 0.3, ey - 1.6, 1.1, 2.6, -4), "#e06878", a=0.75, blur=0.6)
    # the snout: a thin pale angular line from the eye round the nose and back along the lip (1391,234 = #594f55)
    soft_line(c, "1392,217,3 1386,226,4 1382,234,5 1385,240,4.5 1392,243,4 1399,246,4 1405,251,3.5 1407,257,2.5", "#82787e", a=0.95, blur=1.0)
    # the grin: six small teeth under the lip line, four slanted fangs behind them (454: 1422,258 = #3d3a45; 400: 1540,190 = #3d3c48)
    for x_, y_ in ((1391, 246.5), (1395, 248.5), (1399, 250.5), (1403, 253), (1407, 255.5), (1411, 258)):
        fill(c, P("%g,%g! %g,%g! %g,%g!" % (x_ - 1.5, y_ - 0.6, x_ + 1.5, y_ + 0.6, x_ - 1.4, y_ + 5.0), F4), "#9a94a0", a=0.9, blur=0.5)
    for spec in ("1417,250,2 1415,257,3 1414,264,1.5", "1422,252,2 1420,259,3 1419,266,1.5", "1427,254,2 1425,261,3 1424,268,1.5",
                 "1432,255,2 1430,262,3 1430,268,1.5"):
        soft_line(c, spec, "#626072", a=0.85, blur=0.8)
    # the ear: the dim outer ear, the dark hole, the bright rim of the jaw round it (1446,245 = #94909d; 400: 1564,170 = #9791a5)
    soft_line(c, "1452,220,3 1459,232,5 1460,244,5 1455,256,3", "#4a4752", a=0.8, blur=2.0)
    fill(c, P(EARHOLE, F4), "#141019", a=0.95, blur=1.0)
    soft_line(c, "1440,214,8 1449,224,13 1453,236,15 1450,248,15 1442,257,13 1434,264,9", "#4a4752", a=0.85, blur=2.6)
    soft_line(c, "1441,217,4 1448,225,7 1451,236,8 1448,247,9 1441,255,9 1434,262,7", "#7c7888", a=0.9, blur=1.6)
    soft_line(c, "1450,236,3 1448,246,6 1442,253,5 1435,259,3", "#9692a0", a=0.7, blur=1.6)
    # the earring drop (400: 1556,215 = #7e7b8b)
    dr = P(DROP, F4)
    c.drawPath(dr, paint(INKB, 0.6, None, None, 1.0, style="stroke", w=2.0))
    c.drawPath(dr, paint(shader=lin(A(1425, 262, F4), A(1444, 298, F4), ["#9a96a6", "#7e7a8a", "#565262"]), blur=1.2))
    fill(c, E4(1431, 276, 3.6, 6.0), "#aaa6b6", a=0.4, blur=1.6)
    L(c, "1438,266 1436,280 1437,292", 1.6, INKB, a=0.5, blur=0.8, **K4)
    # a few soft pencil contours: brow, forehead front, jaw
    pencils(c, [("1385,194 1393,191 1401,194", 1.2, 0.6), ("1381,166 1380,180 1384,194", 1.0, 0.4),
                ("1408,268 1420,274 1434,272 1446,266", 1.0, 0.45), ("1379,236 1384,244 1391,250", 1.0, 0.5)], 1.1, INKB, **K4)
