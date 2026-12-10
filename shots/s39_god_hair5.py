"""centre, right crown, left clump, lower left, lower right, fringe, between the eyes, the right inner edge), in that frame's screen coordinates. Nothing is the painter only derives its dark underside and its lit streak from that typed line. silhouette  one cap with a notch at the whorl (862,66) and an up-pointing tip (850,80); left edge: the rim lock, a step at (770,199) where the outer band starts, a long diagonal to the spike tip (836,541), the tail (877,596); on the face side tip 1 (853,353), the free lock with tip 2 (857,408) and a pane of cheek between it and the mass; right edge: corner (1162,402), the wide lock ending at (1112,534), the tail (1072,595); the ear shows dimly between two locks. crown fan   seven groups leave the whorl, from the top: C0 + C1 (the outline band), C2, C3, Y, D (the long pale diagonal), E, F; further out L, G, H (the wide tan one over the forehead, with a hook), J; small M, P. left side   U (the up tip), V (rim), S (the S curve), A (outer band), L2, C, DD (tan-orange), N, O. fringe      skin panes T1, T2 (grey-cream wedge + tan part, crossed by a dark hair line), T3; over the eyes the lock LK_B (tip 913,309), the thin spike LK_A (tip 945,316) and the lock FB whose point runs into the nose shadow (all three are drawn by s39_god_head.draw_locks5, after the eyes)."""
import numpy as np

from dn import *
import skia

DK = "#231c14"           # the line under a lock in the dark hair
DK_L = "#5a4631"         # the line under a lock in the lit left clump

# ------------------------------------------------------------------ silhouette, lock by lock
# the cap: clockwise from the whorl corner over the crown, down the right side to its corner, back up the
# inner edge, along the fringe (round T2, the point into the nose shadow, the lock at the eye corner, T1),
# down the left temple to tip 1, the notch, the edge behind the free lock, and up the left outline
M0 = path(
    "862,66! 878,61.5 898,59.5 928,59.5 958,61.5 988,65.5 1020,73 1045,83 1064,91.5 1085,101 1109,116 "
    "1129,145 1142,173 1154,194 1162.5,215 1168,240 1170.5,270 1170,295 1169,320 1168,350 1166.5,375 "
    "1164.5,392 1162,402! "
    "1150,412 1130,424 1110,431 1092,430! 1091.5,410 1091,395 1091,370 1090,350 1088,335 1084,320 1077,305 "
    "1070,292! 1066,286 1060,279.5 1054,274! 1045,272 1036,271.5 1018,269.5! 1009,267.8 991,262 973.3,254.4 "
    "956,244.3! 960,256 963.3,269.3 968.3,282.7 973.3,292.7! 975.5,301 974,310 968,322! 964,313 960,306.5 "
    "955,301.5 948.5,297 940,291 928.3,286! 926,288 922,294 917,302 913.5,309! 912,301 907,291 898,281 "
    "888,270! 877.8,259 869,247.8 860.4,237! 855.5,250 851,263 850,271! 848,285 846.5,300 846.5,315 847,330 "
    "849,342 851.5,353! 847,350 841,355! 835,364 826,373! 825.5,390 824.5,401 828,412 836,428 842,440! "
    "820,446 805,448! 800,446 797,439 794,429 789,418 783,402 774,388 766,376 758,363 751.5,350 750.5,324 "
    "750,308 750.4,290 752,274 754,258 757,244 761,230 765,214 770,199! 771.5,195 773,190 776,180 778,168 "
    "782,160 786.5,150.3 792,140.3 797.5,130.3 804,121 811,112.5 819,105 827,99.5 835.3,92.8 842,87 "
    "850,80! 854.5,82 857.5,74")
# right side below the corner: the wide lock that ends in the point (1112,534), and the tail
R2 = path("1162,402! 1153,410 1149,424.6 1146,443.5 1142,457 1139,470.5 1136,481 1131,492 1125,503 "
          "1121,514 1117,524.6 1112,534.5! 1106,527 1098,510 1092,480 1090,440 1092,415! 1120,395 1150,385")
