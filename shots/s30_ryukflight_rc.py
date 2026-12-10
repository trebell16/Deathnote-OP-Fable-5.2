"""s30 view 2, part C (3196..3218): Ryuk seen from below and behind, a soft, out-of-focus dark figure against the towers: low head with a few hair spikes, two wings rising to the top corners, shaggy feather ruffs on the shoulders, arms. (wings high, head visible), B = 3205 (wide U, body close), C = 3217 (wings spread, ruffs and arms out). Every part has the same point count in all three keys so tween() can in-between them."""
import math

from dn import *
import numpy as np
import skia

INK = "#080a0b"                       # fringe() / ruff_spikes() below (also used by s30_ryukflight_up)
C_BODY = "#040507"                    # 3217 940,600 #020306 / 3205 930,700 #070809
C_HEAD = "#0c1017"                    # 3217 940,430
C_ROOT = "#0a0c0a"                    # wing near the body, 3217 600,300
C_TIP = "#0f1015"                     # wing toward the tips, 3217 1700,90
C_RIM = "#3a3f4c"                     # lit ridge lines (3197 950,449 reads #21252a through the blur)
C_LIT = "#615f6f"                     # lit feather tip, 3217 590,494
C_HALO = "#0d1230"
C_ROWTIP = "#26292c"                  # a trailing feather's lit end, 3205 1500,205
C_BAND = "#14181f"                    # the lighter band along a wing's leading edge, 3217 1352,200
C_ST_L = "#181c2a"
C_ST_D = "#020304"
B_HALO, B_TIP, B_NEAR, B_BODY, B_SPIKE = 14.0, 4.6, 3.2, 4.2, 2.2
SPK_W = 1.15                          # typed ruff / hair spikes are drawn this much wider (they sit under a blur)

