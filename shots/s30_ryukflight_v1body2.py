"""arm, the window between arm and rear leg ('the arch'), the sky notch at the right edge, the hand on the knee and the barbed chain under the belly. S30_BODY2=0 switches back to s30_ryukflight_k.draw_body. WHY. a floating arc of black dots where the chain was'. #070d11 against the old film's #19201d / #20292e / #0f1419), what was wrong is the SHAPE and that it never (new drawing on frames ending in 3 and 8, the two frames before each are morphs): 3163..67  the window is a small egg, x 1262..1540, top y 606, with a wedge of sky low at the left (tip sliver of sky at the right edge (1717..1761 x 292..400) 3168..72  window x 1108..1550, top y 624, a dark feather hanging into it at x 1352; big notch at the right with a long feather across it (y 272..372 at the frame edge) 3178..82  window x 1161..1604, top y 640, angular corners (1178,691) / (1521,667); notch with three feather tips 3188..92  window x 1020..1468, top y 653; sky reaches the top right corner; the far HAND hangs over the knee 3193      window x 965..1318, top y 668; the body ends at x ~1500 at the top HOW. The silhouette of frame f = (the old K outline: BACK - HOLE, ARM; it still supplies the top-left ridge old window and notch, MINUS two typed sky windows ARCH and NOTCH. The windows, the chain, the hand and three feather tufts are typed per drawing (KEYS: 65 = frame 3165, 70, 80, 90, 93; equal point counts) and held on the 3183..87 are the half-way in-betweens of their neighbours (read as such on strips, not typed). PAINT (inside the silhouette): a dark gradient, a green-dark wing tone, the typed lit strokes of each drawing (FLOW: the wing's leading band, the 'V' above the window, the lit contours down the leg, a broad soft tone on the back; arm's left edge = CORE and its right edge = the window's left side) with elbow / wrist folds, a lit rim inside the leg's front edge, the hand as five pale strokes, the tufts, pale rims on the notch's feather tips, then the chain: shows none. (The first version's fan of generated strokes, _fan / fan_at, read as stripes; it is no longer called.) SWITCH: S30_BODY2=0 also restores the old opening body, the old 3161 mixture / handover on 3162, the old flare and drops the collar-over-neck cover; the background has its own switch (S30_BG2 in s30_ryukflight_v1bg2). hand #313538 average, chain against the sky #1b1c45). Second half of this file: THE OPENING'S BODY (3158..3161), typed on 3159 (see OPENING below)."""
import math
import os

from dn import *
import numpy as np
import skia

from . import s30_ryukflight_k as kk

ON = os.environ.get("S30_BODY2", "1") != "0"