R3 = path("1091,400! 1083,438 1072,454 1067,466 1063.5,481 1062,503 1062,530 1064,560 1067,580 1072,595! "
          "1079,584 1082.5,573 1087,565 1094,554 1100,544.5 1104,536! 1112,500 1118,460 1118,420")
# left side below the cap: the long diagonal lock with the spike tip, the tail on the neck, the free lock
L4 = path("795,432! 803,452 812,472 820,493 824,509 830,525 836,541! 838.5,529 841,516! 846,490 848,460 "
          "842,440! 820,432 800,430")
L5 = path("842,440! 849.5,452 856,471 863,487.5 867,498 869,520 872.5,550 875.7,577 877,596! 871.5,590 866,577 "
          "858.5,558 855,550 849,536 841,516! 834,490 830,460")
LT2 = path("827,374! 832,384 839,392 846,399.5 852,405 857,408.5! 851,396 847,384 844,370 841,355! 836,360")

# soft tone zones inside the silhouette
Z_FAN = path("880,84 940,92 1000,112 1050,140 1075,180 1060,214 1010,190 960,160 910,130 884,104")
Z_MID = path("884,150 915,165 945,190 975,222 1000,250 960,246 930,270 900,262 884,236 876,196")
Z_CLUMP = path("778,150 792,150 800,180 804,215 804,250 800,290 794,325 778,336 758,320 752,280 756,240 764,205 "
               "772,175")
Z_FRINGE = path("876,236 900,240 925,252 945,262 955,280 940,290 915,285 898,275 884,262")
Z_RTOP = path("1040,96 1075,104 1105,124 1128,152 1142,190 1120,206 1090,196 1070,170 1052,140 1040,118")
Z_LLOW = path("752,330 770,340 800,352 824,372 824,410 836,440 800,444 776,412 760,376")
Z_LRED = path("750,318 762,340 772,372 782,404 790,430 780,420 766,394 755,362")
Z_RLIGHT = path("1062,190 1078,200 1090,240 1098,290 1100,340 1098,392 1090,350 1084,318 1074,292 1064,250")