# ---- part layout (same order and counts in every key)
# LW        wing band: 9 points up the leading (inner) edge from the root to the top, 1 top corner, 4 down the outer
#           blade to its tip, 2 up the notch, 2 to the second tip, 2 up its notch, 6 along the trailing edge = 26
# RW        the same with 5 points to the first tip and 5 along the trailing edge                          = 26
# TORSO 14 (3 across the shoulders, 4 down the right side, 2 bottom right, 1 bottom left, 4 up the left side),
# HEAD 8, LRUFF / RRUFF 10 (+ 10 typed spikes each), LARM / RARM 7 points with widths, HAIR 7 spikes,
# WSPK 8 loose wing feathers, LROW / RROW 7 trailing-edge feathers (root x,y,width, middle, tip),
# RIM 4 pale lines of 6 points with widths (+ alpha per key), LIT 5 pale feather tips (+ one alpha),
# HOLE 2 slits of sky inside the wings (3 points with widths; width 0 = closed)
KEY_A = {
    "LW": "880,472! 825,425 765,379 715,330 689,290 650,225 614,152 572,70 520,-60! 110,-60! "
          "170,20 250,80 300,130 322,160! 335,150 345,128! 352,170 362,205! 372,190 382,178! 430,290 500,372 "
          "570,432 640,490 720,540 820,560!",
    "RW": "1050,472! 1105,445 1155,395 1195,343 1240,275 1280,205 1312,150 1362,50 1445,-60! 1980,-60! "
          "1980,50 1918,71 1800,100 1729,157 1671,214! 1662,192 1655,172! 1607,243 1575,275! 1566,258 1558,245! "
          "1507,286 1450,336 1393,400 1300,480 1100,560!",
    "TORSO": "862,468! 962,452 1056,468! 1080,560 1064,680 1056,790 1078,880 1110,990 1150,1160! 805,1160! "
             "798,907 782,775 790,680 805,560",
    "HEAD": "895,470 900,410 925,368 975,345 1025,356 1052,398 1060,470 975,482",
    "LRUFF": "610,530 660,512 730,520 800,550 830,620 820,700 760,750 680,762 625,735 598,640",
    "RRUFF": "1040,520 1110,492 1200,488 1285,515 1300,570 1296,640 1262,680 1190,712 1110,716 1040,700",
    "LSPK": [("640,745 632,770 628,792", 12), ("672,758 668,782 662,802", 12), ("704,758 704,780 700,800", 11),
             ("736,748 740,770 740,790", 11), ("762,728 770,748 774,764", 10), ("620,715 606,736 598,754", 10),
             ("612,560 590,566 571,580", 10), ("610,600 592,614 575,635", 10), ("606,650 590,668 580,690", 10),
             ("618,528 606,514 598,507", 9)],
    "RSPK": [("1160,676 1158,700 1152,720", 11), ("1190,688 1192,712 1190,734", 11),
             ("1220,688 1226,710 1228,730", 11), ("1250,680 1260,700 1266,718", 10),
             ("1275,660 1288,680 1296,696", 10), ("1136,650 1128,672 1120,690", 10),
             ("1280,548 1294,560 1307,575", 9), ("1296,600 1312,610 1326,622", 9),
             ("1262,507 1275,492 1285,480", 9), ("1290,650 1304,668 1312,684", 9)],
    "LARM": "830,640,50 826,720,50 822,800,50 818,880,50 815,960,50 812,1040,50 810,1100,50",
    # the right arm hangs down-right as a broad feathered mass (edges read at 1271,525 .. 1416,998 and
    # 1153,725 .. 1353,1080)
    "RARM": "1205,560,150 1228,660,165 1250,740,165 1284,830,150 1325,920,135 1362,1010,120 1390,1100,110",
    "HAIR": [("905,404 896,392 890,382", 12), ("925,374 912,350 902,326", 18), ("950,354 948,340 947,328", 12),
             ("975,346 978,318 984,290", 18), ("1000,346 1006,334 1012,324", 12), ("1026,358 1042,336 1058,316", 16),
             ("1046,384 1058,376 1068,370", 11)],
    "WSPK": [("700,330 696,270 692,205", 14), ("716,345 716,310 714,280", 10), ("420,270 410,300 398,330", 12),
             ("1212,335 1220,300 1228,262", 14), ("1390,400 1384,450 1376,492", 14),
             ("1440,300 1425,350 1408,395", 12), ("1330,430 1322,470 1316,500", 10),
             ("1545,160 1560,120 1576,92", 8)],
    "RIM": ["862,466,2 885,459,6 907,453,9 930,450,10 950,448,10 962,448,9",
            "962,448,9 985,449,10 1005,451,9 1025,455,7 1040,460,4 1053,466,2",
            "644,494,1 676,510,3 708,526,4 742,543,4 776,560,3 807,575,1",
            "1290,494,1 1262,510,3 1232,526,3 1202,542,3 1172,558,3 1142,572,1"],
    "RIM_A": [0.9, 0.9, 0.6, 0.4],
    "LIT": [("571,580 602,560 634,544", 7), ("575,635 596,612 616,594", 7), ("598,507 622,515 648,525", 6),
            ("1262,507 1274,492 1285,480", 8), ("1271,553 1290,563 1307,575", 8)],
    "LIT_A": 0.9,
    "HOLE": ["1440,244,3 1500,170,24 1556,92,3", "326,150,2 342,186,10 354,222,2"],
    "LROW": ["200,10,50 250,70,34 300,150,0", "300,60,56 330,120,38 362,205,0", "380,120,60 410,200,40 440,290,0",
             "450,250,60 480,310,40 505,372,0", "530,340,56 556,390,36 578,436,0", "610,410,50 630,455,32 648,492,0",
             "690,470,44 710,510,28 726,540,0"],
    "RROW": ["1880,60,60 1850,95,40 1822,130,0", "1790,100,60 1752,150,40 1722,192,0",
             "1700,150,50 1665,215,32 1640,285,0", "1600,220,56 1575,262,36 1552,300,0",
             "1520,270,54 1492,318,34 1470,360,0", "1440,330,50 1412,385,32 1390,432,0",
             "1390,400,40 1372,452,26 1357,500,0"],
}