KEYS = {
    65: {
        "FLOW": ["1155,67,3 1139,167,10 1167,333,12 1178,444,4", "1389,533,3 1456,600,9 1522,667,4",
                 "1522,667,3 1556,778,10 1544,889,10 1539,967,3", "1567,711,3 1580,780,10 1589,844,10 1611,1000,4",
                 "1230,170,20 1330,200,60 1420,260,60 1480,340,20", "1722,110,4 1714,180,14 1711,244,14 1728,300,4",
                 "1300,60,2 1400,220,9 1470,400,9 1500,560,2", "1480,50,2 1600,230,9 1680,430,9 1720,640,2"],
        "ARCH": "1262,740 1287,650 1330,610 1380,606 1440,640 1475,690 1503,745 1525,800 1539,850 1540,895 "
                "1528,932! 1505,990 1460,1030! 1400,1100! 1080,1100! 1088,972! 1168,958! 1150,792! 1258,932! 1265,850",
        "NOTCH": "1762,292 1752,290 1740,290 1722,292! 1730,300 1726,310 1734,320 1730,330 1740,345 1738,360 "
                 "1745,375 1750,390 1756,402! 1760,385 1762,360 1764,330 1764,305",
        "CORE": "1000,700 1090,330 1012,60 1000,-40 1960,-40 1960,1120 1040,1120 1010,900",
        "CHAIN": "1150,792 1178,828 1205,862 1232,900 1258,932 1300,946 1352,962 1410,980 1470,982 1532,958",
        "BRANCH": "1258,932 1264,950 1268,968 1270,985",
        "HAND": ["1530,872 1540,866 1552,872", "1530,872 1528,910 1536,955", "1542,880 1540,915 1546,950",
                 "1552,872 1556,910 1552,950", "1536,955 1544,966 1552,960"],
        "TUFT": ["1300,640,10 1296,668,6 1290,690,0", "1440,640,8 1448,662,5 1452,680,0",
                 "1700,560,8 1712,548,5 1722,540,0"],
        "A": (0.8, 0.45),              # alphas: chain, hand
    },
    70: {
        "FLOW": ["1172,133,3 1167,244,10 1178,356,12 1186,420,4", "1422,517,3 1489,556,9 1544,594,4",
                 "1578,622,3 1611,722,10 1633,844,10 1640,930,3", "1667,733,3 1690,810,10 1711,889,10 1744,1056,4",
                 "1220,220,60 1400,200,150 1560,190,150 1720,210,60", "1167,367,4 1344,333,12 1522,300,12 1700,278,4",
                 "1300,180,2 1450,200,9 1600,210,9 1750,240,2", "1260,420,2 1400,440,9 1520,430,9 1640,400,2"],
        "ARCH": "1150,668! 1230,654 1335,624 1420,630 1492,705 1525,750 1543,800 1550,855 1548,910 1540,965 "
                "1535,1020 1540,1100! 1340,1100 1124,1100! 1118,1040 1112,985 1108,930 1112,870 1124,800 1138,725",
        "NOTCH": "1960,170! 1850,192 1790,228 1700,268! 1960,300! 1960,338! 1850,365 1742,392! 1752,408 1762,422 "
                 "1790,450 1812,474 1840,510 1860,550 1880,590 1900,640 1960,760!",
        "CORE": "944,667 1150,420 1300,150 1700,100 1960,100 1960,1120 1008,1120 983,889",
        "CHAIN": "1196,1034 1214,1000 1234,977 1260,957 1290,945 1332,942 1376,948 1418,964 1450,980 1482,990",
        "BRANCH": "1290,950 1312,985 1330,1015 1342,1040",
        "HAND": ["1568,838 1586,826 1604,838", "1568,838 1560,900 1566,970", "1586,850 1580,910 1584,975",
                 "1604,838 1612,900 1606,975", "1566,970 1582,996 1600,990"],
        "TUFT": ["1352,622,16 1353,675,10 1354,722,0", "1470,668,8 1476,690,5 1480,706,0",
                 "1800,214,7 1836,213,4 1868,212,0"],
        "A": (1.0, 0.6),
    },
    80: {
        "FLOW": ["1250,192,3 1272,240,12 1292,275,20 1317,333,6", "1475,500,3 1517,525,10 1558,550,4",
                 "1598,575,6 1608,633,30 1634,700,30 1656,752,8", "1650,750,6 1700,833,24 1733,1000,20 1740,1060,8",
                 "1290,120,10 1380,170,50 1480,200,50 1600,190,10", "1242,467,4 1256,500,14 1267,533,14 1279,567,4",
                 "1340,230,2 1460,300,9 1560,350,9 1660,360,2", "1420,60,2 1560,90,9 1680,120,9 1780,170,2"],
        "ARCH": "1178,691! 1235,662 1330,646 1433,640 1521,667! 1558,708 1583,750 1600,800 1604,852 1596,905 "
                "1588,985 1590,1100! 1400,1100 1222,1100! 1205,1040 1190,1000 1172,930 1162,850 1161,790 1166,735",
        "NOTCH": "1960,172! 1837,206 1775,199! 1716,212! 1775,246! 1687,250! 1759,266! 1700,286! 1769,306! "
                 "1715,306! 1778,364 1820,430 1850,485 1869,527 1905,600 1940,660 1960,700!",
        "CORE": "985,650 1150,420 1300,150 1700,100 1960,100 1960,1120 972,1120 990,880",
        "CHAIN": "1262,1065 1287,1000 1318,966 1352,938 1392,929 1432,936 1466,958 1500,985 1540,999 1586,962",
        "BRANCH": "1287,1000 1280,1015 1272,1030 1266,1045",
        "HAND": ["1632,808 1646,812 1656,822", "1640,810 1620,850 1606,905", "1644,840 1634,890 1626,940",
                 "1654,860 1650,915 1660,966", "1612,880 1604,905 1602,935"],
        "TUFT": ["1300,648,3 1298,655,2 1296,660,0", "1540,690,7 1550,708,4 1556,722,0",
                 "1838,470,10 1844,452,6 1847,438,0"],
        "A": (1.0, 0.8),
    },
    90: {
        "FLOW": ["1206,244,3 1220,290,12 1233,333,16 1244,378,5", "1389,478,3 1456,522,12 1522,556,4",
                 "1544,578,3 1560,610,14 1578,644,16 1611,711,6", "1622,622,4 1667,722,16 1678,822,16 1700,944,6",
                 "1260,150,10 1340,120,46 1440,150,46 1540,230,10", "1178,490,3 1184,512,8 1190,533,8 1200,570,3",
                 "1290,200,2 1380,280,9 1460,330,9 1540,340,2", "1330,70,2 1440,90,9 1530,130,9 1590,180,2"],
        "ARCH": "1134,664! 1190,677 1262,668 1326,653 1392,680 1432,724 1448,765 1460,808 1468,852 1462,910 "
                "1456,985 1450,1100! 1230,1100 1020,1100! 1030,1040 1040,985 1050,935 1058,850 1094,775 1102,700",
        "NOTCH": "1960,-40! 1650,-40! 1733,56! 1587,145! 1687,191! 1610,215! 1678,264! 1600,280! 1660,314! "
                 "1592,325! 1596,364 1651,427 1715,473 1778,555 1805,636 1869,727 1960,820!",
        "CORE": "933,711 1100,420 1300,150 1700,100 1960,100 1960,1120 908,1120 925,880",
        "CHAIN": "1150,1080 1180,1040 1215,1010 1250,990 1290,978 1330,972 1370,970 1410,968 1440,966 1466,962",
        "BRANCH": "1215,1010 1212,1025 1208,1040 1205,1052",
        "HAND": ["1528,822 1545,828 1560,838", "1528,822 1505,860 1488,928", "1535,850 1520,905 1512,960",
                 "1550,860 1545,920 1548,975", "1490,872 1470,900 1458,936"],
        "TUFT": ["1240,672,8 1238,686,5 1236,700,0", "1420,700,8 1428,722,5 1432,740,0",
                 "1752,492,12 1760,478,7 1766,466,0"],
        "A": (0.0, 1.0),
    },
    93: {
        "FLOW": ["1133,267,3 1124,320,12 1122,367,16 1139,467,5", "1333,467,3 1400,522,12 1478,567,4",
                 "1533,567,3 1556,620,14 1578,667,16 1611,778,6", "1611,778,4 1640,840,14 1656,889,14 1678,978,6",
                 "1200,150,10 1280,110,46 1380,140,46 1460,220,10", "1406,467,3 1414,500,8 1422,533,8 1430,560,3",
                 "1220,200,2 1300,290,9 1380,350,9 1460,370,2", "1250,70,2 1350,90,9 1430,140,9 1480,210,2"],
        "ARCH": "1039,678! 1085,668 1160,670 1230,688 1278,733 1292,770 1303,810 1315,850 1318,890 1312,940 "
                "1305,1000 1300,1100! 1130,1100 965,1100! 972,1040 982,1000 992,950 1003,860 1018,780 1030,720",
        "NOTCH": "1960,-40! 1440,-40! 1545,105! 1470,110! 1611,250! 1490,170! 1589,333! 1500,240! 1535,367! "
                 "1495,330! 1506,378 1567,444 1667,522 1744,622 1815,850 1885,1100! 1960,1100!",
        "CORE": "922,667 1060,420 1250,150 1700,100 1960,100 1960,1120 895,1120 906,860",
        "CHAIN": "1010,1085 1040,1050 1070,1020 1105,1000 1140,990 1180,985 1215,982 1250,980 1280,978 1305,975",
        "BRANCH": "1070,1020 1068,1035 1064,1048 1060,1060",
        "HAND": ["1408,846 1432,848 1456,860", "1408,846 1388,890 1376,935", "1420,868 1404,925 1396,988",
                 "1440,872 1436,925 1440,975", "1386,900 1374,925 1368,952"],
        "TUFT": ["1140,668,8 1138,682,5 1136,694,0", "1285,745,8 1292,765,5 1296,780,0",
                 "1712,560,14 1720,535,8 1724,512,0"],
        "A": (0.0, 1.0),
    },
}
ORDER = (65, 70, 80, 90, 93)
_SINGLE = ("ARCH", "NOTCH", "CORE", "CHAIN", "BRANCH")
_LISTS = ("HAND", "TUFT", "FLOW")