# ------------------------------------------------------------------ lit locks: typed centre lines with full
# widths (x,y,w). Entry: (line, (root, body, tip) body colours, core colour, shadow side: +1 = right of the
# stroke direction, core width as a share of the lock's)
FAN = [
    ("865,70,4 867,78,7 869,88,8.5 872.5,97,9 878,104.5,9 885,112,9 893,123,9 900.5,133.5,9 909.5,143.5,8.5 "
     "919,152.5,7.5 929,160,5.5 938,165.5,3 943.5,169,0.5", ("#c1b08f", "#a39270", "#84745a"), "#cbbb97", 1, 0.55),
    # E: short, ends at the dark speck (914,128)
    ("868,74,3 873,82,4.5 879,90.5,5 886,99,5.5 893,107,5.5 900,115,5.5 907,122,4.5 911,126,2.5 913.8,128.5,0.5",
     ("#c1b08f", "#a3936f", "#806f52"), "#c9b994", 1, 0.55),
    # D: the long pale diagonal, ends at (1040,229)
    ("870,73,3 876,80,5 883,88.5,6.5 891,97,7.5 900,106,8 915,113.5,9 930,121.5,9.5 940,128.3,10 950,136,10.5 "
     "962,145.5,10 974,155,10 998,176,9 1020,202,6.5 1032,217,4 1040.5,229.5,0.5",
     ("#c4b796", "#a2947e", "#8b7d68"), "#cdc1a8", 1, 0.6),
    # Y: between D and C3, ends at (975,136)
    ("869,71,3 876,77.5,4.5 884,84.5,5.5 892,91,6 900,96.5,6.5 915,103,6.5 930,109.6,6 940,113.5,6 950,117.5,6.5 "
     "960,125,5.5 968,131,3.5 975,136.5,0.5", ("#c1b08f", "#ab9b7c", "#857459"), "#cfbe9b", 1, 0.55),
    # C3: under the dark line that ends at the speck (1003,129); ends at (1005,133)
    ("867,69.5,3 876,75,4.5 886,80.5,5.5 900,86,6.5 915,88.5,7 930,90.5,7.5 940,94.6,7.5 950,99.4,7.6 "
     "960,104.8,7.6 970,110.4,7.6 980,116.5,8 990,122.6,7.2 1000,128.2,5 1005.5,132.7,0.5",
     ("#c1b08f", "#a8987a", "#837259"), "#cbbb97", 1, 0.55),
    # C2: the long one that swells to 12 px and ends at (1068,196)
    ("866,67.5,3 875,70,5 885,72.5,6 900,77,7.5 915,80.5,7.5 930,84,7 940,87,7 950,89.5,7.5 960,92.5,8 970,96.5,8 "
     "980,102,8.5 990,107.5,11 1000,114.5,13.5 1010,123.5,14 1019,134.5,13.5 1028,146.5,12 1036,157,11 "
     "1042,166,10 1050,176,8 1058,186,4.5 1066,196,0.5", ("#c1b08f", "#a59273", "#8d7c62"), "#c4b38e", 1, 0.55),
    # L: pale grey-tan, from a point at (1001,151) to (1064,231)
    ("1001,151,0.5 1008,156.5,4.5 1016,164,7.5 1028.6,178,9 1045,200,8.5 1055,214,5.5 1060.5,223,3 "
     "1064.5,231,0.5", ("#a3927b", "#97846f", "#7f6d5a"), "#ad9c85", 1, 0.55),
    # G: short dim tan
    ("917,172.5,0.5 920,178,4.5 924,185,7 928.5,192,6.5 933,198.5,4 936.5,203.5,0.5",
     ("#7c6f5e", "#746756", "#625646"), "#857865", 1, 0.5),
    # J: thin pale lock above T2
    ("962,226.5,0.5 968,233,3 976,241,4.5 986,250,5.5 996,257.5,6 1006,263.5,5 1013,266.5,2.5 1018,268.5,0.5",
     ("#8f8670", "#9b937e", "#8a826e"), "#aea68f", 1, 0.5),
    # M: faint grey-green
    ("871,146,0.5 874,154,3 878,163,4 882.5,172,3.5 887,182,0.5", ("#62574a", "#62574a", "#52483c"), "#70654f",
     1, 0.4),
    # P: thin dim tan between the eyes' panes
    ("909,223,0.5 913,229.5,3 919,238.5,4.5 925.5,247.5,4.5 931,254.5,3 935,259.5,0.5",
     ("#7f6d5a", "#786655", "#625244"), "#8c7a66", 1, 0.45),
]
# the lit left clump (dark lines between its bands are tan-brown, not black)
CLUMP = [
    # A: the outer band, from its up tip at the step in the outline
    ("770,199,0.5 769,206,4 767,216,7 764.5,230,8 760.5,250,8 757,270,8.5 754.3,290,7.5 753,306,5 752.5,320,2 "
     "753,330,0.5", ("#c0b092", "#b3a183", "#6c573f", [0, 0.3, 0.42, 0.8]), "#c9bc9c", -1, 0.5),
    # V: the rim from the up tip down the outline, its outer edge is the silhouette
    ("846,84,2 838.5,95,6 830,102.5,7.5 822,108.5,8 814,115,9 807,123.5,9.5 800.5,132.5,9.5 795.5,142.5,9.5 "
     "790.5,152,9 786.5,161.5,8.5 782.5,169.5,8.5 780,181,7.5 777,190.5,7 775.5,200,7 775.5,210,7 777,230,7 780,250,6 "
     "782.5,264,3.5 784,272,0.5", ("#aca48a", "#b5a98c", "#8b785c"), "#c7bea5", -1, 0.55),
    # L2: from its up tip (811,151) to the point (802,339)
    ("811,151,0.5 808,157,4 804.5,164,6.5 797,180,8.5 791.5,196,8.5 787.5,210,8.5 786,226,8.5 785.5,242,8.5 "
     "786,258,8.5 786.5,270,8.5 788.5,285,8 791,300,7.5 795.5,320,6 799.5,332,3 802,339.5,0.5",
     ("#c7bea5", "#a49475", "#6f5c44", [0, 0.42, 0.58, 1.0]), "#cfc6ac", -1, 0.5),
]
LEFT = [
    # thin lit line between L2 and C
    ("808,172,0.5 806.5,190,2.5 805,210,3 804,230,2.5 804,246,0.5", ("#7d6c52", "#7d6c52", "#5c4d39"), "#8d7c60",
     -1, 0.4),
    # C: from its up tip (834,178) to the point (827,354)
    ("834,178,0.5 831,185,4 828,194,7 823,214,8 820,234,8 818,254,7.5 818,274,7.5 820.5,290,7.5 823.5,306,7.5 "
     "826,322,6.5 827.5,340,4 827.5,354,0.5", ("#a89a7e", "#9d8f73", "#7d684e"), "#b6a98b", -1, 0.55),
    # DD: tan-orange, lighter lower down
    ("840.5,208,0.5 838.5,218,5 836.5,230,7 833.5,250,7.5 832.5,270,7.5 835,290,8.5 837,306,8 840,322,6 "
     "843,340,0.5", ("#78644d", "#8c755c", "#8f7a61"), "#9a8468", -1, 0.45),
    # S: the S curve from the rim to (881,190)
    ("825,102,2 826,115,8.5 829,127,9 833,136,9 841,148.5,8.5 849,158,8 858,168.5,6.5 866.5,178,5 874.5,185.5,3 "
     "881.5,190,0.5", ("#a99d83", "#9c8f76", "#857862"), "#b3a78c", -1, 0.5),
    # O and N: tan locks running down to T1
    ("849.5,188,0.5 853,197,3 858,208,4.5 863.5,219.5,4.5 868,228.5,3 870.5,233.5,0.5",
     ("#9a8a72", "#918069", "#756550"), "#a59578", -1, 0.45),
    ("865.5,203.5,0.5 869,211,4 874.5,222,6.5 881,235,7 887.5,247,6 892.5,255.5,3.5 896,261,0.5",
     ("#a08a70", "#9a846c", "#7d6a55"), "#ae987c", -1, 0.5),
]
# locks typed as closed outlines, with a typed core line. The outline band is two locks that touch from the whorl
# to about x 1032: C1 is the bright cream lower one (980: 80..89; 1000: 88..96; 1040: 104..113; tip 1076,144),
# C0 above it is dull tan there (1000,74 #9f8e6a) with a bright edge along the silhouette, and runs on alone as a
# thin pale lock to (1137,183); a dark gap opens between them at x 1035 (1030,95 #655536)
C0 = ("864,66! 878,62 898,60.4 928,60.4 958,62.4 988,66.5 1020,74 1045,84.5 1064,94.5 1078.6,105.5 1093,117.5 "
      "1105,129 1116.7,143.5 1125,157 1131.5,171! 1124.5,164 1118,156 1107,142.5 1093,127.5 1078.6,115.5 "
      "1062,104 1045,95 1030,90.5 1015,88.5 1000,88! 990,84 980,80 965,75 950,70.5 930,68 900,66.5 878,66.5")