KEY_B = {
    "LW": "880,550! 850,539 800,500 752,455 715,390 682,300 646,180 606,60 566,-60! 215,-60! "
          "240,60 265,130 285,200 303,300! 322,120 330,50! 349,170 358,215! 392,160 398,130! 440,215 492,330 "
          "540,405 606,496 690,560 800,600!",
    "RW": "1000,552! 1048,528 1080,498 1112,445 1160,385 1218,305 1258,220 1285,60 1345,-60! 1680,-60! "
          "1668,40 1650,80 1625,120 1600,150 1592,250! 1566,252 1553,146! 1530,196 1494,216! 1500,190 1508,168! "
          "1470,225 1400,330 1335,425 1170,600 1000,600!",
    "TORSO": "867,548! 930,542 997,554! 1022,600 1038,695 1045,782 1071,869 1125,950 1215,1160! 776,1160! "
             "780,890 776,765 771,678 767,575",
    "HEAD": "871,546 874,510 892,486 940,478 986,484 1004,508 1010,546 940,556",
    "LRUFF": "780,560 810,552 850,560 880,580 890,620 880,660 850,680 810,680 785,660 772,610",
    # right: the dark mass under the wing (1019..1263, 556..817) with three feather ends hanging at its bottom
    "RRUFF": "1040,575 1100,558 1170,562 1232,592 1262,650 1258,725 1232,790 1165,815 1090,800 1036,765",
    "LSPK": [("800,610 796,622 792,634", 8)] * 10,
    "RSPK": [("1186,796 1192,832 1195,864", 17), ("1204,800 1208,830 1209,856", 15),
             ("1222,796 1226,822 1225,846", 15), ("1150,802 1154,836 1152,866", 15),
             ("1120,800 1118,822 1112,842", 12), ("1090,790 1084,808 1076,824", 11),
             ("1250,700 1262,712 1272,726", 8), ("1252,740 1262,756 1268,772", 8),
             ("1240,640 1254,640 1266,644", 7), ("1235,780 1244,796 1250,812", 8)],
    "LARM": "830,640,50 826,720,50 822,800,50 818,880,50 815,960,50 812,1040,50 810,1100,50",
    # the long blade to the lower right (upper edge 1245,782 .. 1515,1026, lower edge 1210,834 .. 1506,1021)
    "RARM": "1120,700,80 1190,772,76 1270,802,70 1340,806,72 1400,842,68 1452,912,50 1515,1026,3",
    "HAIR": [("884,516 880,500 878,486", 12), ("900,510 904,484 908,462", 16), ("922,506 925,462 927,420", 20),
             ("948,508 950,486 952,466", 14), ("964,506 966,480 967,456", 16), ("984,508 992,484 1000,460", 16),
             ("1000,516 1006,500 1010,486", 12)],
    "WSPK": [("690,318 688,290 689,258", 12), ("703,330 704,290 706,244", 14), ("530,360 550,420 567,477", 14),
             ("1180,372 1184,300 1190,213", 16), ("1340,380 1336,410 1330,432", 12),
             ("1300,430 1290,455 1278,474", 11), ("1250,400 1240,440 1236,470", 10),
             ("1480,225 1495,195 1508,168", 8)],
    # the ridge at the bottom of the U (the rim down both leading edges is drawn for every key in draw_key)
    "RIM": ["867,546,3 885,543,6 900,541,7 915,540,7 925,540,7 930,541,7",
            "930,541,7 945,543,7 960,546,7 975,549,6 987,552,4 997,555,2",
            "640,470,1 670,500,2 700,520,2 730,540,2 760,556,2 790,570,1",
            "1176,534,1 1168,545,2 1160,556,3 1150,568,3 1142,580,2 1132,591,1"],
    "RIM_A": [0.7, 0.7, 0.0, 0.5],
    "LIT": [("690,560 712,548 734,540", 6), ("692,600 708,586 722,574", 6), ("706,520 724,524 744,530", 6),
            ("1270,500 1280,488 1290,478", 6), ("1276,540 1292,548 1306,558", 6)],
    "LIT_A": 0.0,
    "HOLE": ["1470,230,0 1500,180,0 1530,130,0", "350,160,0 356,190,0 362,220,0"],
    "LROW": ["262,20,50 280,140,36 290,255,0", "330,40,60 345,130,40 356,215,0", "400,60,70 420,140,44 445,215,0",
             "470,200,60 500,270,40 525,345,0", "520,330,56 545,395,36 566,466,0", "575,420,50 602,462,32 626,502,0",
             "625,470,44 640,498,28 652,522,0"],
    "RROW": ["1600,40,70 1570,110,44 1535,175,0", "1540,110,60 1505,170,40 1472,240,0",
             "1480,200,56 1450,255,36 1425,310,0", "1425,280,54 1400,330,34 1378,372,0",
             "1375,340,52 1350,395,34 1330,445,0", "1310,410,50 1280,460,32 1255,505,0",
             "1240,470,46 1205,520,30 1165,565,0"],
}