def _parse(K):
    out = {k: pts(K[k]) for k in _SINGLE}
    for k in _LISTS:
        out[k] = [pts(s) for s in K[k]]
    out["A"] = np.array(K["A"], float)
    return out


PK = [_parse(KEYS[k]) for k in ORDER]
for _p in PK[1:]:                                  # equal point counts in every key
    for _k in _SINGLE:
        assert len(_p[_k][0]) == len(PK[0][_k][0]), _k
    for _k in _LISTS:
        assert [len(s[0]) for s in _p[_k]] == [len(s[0]) for s in PK[0][_k]], _k

# pose axis: 0 = key 65, 1 = 70, 2 = 80, 3 = 90, 4 = 93; x.5 = the half-way drawing held on 3173..75 / 3183..85
POSE = Track([(3162, 0.0), (3165, 0.0), (3166, 0.28), (3167, 0.5), (3168, 1.0), (3170, 1.0), (3171, 1.14),
              (3172, 1.25), (3173, 1.5), (3175, 1.5), (3176, 1.64), (3177, 1.75), (3178, 2.0), (3180, 2.0),
              (3181, 2.14), (3182, 2.25), (3183, 2.5), (3185, 2.5), (3186, 2.64), (3187, 2.75), (3188, 3.0),
              (3190, 3.0), (3191, 3.28), (3192, 3.5), (3193, 4.0)])


