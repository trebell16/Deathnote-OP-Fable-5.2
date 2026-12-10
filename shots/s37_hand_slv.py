"""Shot 37 sleeve: the wet black sleeve of Misa's forearm with its cuff, tone bands and water highlights. 4120): A  cuff top: where the rim of the cuff meets the top line of the hand (kept on the drawn hand's wrist corner) B  cuff bottom tip (where the water drips) E  a point far along the top edge of the forearm (only its direction from A is used) The placement is a 2D affine: cuff axis A0->B0 goes to A->B, the forearm direction A0->E0 goes to A->E with the same scale as the cuff. In-betweens interpolate the landmarks. Layers: sleeve_back (black body with the cuff opening; under the hand) and sleeve_front (everything right of the rim: tones, rim line, highlights, drops; over the hand, so the wrist goes into the cuff). Palette picked on 4120: black #020308, lower grey #24252c, upper grey #2a2b32, light band #4a4a53, grey beside the cuff #4d4c54, drip #686770, rim line #444149, highlights #8d959b (soft core lighter)."""
import math

import skia

from dn import *

A0, B0, E0 = (1104.0, 450.0), (1070.0, 884.0), (1800.0, 758.0)

# ------------------------------------------------------------------------------------------- master (4120)
TOP = ("1104,450! 1127,462 1156,482 1180,510 1204,538 1232,560 1262,558 1300,578 1340,600 1385,622 1432,646 "
       "1470,664 1500,680 1538,697 1585,712 1627,706 1660,714 1692,728 1722,748 1760,760 1792,760 1840,748 "
       "1880,752 1925,772 2100,845! 2100,1300! 1790,1300! ")
BOTTOM = "1569,1074 1523,1035 1462,989 1400,951 1323,901 1254,885 1146,882 1100,888 "
# black body: forearm + the far side of the cuff seen through its opening
BACK = path(TOP + BOTTOM + "1068,886! 1042,850 1026,790 1018,720 1016,660 1024,636! 1070,540!")
# the part in front of the hand: everything right of the cuff's rim
FRONT = path(TOP + BOTTOM + "1090,886! 1112,830 1140,760 1158,680 1164,620 1160,560 1150,500 1130,466")
RIM = "1104,450,3 1130,466,6 1150,500,6 1160,560,5 1164,620,5 1158,680,4 1140,760,4 1112,830,3 1086,880,2"
FAR_RIM = "1024,640,2 1018,700,4 1022,770,4 1038,830,3 1062,878,2"
# the hem of the cuff: a band along the rim that overlaps the wrist (grey where the light reaches it, black
# further down inside the opening)
HEM = path("1104,450 1130,466 1150,500 1160,560 1164,620 1158,680 1140,760 1112,830 1086,880! 1072,872! 1086,826 "
           "1108,758 1124,680 1130,620 1126,562 1116,510 1098,478 1084,462!")

# all grey: above the edge where the wet sheen stops and the black underside begins
GREY = path("1090,380! 2100,700! 2100,1080! 1920,989 1846,951 1769,912 1723,882 1662,851 1585,820 1500,789 "
            "1431,758 1346,728 1254,682 1200,651 1168,632 1150,640! 1090,640!")
# the slightly lighter zone between the top edge and the light band
UPPER = path("1244,540! 2100,760! 2100,960! 1885,926 1846,905 1800,882 1754,835 1715,789 1677,758 1615,747 "
             "1538,747 1462,728 1385,693 1308,651 1240,612!")
BAND = path("1231,605! 1308,651 1385,693 1462,728 1538,747 1615,747 1677,758 1715,789 1754,835 1800,882 "
            "1846,905 1885,928! 1815,901 1769,889 1723,851 1677,812 1615,801 1538,789 1462,762 1385,728 "
            "1308,689 1231,643!")
NEAR_CUFF = path("1127,462 1156,482 1180,510 1204,538 1215,560 1222,600 1231,640 1225,655 1200,651 1168,632 "
                 "1166,600 1160,540 1148,496")
WEDGE = path("1173,520 1190,540 1205,570 1212,610 1208,635 1190,625 1180,590 1175,550")
DRIP = path("1206,540 1220,560 1228,600 1236,640 1234,658 1226,650 1220,612 1212,575 1203,552")
FOLD_A = path("1762,789 1815,851 1877,882 1920,889 2100,950! 2100,975! 1920,912 1862,893 1808,862 1769,812")
FOLD_B = "1846,782,2 1885,800,7 1925,822,7 2000,860,3"

TOP_LINE = ("1130,464 1156,482 1180,510 1204,538 1232,560 1262,558 1300,578 1340,600 1385,622 1432,646 1470,664 "
            "1500,680 1538,697 1585,712 1627,706 1660,714 1692,728 1722,748 1760,760 1792,760 1840,748 1880,752 "
            "1925,772 2100,845")