KEY_C = {
    "LW": "850,472! 792,442 732,392 682,332 642,272 602,200 572,130 528,20 505,-60! 100,-60! "
          "140,30 180,100 227,220 275,365! 268,233 263,37! 300,100 350,220! 350,178 356,172! 380,193 420,247 "
          "460,313 500,380 567,480 760,600!",
    "RW": "1020,472! 1080,446 1140,395 1195,348 1245,298 1290,222 1326,130 1375,58 1580,-60! 1980,-60! "
          "1980,40 1888,112 1838,144 1775,169 1700,225! 1650,236 1600,244! 1520,300 1434,420! 1455,360 1462,337! "
          "1412,375 1362,406 1325,437 1200,515 1090,560!",
    "TORSO": "842,470! 926,462 1012,470! 1050,560 1052,670 1066,770 1103,822 1170,940 1250,1160! 780,1160! "
             "742,905 714,820 742,700 800,570",
    "HEAD": "838,466 842,432 866,410 925,398 985,404 1010,430 1014,466 926,480",
    "LRUFF": "590,486 640,478 720,500 800,540 815,610 800,668 740,686 660,690 598,668 560,580",
    "RRUFF": "1040,530 1110,500 1200,494 1280,515 1300,565 1296,625 1262,672 1190,690 1118,660 1036,640",
    "LSPK": [("622,676 614,722 606,764", 16), ("650,682 644,706 636,728", 13), ("668,684 662,716 656,746", 14),
             ("686,686 680,722 674,756", 16), ("708,682 700,708 692,730", 13), ("734,664 724,690 714,712", 12),
             ("580,500 566,494 552,492", 9), ("572,530 558,532 546,538", 9), ("566,560 552,568 542,580", 9),
             ("600,484 590,470 584,458", 8)],
    "RSPK": [("1176,676 1180,714 1182,752", 16), ("1200,684 1210,708 1218,730", 13),
             ("1224,682 1240,720 1254,756", 16), ("1250,672 1262,702 1270,730", 13),
             ("1270,650 1286,668 1296,684", 9), ("1148,660 1146,690 1140,712", 10),
             ("1294,552 1308,564 1320,578", 9), ("1290,572 1306,594 1320,618", 10),
             ("1296,520 1312,508 1326,500", 8), ("1164,668 1178,688 1192,706", 9)],
    "LARM": "604,668,84 548,690,80 489,713,78 448,755,78 410,815,78 372,900,80 322,1090,96",
    "RARM": "1280,622,84 1330,646,82 1375,668,80 1415,700,76 1445,745,66 1465,800,48 1478,860,10",
    "HAIR": [("852,425 848,400 847,380", 14), ("866,415 859,388 855,363", 18), ("903,404 910,378 917,355", 18),
             ("930,402 932,390 934,380", 14), ("960,406 961,394 960,382", 12), ("985,404 990,396 994,389", 14),
             ("1004,420 1012,410 1020,402", 12)],
    "WSPK": [("650,300 648,268 650,240", 10), ("668,320 664,295 662,272", 9), ("345,210 365,270 388,330", 12),
             ("1190,350 1204,290 1220,222", 14), ("1445,335 1460,380 1470,412", 12),
             ("1380,385 1392,420 1400,446", 10), ("1175,318 1172,296 1172,278", 8),
             ("1500,290 1490,330 1478,362", 9)],
    "RIM": ["838,462,2 860,457,5 885,455,6 905,454,6 918,454,6 926,454,5",
            "926,454,5 945,454,6 965,454,6 985,455,6 1000,456,4 1012,460,2",
            "576,466,1 610,484,3 645,502,4 680,520,4 712,537,3 744,554,1",
            "1277,462,1 1245,482,3 1212,502,4 1180,521,4 1147,540,3 1114,560,1"],
    "RIM_A": [0.4, 0.4, 0.6, 0.6],
    "LIT": [("560,506 578,499 596,492", 7), ("564,538 572,532 580,526", 6), ("556,574 568,560 580,548", 6),
            ("1300,506 1318,470 1336,438", 8), ("1164,670 1178,688 1192,706", 6)],
    "LIT_A": 0.9,
    "HOLE": ["1560,250,0 1580,200,0 1600,150,0", "330,150,0 340,180,0 348,210,0"],
    "LROW": ["190,20,36 240,190,28 272,361,0", "255,40,30 265,130,22 268,222,0", "330,90,60 345,150,40 362,200,0",
             "390,190,60 420,250,40 452,310,0", "470,310,56 498,372,36 528,428,0", "530,400,50 548,440,32 566,476,0",
             "560,440,44 568,468,28 574,492,0"],
    "RROW": ["1840,120,50 1800,150,30 1770,185,0", "1750,170,44 1720,196,28 1696,224,0",
             "1640,230,22 1596,330,16 1558,440,0", "1500,280,40 1480,312,26 1462,340,0",
             "1450,330,44 1440,378,28 1434,420,0", "1400,370,40 1378,402,26 1360,428,0",
             "1340,420,40 1326,452,26 1312,480,0"],
}