def win_at(f):
    """the typed parts of frame f (in-between of the two neighbouring keys on the pose axis)"""
    u = float(POSE(f))
    i = int(min(max(math.floor(u), 0), len(PK) - 2))
    t = u - i
    A, B = PK[i], PK[i + 1]
    if t <= 0.0:
        return A
    if t >= 1.0:
        return B
    out = {k: kk._lerp_spec(A[k], B[k], t) for k in _SINGLE}
    for k in _LISTS:
        out[k] = [kk._lerp_spec(a, b, t) for a, b in zip(A[k], B[k])]
    out["A"] = A["A"] + (B["A"] - A["A"]) * t
    return out


# ------------------------------------------------------------------------------------------------ feather fan
# two guide curves over the wing mass (root at the leading edge -> tip), typed on 3180 and on 3190; the soft
# feather strokes are the in-betweens of the two guides.  They ride with the K body (cameras / pose mix).
FAN80 = (pts("1262,112 1400,62 1560,52 1720,92"), pts("1252,380 1380,440 1520,470 1640,470"))
FAN90 = (pts("1215,120 1330,60 1450,50 1580,110"), pts("1230,330 1340,400 1450,430 1560,400"))
N_FAN = 8


def fan_at(f):
    from . import s30_ryukflight_v1 as v1
    if f <= 3180:
        M, T, s = kk._aff(v1.CAM_BODY.matrix(f))
        return [kk._xspec(g, M, T, s) for g in FAN80]
    if f < 3188:
        t = float(v1.POSE_K(f))
        return [kk._lerp_spec(a, b, t) for a, b in zip(FAN80, FAN90)]
    if f <= 3190:
        return list(FAN90)
    t = float(v1.POSE_93(f))
    mb = skia.Matrix.Translate(-62.0 * t, 5.0 * t)
    mb.preRotate(4.0 * t, 1000.0, 450.0)
    M, T, s = kk._aff(mb)
    return [kk._xspec(g, M, T, s) for g in FAN90]


def _fan(c, G):
    top, bot = G[0][0], G[1][0]
    r = rng_for("s30-body2-fan")
    for i in range(N_FAN):
        q = (i + 0.5) / N_FAN + (r.rand() - 0.5) * 0.05
        P = top + (bot - top) * q
        bend = (r.rand() - 0.5) * 26.0
        P = P + np.array([[0, 0], [0, bend], [0, -bend * 0.6], [0, 0]])
        w = 16.0 + 16.0 * r.rand()
        sp = (P, np.zeros(4, bool), np.array([3.0, w, w * 0.8, 1.0]))
        taper(c, sp, color="#1a2420", a=0.16 + 0.16 * r.rand(), blur=7.0)
        # the dark gap under each feather
        Q = P + np.array([0.0, w * 0.7])
        taper(c, (Q, sp[1], np.array([1.0, 5.0, 4.0, 0.5])), color="#05080a", a=0.22, blur=4.0)


def _flow(c, W):
    """the typed lit strokes of the drawing (FLOW), each with a dark seam under it so it reads as a feather edge"""
    F = W["FLOW"]
    taper(c, F[4], color="#20292a", a=0.85, blur=18)
    for i in (6, 7):
        taper(c, F[i], color="#1c2622", a=0.5, blur=5)
        taper(c, (F[i][0] + np.array([2.0, 9.0]), F[i][1], F[i][2] * 0.6), color="#05080a", a=0.4, blur=3)
    for i, a in ((0, 0.7), (2, 0.85), (3, 0.45), (5, 0.5)):
        taper(c, F[i], color="#253038", a=a, blur=4)
    taper(c, F[1], color="#2e383e", a=0.9, blur=2.4)
    for i in (0, 2, 3):
        taper(c, (F[i][0] + np.array([F[i][2].max() * 0.5 + 3.0, 2.0]), F[i][1], F[i][2] * 0.3), color="#04070a", a=0.6,
              blur=2.5)