HILITES = [   # white water lines along the top edge (x,y,width)
    "1150,476,2 1166,494,7 1180,514,6 1200,534,4 1220,552,6 1238,564,10 1254,560,8 1266,550,3",
    "1196,514,2 1220,526,4 1244,542,4 1262,552,3",
    "1338,598,2 1356,612,8 1380,622,11 1404,630,10 1424,638,7 1442,648,3",
    "1498,680,2 1520,690,6 1545,700,8 1570,712,9 1590,712,7 1600,702,5 1612,700,5 1640,706,6 1668,716,6 "
    "1692,728,7 1708,742,6 1716,760,5 1719,778,2",
    "1786,762,2 1812,756,6 1840,750,8 1870,754,8 1900,766,7 1925,780,5 1960,800,2",
]
DROPS = [(1172, 789, 9), (1129, 811, 7), (1322, 875, 4), (1535, 762, 6), (1024, 706, 4)]   # cx, cy, r
CUFF_DRIP = path("1046,862 1056,878 1080,884 1100,892 1118,890 1124,876 1140,862 1146,852 1128,858 1106,868 "
                 "1088,872 1066,868 1052,856")
HANG_DRIP = path("1340,916 1346,930 1358,938 1362,948 1352,952 1342,944 1337,928")


# ------------------------------------------------------------------------------------------- placement
def _unit(v):
    n = math.hypot(v[0], v[1]) or 1.0
    return (v[0] / n, v[1] / n)


def matrix(lm):
    """affine carrying the master onto the landmarks (A, B, E) of a drawing."""
    A, B, E = lm
    v0 = (B0[0] - A0[0], B0[1] - A0[1])
    u0 = _unit((E0[0] - A0[0], E0[1] - A0[1]))
    v = (B[0] - A[0], B[1] - A[1])
    s = math.hypot(*v) / math.hypot(*v0)
    u = _unit((E[0] - A[0], E[1] - A[1]))
    u = (u[0] * s, u[1] * s)
    det = v0[0] * u0[1] - u0[0] * v0[1]
    # L * [v0 u0] = [v u]
    i00, i01, i10, i11 = u0[1] / det, -u0[0] / det, -v0[1] / det, v0[0] / det
    l00 = v[0] * i00 + u[0] * i10
    l01 = v[0] * i01 + u[0] * i11
    l10 = v[1] * i00 + u[1] * i10
    l11 = v[1] * i01 + u[1] * i11
    tx = A[0] - (l00 * A0[0] + l01 * A0[1])
    ty = A[1] - (l10 * A0[0] + l11 * A0[1])
    return skia.Matrix.MakeAll(l00, l01, tx, l10, l11, ty, 0, 0, 1)


def lerp_lm(la, lb, t):
    return tuple((pa[0] + (pb[0] - pa[0]) * t, pa[1] + (pb[1] - pa[1]) * t) for pa, pb in zip(la, lb))


# ------------------------------------------------------------------------------------------- drawing
def sleeve_back(c, lm):
    with xf(c, m=matrix(lm)):
        fill(c, BACK, "#020308", blur=0.7)
        taper(c, FAR_RIM, None, "#182430", a=0.9, blur=1.0)


def sleeve_front(c, lm, boil=0.0):
    """boil: a number that changes from drawing to drawing; it makes the water lines swell a little."""
    with xf(c, m=matrix(lm)):
        fill(c, FRONT, "#020308", blur=0.7)
        with clip(c, FRONT):
            fill(c, GREY, "#24252c", blur=1.2)
            fill(c, UPPER, "#2c2d35", blur=1.2)
            fill(c, BAND, "#4a4a53", blur=1.2)
            fill(c, NEAR_CUFF, "#4d4c54", blur=1.0)
            fill(c, WEDGE, "#2a2b32", blur=1.0)
            fill(c, FOLD_A, "#0c0d12", blur=1.5)
            taper(c, FOLD_B, None, "#101116", blur=1.2)
            fill(c, DRIP, "#77767f", blur=1.0)
        fill(c, HEM, shader=lin((0, 450), (0, 880), ["#57525c", "#4b4852", "#191a21", "#07080d"],
                                [0, 0.5, 0.6, 1.0]), blur=0.7)
        taper(c, RIM, None, "#444149", blur=0.6)
        # wet glow sitting on the top edge
        stroke(c, path(TOP_LINE, closed=False), "#a9c8c6", 9, a=0.22, blur=6)
        fill(c, "1098,449 1110,446 1126,456 1128,466 1114,464 1102,458", "#1c1d24", blur=0.8)
        # water: a soft halo, then the bright lines
        for i, h in enumerate(HILITES):
            k = 1.0 + 0.16 * math.sin(boil * 2.4 + i * 1.7)
            c.drawPath(_scaled_taper(h, 1.5), paint("#9fb4b6", 0.4, None, None, 5.0))
            c.drawPath(_scaled_taper(h, 1.3 * k), paint("#c9d4d8", 0.95, None, None, 1.1))
        for (cx, cy, r) in DROPS:
            fill(c, circle(cx, cy, r), "#8a9094", a=0.9, blur=1.0)
        fill(c, CUFF_DRIP, "#aebcc2", a=0.9, blur=1.4)
        fill(c, circle(1058, 872, 7), "#dfe8ea", a=0.8, blur=2.0)
        fill(c, circle(1104, 886, 6), "#dfe8ea", a=0.8, blur=2.0)
        fill(c, HANG_DRIP, "#8f989c", a=0.9, blur=1.0)


_TP = {}


def _scaled_taper(spec, k):
    """the tapered line with all its widths times k (quantised, cached)."""
    kq = round(k * 20) / 20.0
    key = (spec, kq)
    if key not in _TP:
        toks = []
        for tok in spec.split():
            x, y, w = tok.split(",")
            toks.append("%s,%s,%.2f" % (x, y, float(w) * kq))
        _TP[key] = taper_path(" ".join(toks))
    return _TP[key]