SHAPES = ("LW", "RW", "TORSO", "HEAD", "LRUFF", "RRUFF")
BODY_SHAPES = ("TORSO", "HEAD", "LRUFF", "RRUFF")
SPIKES = ("LSPK", "RSPK", "HAIR", "WSPK", "LIT")
ROWS = ("LROW", "RROW", "RIM", "HOLE")


def _check():
    for k in SHAPES + ("LARM", "RARM"):
        n = [len(pts(K[k])[0]) for K in (KEY_A, KEY_B, KEY_C)]
        assert n[0] == n[1] == n[2], (k, n)
    for k in SPIKES + ROWS:
        n = [len(K[k]) for K in (KEY_A, KEY_B, KEY_C)]
        assert n[0] == n[1] == n[2], (k, n)


_check()


def mix_key(A, B, t):
    """in-between of two keys (t = 0 -> A, 1 -> B)"""
    if t <= 0.0:
        return A
    if t >= 1.0:
        return B
    out = {}
    for k in SHAPES + ("LARM", "RARM"):
        out[k] = tween(A[k], B[k], t)
    for k in SPIKES:
        out[k] = [(tween(a[0], b[0], t), a[1] + (b[1] - a[1]) * t) for a, b in zip(A[k], B[k])]
    for k in ROWS:
        out[k] = [tween(a, b, t) for a, b in zip(A[k], B[k])]
    out["RIM_A"] = [a + (b - a) * t for a, b in zip(A["RIM_A"], B["RIM_A"])]
    out["LIT_A"] = A["LIT_A"] + (B["LIT_A"] - A["LIT_A"]) * t
    return out


def _P(spec):
    return pts(spec)[0]