# ------------------------------------------------------------------------------------------------ arm sinews
def _resample(P, n):
    seg = np.hypot(*np.diff(P, axis=0).T)
    s = np.concatenate([[0.0], np.cumsum(seg)])
    u = np.linspace(0.0, s[-1], n)
    return np.stack([np.interp(u, s, P[:, 0]), np.interp(u, s, P[:, 1])], axis=1)


def _arm(c, W):
    """sinew lines down the arm, between its left edge (CORE) and its right edge (the window's left side), with
    two cross folds (elbow, wrist): a construction on the typed edges, so it follows every drawing"""
    L = _resample(W["CORE"][0][[0, 7, 6]], 7)
    R = _resample(W["ARCH"][0][[0, 19, 18, 17, 16, 15, 14, 13]], 7)
    wid = np.array([2.0, 7.0, 10.0, 8.0, 9.0, 6.0, 2.0])
    mid = L + (R - L) * 0.5                       # the limb itself is a shade lighter than the mass behind it
    taper(c, (mid, np.zeros(7, bool), np.hypot(*(R - L).T) * 0.7), color="#12181d", a=0.85, blur=14.0)
    for q, amp, a in ((0.10, 5.0, 0.8), (0.46, 9.0, 0.4), (0.80, 6.0, 0.62)):
        P = L + (R - L) * q
        P[:, 0] += amp * np.sin(np.arange(7) * 1.9 + q * 9.0)
        taper(c, (P, np.zeros(7, bool), wid * (0.7 if q == 0.46 else 1.0)), color="#27323a", a=a, blur=3.2)
        Q = P + np.array([8.0, 0.0])
        taper(c, (Q, np.zeros(7, bool), wid * 0.35), color="#04070a", a=0.5, blur=2.2)
    for k, (qa, qb) in ((2, (0.30, 0.95)), (4, (0.15, 0.80))):        # elbow and wrist folds
        a_, b_ = L[k] + (R[k] - L[k]) * qa, L[k] + (R[k] - L[k]) * qb
        m_ = (a_ + b_) * 0.5 + np.array([0.0, 16.0])
        taper(c, (np.array([a_, m_, b_]), np.zeros(3, bool), np.array([1.5, 6.0, 1.5])), color="#2a363e", a=0.6,
              blur=2.6)


def _leg_rim(c, W):
    """a lit rim just inside the leg's front edge (the window's right side)"""
    P = W["ARCH"][0][[4, 5, 6, 7, 8, 9, 10]] + np.array([13.0, 4.0])
    taper(c, (P, np.zeros(7, bool), np.array([1.0, 5.0, 8.0, 8.0, 6.0, 4.0, 1.0])), color="#28343c", a=0.62,
          blur=3.0)
    Q = W["ARCH"][0][[5, 6, 7, 8, 9]] + np.array([44.0, 0.0])
    taper(c, (Q, np.zeros(5, bool), np.array([1.0, 10.0, 14.0, 10.0, 1.0])), color="#182126", a=0.5, blur=7.0)


# ------------------------------------------------------------------------------------------------ chain
C_CHAIN = "#191a40"


def _chain(c, W):
    """one thin wavy line with barbs, a link dot every ~26 px; only inside the window"""
    a = float(W["A"][0])
    if a <= 0.02:
        return
    with clip(c, path(W["ARCH"])):
        with layer(c, a=a, blur=1.1, bounds=kk._bounds(W["CHAIN"], W["BRANCH"], pad=40.0)):
            for key, w in (("CHAIN", 5.5), ("BRANCH", 4.5)):
                xy, _ = sample_spline(W[key], closed=False, step=3.0)
                seg = np.hypot(*np.diff(xy, axis=0).T)
                s = np.concatenate([[0.0], np.cumsum(seg)])
                d = np.gradient(xy, axis=0)
                d /= (np.hypot(d[:, 0], d[:, 1])[:, None] + 1e-9)
                nrm = np.stack([-d[:, 1], d[:, 0]], axis=1)
                wob = np.sin(s / 9.0)[:, None] * 2.2 * nrm          # the links make the line slightly wavy
                P = xy + wob
                stroke(c, poly(P, closed=False), C_CHAIN, w, cap="round")
                n = int(s[-1] / 26.0)
                for j in range(1, n + 1):
                    i = int(np.searchsorted(s, j * 26.0))
                    if i >= len(P):
                        break
                    sg = 1.0 if j % 2 else -1.0
                    tip = P[i] + nrm[i] * sg * 13.0 + d[i] * 6.0
                    taper(c, [(P[i][0], P[i][1], w), (tip[0], tip[1], 0.5)], color=C_CHAIN)
                    fill(c, circle(float(P[i][0]), float(P[i][1]), w * 0.8), C_CHAIN)