C0_CORE = ("872,64.5,1 898,62.5,3.5 928,62.8,4 958,64.8,4 988,69,4 1020,77,4 1045,88,4.5 1064,98,5 1078.6,109,5 "
           "1093,121,4.5 1105,133,4 1116.7,147,3 1126,161,2 1132,172,0.5")
C0_UNDER = "1016,89.5,0.5 1030,92.5,1.8 1045,97,2.2 1062,106,2.2 1078.6,117.5,2.2 1093,129.5,2 1107,144.5,1.8 1119,159,1.5 1129,174,0.8"
C1 = ("868,68! 900,66.5 930,68 950,70.5 965,75 980,80 990,84 1000,88 1010,92 1020,95.5 1030,101 1040,106.5 "
      "1050,112 1059.5,118.5 1069,129 1076,144.5! 1066.7,137 1054.8,126 1040,113 1030,107.5 1020,102 1010,99.3 "
      "1000,96.4 990,92.7 980,89.5 970,85 950,81 940,78.8 930,76.5 920,74.5 910,73 900,72.5 880,69.5")
C1_CORE = ("880,69,1 900,69.5,3 930,72,5 950,75.5,6.5 980,84.5,7 1000,92,7 1020,98.5,5.5 1040,108.5,6 1054,120,5 "
           "1064,131,3 1071,139,0.5")