def fringe(c, P, i0, i1, n, L, ang, seed, w=0.3, inward=6.0, spread=26.0):
    """Feather tips along the smooth curve through P[i0..i1]: n tips of length about L that lean `ang` degrees
    off the direction of travel (positive = clockwise on screen).  Seeded, so the same tips ride along while the
    edge is in-betweened."""
    seg = P[i0:i1 + 1]
    xy, _ = sample_spline((seg, np.zeros(len(seg), bool), None), closed=False, step=5.0)
    m = len(xy)
    if m < 3:
        return
    r = rng_for("fringe", seed)
    for k in range(n):
        t = (k + 0.15 + 0.7 * r.rand()) / n
        j = min(m - 2, max(1, int(t * (m - 1))))
        dx, dy = xy[j + 1] - xy[j - 1]
        a0 = math.atan2(dy, dx)
        a = a0 + math.radians(ang + (r.rand() - 0.5) * spread)
        Lk = L * (0.55 + 0.9 * r.rand())
        bx = xy[j][0] - math.cos(a) * inward
        by = xy[j][1] - math.sin(a) * inward
        tx, ty = bx + math.cos(a) * Lk, by + math.sin(a) * Lk
        bend = (r.rand() - 0.5) * 0.24 * Lk
        mx = (bx + tx) / 2 - math.sin(a) * bend
        my = (by + ty) / 2 + math.cos(a) * bend
        taper(c, [(bx, by), (mx, my), (tx, ty)], max(5.0, Lk * w), INK, w0=1.0, w1=0.0, peak=0.0)


def ruff_spikes(c, P, n, L, seed, a0=0.0, a1=360.0):
    """a shaggy feather ruff: wide-based spikes of uneven length radiating from the blob P between the compass
    angles a0..a1 (they start well inside the blob, so its round outline disappears)"""
    if L < 2.0:
        return
    cx, cy = P.mean(axis=0)
    rr = np.hypot(P[:, 0] - cx, P[:, 1] - cy).mean()
    r = rng_for("ruff", seed)
    for k in range(n):
        a = math.radians(a0 + (a1 - a0) * (k + 0.1 + 0.8 * r.rand()) / n)
        Lk = L * (0.35 + 1.0 * r.rand())
        r0 = rr * (0.45 + 0.3 * r.rand())
        bx, by = cx + math.cos(a) * r0, cy + math.sin(a) * r0
        r1 = rr * (0.86 + 0.1 * r.rand()) + Lk
        a2 = a + math.radians((r.rand() - 0.5) * 30.0)
        tx, ty = cx + math.cos(a2) * r1, cy + math.sin(a2) * r1
        sw = (r.rand() - 0.5) * 0.25 * Lk
        mx, my = (bx + tx) / 2 - math.sin(a) * sw, (by + ty) / 2 + math.cos(a) * sw
        taper(c, [(bx, by), (mx, my), (tx, ty)], 20.0 + 16.0 * r.rand(), INK, w0=1.0, w1=0.0, peak=0.0)


# ---- wing texture: seeded streaks inside the typed bands
# outline indices of the trailing edge from the root out to the top corner (tips and blades left out)
_TRAIL = {"LW": (25, 24, 23, 22, 21, 20, 19, 15, 9), "RW": (25, 24, 23, 22, 21, 20, 16, 13, 12, 11, 10, 9)}
N_STREAK = 30          # per wing
ST_BACK = 0.22         # how far a streak runs back toward the root on its way to the trailing edge (share of length)


def _along(Q, n):
    """n points evenly spaced along the smooth curve through Q"""
    xy, _ = sample_spline((Q, np.zeros(len(Q), bool), None), closed=False, step=8.0)
    seg = np.hypot(*np.diff(xy, axis=0).T)
    s = np.concatenate([[0.0], np.cumsum(seg)])
    s /= s[-1] + 1e-9
    t = np.linspace(0.0, 1.0, n)
    return np.stack([np.interp(t, s, xy[:, 0]), np.interp(t, s, xy[:, 1])], 1)


def _at(G, u):
    u = min(max(u, 0.0), 1.0) * (len(G) - 1)
    i = min(int(u), len(G) - 2)
    return G[i] + (G[i + 1] - G[i]) * (u - i)