# ------------------------------------------------------------------------------------------------ painting
def draw_body2(c, K, f):
    """the body of frame f; K = the parsed K key of that frame (v1.fig_k)"""
    W = win_at(f)
    arch, notch = path(W["ARCH"]), path(W["NOTCH"])
    back = diff(path(K["BACK"]), path(K["HOLE"]))
    sil = union(union(back, path(K["ARM"])), poly(W["CORE"]))
    sil = diff(diff(sil, arch), notch)
    with layer(c, blur=1.7):
        fill(c, sil, "#000", shader=lin((1150, 80), (1850, 1040), ["#11171a", "#0c1115", "#07090d"], [0.0, 0.5, 1.0]))
        for sp in K["WSPK"]:
            taper(c, sp, color="#0d1215")
            taper(c, kk._rim(sp, None, up=False), color="#4a5068", a=0.9, blur=0.7)      # rim toward the sky
        for sp in W["TUFT"]:
            taper(c, sp, color="#080c10")
        with clip(c, sil):
            fill(c, path(K["WTONE"]), "#141c16", blur=46)
            _flow(c, W)
            # the upper right of the wing goes blue-black (3180: #090910 at 1800,100)
            fill(c, ellipse(1840, 60, 300, 230), "#07070e", a=0.75, blur=70)
            _arm(c, W)
            _leg_rim(c, W)
        fill(c, path(K["SHO"]), "#202930", blur=7)
        with clip(c, path(K["SHO"])):
            taper(c, K["FOLD"], color="#141920", a=0.85, blur=3)
            taper(c, K["FOLD2"], color="#171c23", a=0.7, blur=4)
        taper(c, K["RIM"], color="#4c535b", a=float(K["A"][0]))
        # pale rims on the three feather tips of the notch (they follow the typed notch of the drawing; the K key's
        # WTIPS sat at the 3180 places on every frame)
        NP = W["NOTCH"][0]
        for i0, i1 in ((3, 4), (5, 6), (7, 8)):
            a_, b_ = NP[i0], NP[i1]
            if b_[0] < 1930.0 and np.hypot(*(b_ - a_)) > 30.0:
                m_ = a_ + (b_ - a_) * 0.45
                taper(c, [(m_[0], m_[1] + 3.0, 2.0), ((m_[0] + b_[0]) / 2, (m_[1] + b_[1]) / 2 + 3.0, 6.0),
                          (b_[0] - 3.0, b_[1] + 1.0, 2.0)], color="#5c5e78", a=0.6, blur=1.5)
        # the hand that hangs over the knee (five pale strokes over a dark palm)
        ah = float(W["A"][1])
        H = W["HAND"]
        with clip(c, sil):
            hb = kk._bounds(*H, pad=6.0)
            fill(c, ellipse((hb[0] + hb[2]) / 2, (hb[1] + hb[3]) / 2, (hb[2] - hb[0]) * 0.42, (hb[3] - hb[1]) * 0.46),
                 "#161d20", a=0.9 * ah, blur=7)
            for i, sp in enumerate(H):
                wd = np.array([3.0, 6.5, 2.0]) if i else np.array([3.0, 5.0, 3.0])
                taper(c, (sp[0], sp[1], wd), color="#667068", a=0.95 * ah, blur=1.0)
        fill(c, path(K["HORN2"]), "#4a545d")
        fill(c, path(K["ORN"]), "#565f69")
        taper(c, K["ARC"], color="#565f69")
        fill(c, path(K["ORN3"]), "#565f69")
        for sp in K["DRIPS"]:
            taper(c, sp, 5.0, "#565f69", w0=1.0, w1=0.0, peak=0.0)
        fill(c, path(K["ORNH"]), "#1c2229", blur=1.0)
        fill(c, path(K["ORNS"]), "#2a3038", blur=0.6)
        fill(c, path(K["ORNW"]), "#2a3038", blur=0.6)
    _chain(c, W)