C1_UNDER = ("900,73.5,0.5 920,76,2 940,80.3,2.6 950,82.5,2.8 970,86.8,3 990,94.6,3 1010,101.5,3 1025,106.5,2.8 "
            "1040.5,115,2.6 1054.8,128,2.2 1066.7,139,1.6 1076,146,0.6")
H = ("955.5,190.5! 964,190 973.3,194 983,199 991,203.3 1004.8,212 1010,222 1016.7,231 1024.4,244 1028.5,258! "
     "1022,254.4 1009.5,246 992,231.5 973.5,213 960,199")
H_CORE = "960,193,1 973,201,5 987,213,7 999,226,7.5 1010,238,6 1019,249,3.5 1024,255,0.5"
H_HOOK = "986,199.5,0.5 989,206,2 993,213,2 996,218,0.5"
U = ("850,80! 851,87 850.3,95.3 847.8,105.3 845.3,115.3 842.8,123.7 841,129! 840,123.7 838.7,113.7 838.3,103.7 "
     "838.7,93.7 843,87")
U_CORE = "849.5,84,0.5 847.5,94,4 845,105,4.5 843,115,3.5 842,123,0.5"

# shine and wisps on the dark locks low on the left (lit streaks, not gaps)
STREAK1 = "787,368,0.5 792,378,3 798,391,4.5 804,404,4.5 810,415,3.5 815,424,2 818.5,429,0.5"
WISP1 = "834,329,0.5 837.5,337,2.5 841.5,345,2.5 845,351,0.5"
# the broad soft locks of the dark right half: (line, colour, opacity, blur)
RIGHT_SOFT = [
    ("1066,196,2 1076,236,10 1086,280,13 1092,330,12 1094,370,8 1094,396,3", "#473a2e", 0.6, 6.0),
    ("1098,440,2 1090,476,9 1082,516,9 1076,556,6 1072,588,1", "#332b22", 0.7, 3.0),
    ("1112,160,1 1132,220,6 1142,290,8 1142,360,7 1134,412,1", "#241f18", 0.6, 4.0),
]
# dark lines where one silhouette lock lies over the next
OVER = [
    "842,440,0.6 836,462,2 836,490,2.2 841,516,0.6",           # the tail over the diagonal lock
    "1092,418,0.6 1100,446,2 1104,490,2.4 1104,536,0.8",       # the tail under the wide right lock
]


def ribbon(spec, rel=0.0, offa=0.0, t0=0.0, t1=1.0, n=14, wmul=1.0, wadd=0.0, wsin=None):
    """a stroke derived from a typed one: shifted sideways (rel x local width + offa px; + = right of the
    stroke direction), cut to the part t0..t1 of its length, widths scaled, or a spindle profile (wsin = peak)"""
    P, C, W = pts(spec)
    xy, u = sample_spline(spec, False, 3.0)
    d = np.concatenate([[0.0], np.cumsum(np.hypot(np.diff(xy[:, 0]), np.diff(xy[:, 1])))])
    ts = np.linspace(t0, t1, n) * d[-1]
    x, y = np.interp(ts, d, xy[:, 0]), np.interp(ts, d, xy[:, 1])
    w = np.interp(np.interp(ts, d, u), np.arange(len(P)), W if W is not None else np.ones(len(P)))
    tx, ty = np.gradient(x), np.gradient(y)
    nn = np.hypot(tx, ty) + 1e-6
    o = rel * w + offa
    if wsin is not None:
        ww = wsin * np.sin(np.pi * np.linspace(0.0, 1.0, n)) ** 0.7 + 0.05
    else:
        ww = np.maximum(w * wmul + wadd, 0.05)
    return (np.stack([x - ty / nn * o, y + tx / nn * o], 1), np.zeros(n, bool), ww)