def _streaks(c, K, k):
    """Streaks of the feather vanes inside wing band k: each runs from near the leading edge back and down to the
    trailing edge.  The positions are shares of the band's own length and width, so the same streaks ride along
    while the band is in-betweened."""
    P = _P(K[k])
    lead = _along(P[0:9], 40)
    trail = _along(P[list(_TRAIL[k])], 40)
    r = rng_for("streak", k)
    with clip(c, path(K[k])):
        for i in range(N_STREAK):
            u = 0.06 + 0.9 * (i + r.rand()) / N_STREAK
            v0 = 0.04 + 0.3 * r.rand()
            v1 = 0.7 + 0.4 * r.rand()
            ub = u - ST_BACK * (0.7 + 0.6 * r.rand())
            a = _at(lead, u) * (1 - v0) + _at(trail, u) * v0
            um = (u + ub) / 2
            vm = (v0 + v1) / 2 + 0.06
            m = _at(lead, um) * (1 - vm) + _at(trail, um) * vm
            b = _at(lead, ub) * (1 - v1) + _at(trail, ub) * v1
            w = 7.0 + 15.0 * r.rand()
            light = r.rand() < 0.6
            taper(c, [tuple(a), tuple(m), tuple(b)], w, C_ST_L if light else C_ST_D,
                  a=(0.16 + 0.2 * r.rand()) if light else (0.25 + 0.25 * r.rand()), w0=0.2, w1=0.5, peak=0.45)
        # the lighter band along the leading edge (a soft stroke on the edge, half of it inside the band)
        stroke(c, P[0:9], C_BAND, 76.0, a=0.95, blur=13.0)


def _wings(c, K, tone=None, tex=True):
    """the two wings: bands, trailing feather rows, streaks, minus the slits of sky"""
    sh = None if tone else rad((950, 520), 1000, [C_ROOT, C_ROOT, C_TIP], [0.0, 0.3, 1.0])
    colr = tone or "#000"
    for k in ("LW", "RW"):
        fill(c, path(K[k]), colr, shader=sh)
    for k in ("LROW", "RROW"):                               # the typed trailing-edge feathers: lit toward the tip
        for sp in K[k]:
            if tone:
                taper(c, sp, color=colr)
            else:
                R = _P(sp)
                taper(c, sp, color="#000", shader=lin(tuple(R[0]), tuple(R[-1]), [C_ROOT, C_ROOT, C_ROWTIP],
                                                      [0.0, 0.35, 1.0]))
    if tex:
        _streaks(c, K, "LW")
        _streaks(c, K, "RW")
    for sp in K["HOLE"]:
        if pts(sp)[2].max() > 0.6:
            taper(c, sp, color="#000", blend="dstout")


def _body(c, K):
    for k in ("TORSO", "LRUFF", "RRUFF"):
        fill(c, path(K[k]), C_BODY)
    for k in ("LARM", "RARM"):
        taper(c, K[k], color=C_BODY)


def _spikes(c, K):
    for k in ("LSPK", "RSPK"):
        for sp, w in K[k]:
            taper(c, sp, w * SPK_W, C_BODY, w0=1.0, w1=0.0, peak=0.0)
    for sp, w in K["HAIR"]:
        taper(c, sp, w * SPK_W, C_HEAD, w0=1.0, w1=0.0, peak=0.0)
    for sp, w in K["WSPK"]:                                  # the loose feathers standing off the wings
        taper(c, sp, w * 1.2, C_TIP, w0=1.0, w1=0.0, peak=0.0)


def _head(c, K):
    fill(c, path(K["HEAD"]), "#000", shader=lin((0, 380), (0, 560), [C_HEAD, C_BODY]))


def _record(fn):
    """record drawing commands once, to replay them in several layers"""
    rec = skia.PictureRecorder()
    fn(rec.beginRecording(skia.Rect.MakeLTRB(-400.0, -500.0, 2400.0, 1700.0)))
    return rec.finishRecordingAsPicture()