def draw_fig2(c, K, f):
    """the whole figure: this body, then the collar and the head of s30_ryukflight_k / head2"""
    draw_body2(c, K, f)
    kk.draw_mane(c, K)
    kk.draw_head(c, K)


BODY_A2 = path("836,140! 840,40 846,-40! 984,-40! 1000,30 1008,62! 1034,-40! 1960,-40! 1960,225! 1880,240 1782,280! "
               "1830,350 1875,445 1920,535 1960,600! 1960,1120! 1616,1120! 1614,960 1610,870 1596,848 1578,860 "
               "1560,905 1518,915! 1516,1120! 1250,1120! 1247,950 1236,850 1226,770 1205,750! 1150,744 1105,748! "
               "1088,770 1086,900 1100,960 1104,1120! 900,1120! 880,900 850,700 800,500 760,430 800,300 820,200")
FEATH_A2 = ["1050,-20,40 1030,120,70 995,300,70 960,470,30", "1470,20,30 1440,150,55 1395,330,55 1362,520,40 1350,650,10",
            "1140,60,20 1130,220,36 1120,400,36 1110,540,10", "1680,60,20 1670,260,46 1650,470,46 1640,640,10"]
FEATH_A2_A = (0.9, 0.75, 0.35, 0.3)
ARM_A2 = "1040,620,50 1014,800,112 1016,960,116 1020,1110,100"
NECK_COVER_A = poly("648,447 700,451 800,427 960,392 1200,392 1200,1120 648,1120")


def cover_neck_a(c):
    from . import s30_ryukflight_ka as ka
    with clip(c, NECK_COVER_A):
        kk.draw_mane(c, {"MANE": ka.MANE_A, "BL": ka.BL_A}, inner=0.2)
        taper(c, COLLAR_EDGE2, color="#3b444c", a=0.8, blur=1.2)


LINES_A2 = ["1129,97,3 1090,200,7 1060,290,7 1032,371,3", "1339,16,3 1290,130,6 1250,230,6 1210,323,3",
            "1092,613,3 1070,634,7 1016,688,9 984,742,4", "1124,613,3 1167,656,8 1199,710,9 1220,774,8 1242,860,6 1256,1000,3",
            "916,810,3 920,880,10 928,950,10 940,1010,3", "1082,752,2 1078,820,5 1074,900,5 1070,960,2",
            "1500,40,3 1470,180,6 1425,340,6 1396,470,3"]
NECKL2 = path("700,205 760,185 840,160 930,150 946,250 952,395 900,402 867,403 820,412 800,422 740,440 700,448 664,440 "
              "660,330 668,250")
COLLAR_EDGE2 = "690,448,3 740,440,6 800,426,7 840,412,6 867,403,5 910,400,4 950,396,2"


def draw_body_a2(c):
    with layer(c, blur=2.2):
        fill(c, BODY_A2, "#000", shader=lin((900, 0), (1900, 1000), ["#0f1516", "#0b0f11", "#07080d"]))
        with clip(c, BODY_A2):
            fill(c, ellipse(1290, 330, 200, 260), "#0b120b", a=0.8, blur=50)
            for sp, a in zip(FEATH_A2, FEATH_A2_A):
                taper(c, sp, color="#1a272d", a=a, blur=11)
            taper(c, ARM_A2, color="#182026", a=0.95, blur=10)
            for sp in LINES_A2:
                sp = pts(sp)
                taper(c, sp, color="#33404a", a=0.9, blur=2.2)
                taper(c, (sp[0] + np.array([7.0, 2.0]), sp[1], sp[2] * 0.5), color="#04070a", a=0.5, blur=2.0)
        fill(c, NECKL2, "#000", shader=lin((660, 0), (950, 0), ["#2a2b33", "#232c31", "#1c252c"]), blur=3)
        taper(c, COLLAR_EDGE2, color="#3b444c", a=0.8, blur=1.2)


SMEAR = {3161: dict(k=1.0, c=(520.0, 250.0), r=440.0, d=(56.0, 14.0), s=(38.0, 17.0)),
         3162: dict(k=1.0, c=(600.0, 250.0), r=580.0, d=(185.0, 40.0), s=(44.0, 18.0))}