def _ends(spec):
    P = pts(spec)[0]
    return (float(P[0][0]), float(P[0][1])), (float(P[-1][0]), float(P[-1][1]))


def lock(c, spec, pal, core, side=1, cw=0.5, dark=DK, a_dark=0.42):
    """one lit lock from its typed line: the dark line under it, the tan body (root, body, tip colours along
    its length) with a darker shadow edge, the lighter core towards the light, a thin bright streak"""
    p0, p1 = _ends(spec)
    n = max(10, 2 * len(pts(spec)[0]))
    pos = pal[3] if len(pal) > 3 else [0, 0.25, 0.65, 1.0]
    taper(c, ribbon(spec, rel=0.46 * side, offa=0.7 * side, n=n, wmul=0.34, wadd=0.9), color=dark, a=a_dark,
          blur=1.0)
    fill(c, taper_path(spec), shader=lin(p0, p1, [pal[0], pal[1], pal[1], pal[2]], pos), blur=0.45)
    taper(c, ribbon(spec, rel=0.3 * side, n=n, wmul=0.3), color=mix(pal[1], dark, 0.3), a=0.55, blur=0.7)
    fill(c, taper_path(ribbon(spec, rel=-0.12 * side, n=n, wmul=cw)),
         shader=lin(p0, p1, [mix(core, pal[0], 0.3), mix(core, pal[1], 0.25), mix(core, pal[1], 0.6), pal[2]], pos),
         blur=0.9)
    wmax = float(max(pts(spec)[2]))
    if wmax >= 7.0:         # one thin darker strand inside the wider locks, towards the shadow side
        taper(c, ribbon(spec, rel=0.1 * side, t0=0.22, t1=0.86, n=10, wsin=max(0.7, 0.09 * wmax)),
              color=mix(pal[1], dark, 0.45), a=0.4, blur=0.6)
    if wmax >= 5.5:
        taper(c, ribbon(spec, rel=-0.25 * side, t0=0.1, t1=0.6, n=8, wsin=max(0.8, 0.13 * wmax)),
              color=mix(core, "#f3ecd9", 0.3), a=0.4, blur=0.6)


def lock_shape(c, outline, off, pal, core_spec, core, a_dark=0.55):
    """a lit lock typed as a closed outline: its shape shifted by `off` is the dark line under it"""
    p = path(outline)
    q = skia.Path(p)
    q.offset(off[0], off[1])
    if a_dark > 0:
        fill(c, q, DK, a=a_dark, blur=0.7)
    p0, p1 = _ends(core_spec)
    fill(c, p, shader=lin(p0, p1, [pal[0], pal[1], pal[1], pal[2]], [0, 0.25, 0.65, 1.0]), blur=0.45)
    with clip(c, p):
        fill(c, taper_path(core_spec), shader=lin(p0, p1, [mix(core, pal[0], 0.3), core, mix(core, pal[1], 0.5),
                                                       pal[2]], [0, 0.2, 0.62, 1.0]), blur=0.9)