def draw_key(c, K, soft=1.0):
    """paint one key (or in-between) of the figure; soft scales every blur"""
    wings = _record(lambda cv: _wings(cv, K))
    # 1. the out-of-focus fringe: a wide dark-blue halo of the wings
    with layer(c, blur=B_HALO * soft, a=0.5, cf=skia.ColorFilters.Blend(col(C_HALO), skia.BlendMode.kSrcIn)):
        c.drawPicture(wings)
    # 2. the wings at the tips' softness
    with layer(c, blur=B_TIP * soft):
        c.drawPicture(wings)
    # 3. the same, less soft, faded out toward the tips
    with layer(c):
        with layer(c, blur=B_NEAR * soft):
            c.drawPicture(wings)
        fill(c, rect(-300, -400, 2520, 1900), "#000", blend="dstin",
             shader=rad((950, 560), 760, ["#000000ff", "#000000ff", "#00000000"], [0.0, 0.42, 1.0]))
    # 4. head and body, nearer to focus than the wing tips; the typed spikes are crisper than the masses
    with layer(c, blur=B_BODY * soft):
        _head(c, K)
        _body(c, K)
    # 5. the crisper things in one layer: spikes, then the lights (the rim down both leading edges, ridge / pad
    #    lines and the few lit feather tips)
    with layer(c, blur=B_SPIKE * soft):
        _spikes(c, K)
        for k in ("LW", "RW"):
            taper(c, _P(K[k])[0:9], 5.0, C_RIM, a=0.55, w0=1.0, w1=0.2, peak=0.15)
        for sp, a in zip(K["RIM"], K["RIM_A"]):
            if a > 0.02:
                taper(c, sp, color=C_RIM, a=a)
        if K["LIT_A"] > 0.02:
            for sp, w in K["LIT"]:
                taper(c, sp, w, C_LIT, a=K["LIT_A"] * 0.8, w0=0.5, w1=0.0, peak=0.3)


POSE_T = Track([(3196, 0.0), (3198.6, 0.0), (3201.0, 1.0, "io"), (3210.4, 1.0), (3214.0, 2.0, "io"), (3218, 2.0)])
# drift of the whole figure on screen (dx, dy) relative to its key frame
DRIFT = Track([(3196, (0, -8)), (3197, (0, 0)), (3198, (0, 10)), (3201, (0, -33)), (3205, (0, 0)), (3209, (0, 30)),
               (3210, (0, 36)), (3214, (0, 6)), (3217, (0, 0)), (3218, (0, 0))])
# the figure is softer right after the whip (held over drawing A, so its three frames share one image)
SOFT_T = Track([(3196, 1.3), (3198.6, 1.3), (3201, 1.0), (3218, 1.0)])


# The soft layers are costly at 1080p (each full-frame blur ~0.4 s), so the figure is painted into its own image:
# at half the output resolution when the output is large (everything in it is blurred by 2 px or more), and
# cached per key drawing, because 18 of the 23 frames are holds that only drift.
FIG_BOX = (-40.0, -100.0, 2000.0, 1280.0)       # art area of that image (the frame + room for DRIFT)


def _fig_image(ctx, K, soft, key=None):
    x0, y0, w, h = FIG_BOX

    def fn(cv):
        cv.translate(-x0, -y0)
        draw_key(cv, K, soft=soft)

    res = 0.5 if ctx.scale > 0.75 else 1.0
    if key is not None:
        return ctx.cache(key, w, h, fn, res=res)[0]
    ppa = ctx.scale * res
    sf = new_surface(max(1, math.ceil(w * ppa)), max(1, math.ceil(h * ppa)))
    cv = sf.getCanvas()
    cv.clear(0)
    cv.scale(ppa, ppa)
    fn(cv)
    return sf.makeImageSnapshot()


def draw_ryuk_c(c, f, ctx=None):
    t = POSE_T(f)
    if t <= 1.0:
        K = mix_key(KEY_A, KEY_B, t)
    else:
        K = mix_key(KEY_B, KEY_C, t - 1.0)
    d = DRIFT(f)
    soft = round(float(SOFT_T(f)), 2)
    if ctx is None:
        with xf(c, float(d[0]), float(d[1])):
            draw_key(c, K, soft=soft)
        return
    held = abs(t - round(t)) < 1e-6
    img = _fig_image(ctx, K, soft, key=("s30c_fig", int(round(t)), soft) if held else None)
    draw_image(c, img, FIG_BOX[0] + float(d[0]), FIG_BOX[1] + float(d[1]), FIG_BOX[2], FIG_BOX[3])