def smear_open(c, f, ctx, draw_pic):
    """the head region of the opening picture re-drawn as ONE soft, shifted smear over the sharp one (masked by a
    radial falloff), then the red and magenta of the coming flare; draw_pic(c, f, ctx) paints the whole picture"""
    S = SMEAR.get(int(round(f)))
    if S is None:
        return
    cx, cy = S["c"]
    r = S["r"]
    b = (cx - r, cy - r, cx + r, cy + r)
    from . import s30_ryukflight_v1bg2 as bg2
    from . import s30_ryukflight_ka as ka
    with layer(c, a=S["k"], bounds=b):
        if bg2.ON:                    # the background stays sharp and in place: only the FIGURE smears
            bg2.draw_bg_a(c, f, ctx)
            with layer(c, imf=skia.ImageFilters.Blur(S["s"][0], S["s"][1]), bounds=b):
                with xf(c, S["d"][0], S["d"][1]):
                    ka.draw_fig_a(c, f)
        else:
            with layer(c, imf=skia.ImageFilters.Blur(S["s"][0], S["s"][1]), bounds=b):
                with xf(c, S["d"][0], S["d"][1]):
                    draw_pic(c, f, ctx)
        fill(c, rect(b[0] - 10, b[1] - 10, 2 * r + 20, 2 * r + 20), "#000", blend="dstin",
             shader=rad((cx, cy), r, [col("#000", 1.0), col("#000", 1.0), col("#000", 0.0)], [0.0, 0.6, 1.0]))
    kc = 0.5 if int(round(f)) == 3161 else 1.0
    fill(c, poly("1770,270 1970,215 1970,640 1920,545 1875,452 1826,356"), "#090c10", a=kc, blur=7)
    fill(c, poly("1506,1130 1508,905 1556,892 1580,846 1600,838 1622,868 1626,1130"), "#0a0d11", a=kc, blur=7)
    fill(c, path(PK[0]["ARCH"]), "#22235e", a=0.2 if int(round(f)) == 3161 else 0.4, blur=16)
    if int(round(f)) == 3161:
        with layer(c, a=0.55, blend="screen", blur=22, bounds=(360, 40, 820, 580)):
            fill(c, ellipse(660, 205, 30, 64), "#a00f30")
            taper(c, "540,360,26 596,414,48 650,470,24", color="#b040a0")
            fill(c, ellipse(515, 272, 30, 18), "#c02060")
    else:
        with layer(c, a=0.6, blend="screen", blur=42, bounds=(380, -40, 1000, 640)):
            fill(c, ellipse(690, 200, 96, 70), "#a80f34")
            fill(c, ellipse(760, 250, 70, 60), "#8a0c2c")
            fill(c, ellipse(700, 340, 40, 44), "#a01838")
        with layer(c, a=0.5, blend="screen", blur=24, bounds=(420, 220, 820, 580)):
            taper(c, "560,340,30 624,396,60 690,450,30", color="#c850b0")
            fill(c, ellipse(604, 404, 26, 18), "#f080c8")


# the flare of 3163: a deep red glow over forehead and hair, and a pink beam streaking from the eye down-left
# (3163: beam from the eye core to ~125 px left / 50 px below it, ~36 px wide at the eye; 3164 only a pink smudge
# beside the eye and a halo, nothing from 3165).  Colours picked on 3163: beam #f6b3da near the eye, #d267b4 at its
# tail, glow #7a1737 over the hair.
FLARE2 = Track([(3162, 0.0), (3163, 1.0), (3164, 0.3), (3165, 0.0)])


def draw_flare2(c, ex, ey, f):
    a = float(FLARE2(f))
    if a <= 0.01:
        return
    with layer(c, a=0.9 * a, blend="screen", blur=34, bounds=(ex - 330, ey - 380, ex + 300, ey + 240)):
        fill(c, ellipse(ex - 10, ey - 112, 112, 96), "#b01038")
        fill(c, circle(ex, ey, 58), "#ff1050")
    with layer(c, a=a, blend="screen", blur=16, bounds=(ex - 300, ey - 120, ex + 120, ey + 200)):
        taper(c, [(ex + 6, ey - 2, 44), (ex - 60, ey + 22, 58), (ex - 132, ey + 52, 16)], color="#c038a0")
    with layer(c, a=a, blur=5, bounds=(ex - 260, ey - 80, ex + 80, ey + 160)):
        taper(c, [(ex + 2, ey - 1, 26), (ex - 52, ey + 19, 34), (ex - 104, ey + 41, 16), (ex - 128, ey + 51, 2)],
              color="#d267b4", a=0.85)
        taper(c, [(ex, ey, 16), (ex - 40, ey + 14, 22), (ex - 82, ey + 31, 6)], color="#f6b3da")