def draw_mass(c):
    """the dark silhouette, lock by lock, and its soft tones"""
    g = lin((750, 0), (1171, 0), ["#4c3d2c", "#3f362a", "#473b2a", "#352c20", "#2b251c"], [0, 0.36, 0.66, 0.84, 1.0])
    fill(c, L4, "#443630", blur=0.6)
    fill(c, L5, shader=lin((842, 440), (877, 596), ["#443630", "#413834", "#3a322e"]), blur=0.6)
    fill(c, LT2, "#3c3229", blur=0.6)
    fill(c, R3, shader=lin((1090, 420), (1074, 596), ["#2f291e", "#2c251e", "#26241c"]), blur=0.7)
    fill(c, R2, shader=lin((1150, 400), (1113, 536), ["#2c271d", "#2a261d", "#26241c"]), blur=0.7)
    fill(c, M0, shader=g, blur=0.6)
    with clip(c, M0):
        fill(c, Z_FAN, "#57472f", a=0.7, blur=10)
        fill(c, Z_MID, "#332f23", a=0.45, blur=9)
        fill(c, Z_FRINGE, "#564839", a=0.7, blur=6)       # 920,270 #4b4237  890,240 #564334
        fill(c, Z_CLUMP, shader=lin((0, 150), (0, 336), ["#8f7858", "#8a7253", "#6a563e", "#4c3d2c"],
                                    [0, 0.55, 0.82, 1.0]), a=0.9, blur=5)
        fill(c, Z_LLOW, "#4a3a2c", a=0.8, blur=8)
        fill(c, Z_LRED, "#4a3024", a=0.7, blur=5)
        fill(c, Z_RLIGHT, "#473a2e", a=0.5, blur=7)
        fill(c, Z_RTOP, "#55472f", a=0.6, blur=10)        # 1100,140 #4f422d  1080,122 #504331
    with clip(c, union(union(M0, R2), R3)):
        for s, colr, a, bl in RIGHT_SOFT:
            taper(c, s, color=colr, a=a, blur=bl)
    for s in OVER:
        taper(c, s, color=DK, a=0.7, blur=0.6)


def draw_locks(c):
    """the lit locks, back to front"""
    for spec, pal, core, side, cw in CLUMP:
        lock(c, spec, pal, core, side, cw, dark=DK_L, a_dark=0.45)
    for spec, pal, core, side, cw in LEFT:
        lock(c, spec, pal, core, side, cw)
    lock_shape(c, U, (1.6, 0.6), ("#b8ad8c", "#aea282", "#6e6048"), U_CORE, "#c4b995")
    for spec, pal, core, side, cw in FAN:
        lock(c, spec, pal, core, side, cw)
    lock_shape(c, H, (1.2, 2.0), ("#9c8a6e", "#978368", "#7d6b54"), H_CORE, "#ab9a7e")
    taper(c, H_HOOK, color="#3a2e20", a=0.9, blur=0.5)
    # the outline band: C0 first (dull tan body, bright streak along the silhouette), the bright C1 over it;
    # only their free edges get a dark line
    taper(c, C0_UNDER, color=DK, a=0.6, blur=0.7)
    # C0: bright by the whorl (920,68 #ddd0ae, 960,72 #cfbe9b), dull tan over C1 (1000,74 #9f8e6a), pale beyond
    fill(c, path(C0), shader=lin((872, 64), (1132, 172), ["#e0d3b1", "#d0c09d", "#a59777", "#978870", "#6f6456"],
                                 [0, 0.30, 0.42, 0.8, 1.0]), blur=0.45)
    with clip(c, path(C0)):
        fill(c, taper_path(C0_CORE), shader=lin((872, 64), (1132, 172), ["#e3d7b6", "#d3c4a2", "#a89978", "#6f6456"],
                                               [0, 0.36, 0.75, 1.0]), blur=0.9)
    taper(c, C1_UNDER, color=DK, a=0.6, blur=0.7)
    lock_shape(c, C1, (0, 0), ("#d3c4a2", "#c4b38f", "#8d7c62"), C1_CORE, "#ddd0ae", a_dark=0.0)
    taper(c, STREAK1, color="#a48c7e", a=0.9, blur=0.6)
    taper(c, WISP1, color="#9a9088", a=0.8, blur=0.6)


def draw_hair(c):
    draw_mass(c)
    draw_locks(c)
