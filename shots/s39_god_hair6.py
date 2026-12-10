"""outline; the painter derives a lock's dark underside, tan body, cream core and inner streaks from the typed line. How it is built (back to front): base        NOT one cap: the crown dome, three right-hand locks (outer curtain with the tip 1129,515, middle lock with the tip 1112,541, inner lock with the tail 1068,595), the left mass with the diagonal edge down to the spike 838,541, the long lock on the neck (tip 877,645) and the two free tips at the cheek (854,355 / 858,408); every piece is its own pointed shape, drawn with a soft painted edge tone        warm brown under the crown fan, near-black right half, grey-brown lower left, the tan mass under the left clump's cream bands reading (see LEFT5 / FAN5). My reading is kept in _fan6 / _left6: crown fan F1..F9 from the whorl 862,66, small locks S1..S5, left clump rim band, S curve, L2, L3, the tan-orange DD, L4. Mine in both cases: the pale streak and the two tan tails in the lower left, dark strands in the lower-left mass, faint ribbons in the dark right half ear         only a dim crescent between the right-hand locks (rim 1110,395 #7e755d, lobe 1100,412 #807367) dark smoke; the film's painting is lighter there); edges are vector-soft, not brushed; the lower-left mass is a"""
import math

from dn import *
import skia

from . import s39_god_hair5 as h5

BASE_L, BASE_M, BASE_R = "#51432f", "#3f3628", "#2f291f"
CREAM, CREAM_D, TAN, TAN_D = "#ddd1af", "#c2b9a0", "#a39070", "#7c6c4f"

# ------------------------------------------------------------------ base pieces (closed outlines)
# the crown dome: from the whorl corner over the top, down the right side to y 300, back along the brow line
# and up the left outline (step at 770,200 where the rim band starts, the up tip 850,79)
CROWN = path(
    "862,66! 872,62 890,60 920,59.5 950,61 980,65 1010,71.5 1040,81 1065,92 1088,105 1108,119 1124,137 1138,158 "
    "1149,182 1158,208 1165,238 1169,268 1170,300! 1140,318 1100,312 1085,306 1078,296 1070,285! 1062,279 1054,274! "
    "1020,270 990,270 960,272 930,272 900,272 870,272 847,272! 835,300 800,318 765,316 750,300! 751,282 754,262 "
    "758,243 763,222 770,200! 773,190 777,176 782,162 788,148 795,135 803,123 812,112 822,103 832,95 842,87 "
    "850,79! 855,82 858,74")
# right side, three locks one over the other
R_OUT = path("1118,190 1140,200 1158,208! 1165,238 1169,268 1170,296 1169,326 1167,356 1165,385 1161,402! 1154,407 "
             "1150,420 1146,440 1142,460 1138,480 1134,497 1129,515! 1124,502 1116,472 1108,440 1104,410 1100,370 "
             "1098,320 1100,260")
R_MID = path("1096,300 1120,330 1141,402! 1139,440 1133,478 1125,508 1118,527 1112,541! 1107,527 1100,505 1094,475 "
             "1090,440 1088,400 1088,350")
R_IN = path("1066,286! 1100,300 1124,360 1128,420! 1124,462 1116,498 1107,524 1103,537! 1098,548 1090,561 1081,575 "
            "1074,586 1068,595! 1064,584 1061.5,560 1062,520 1065,480 1073,444 1084,410! 1084,398 1081,385 1086,368 "
            "1087,350 1082,330 1073,300")
# left mass: outer edge 750,300 -> diagonal -> spike tip 838,541; notch 842.5,522; the long lock down the neck;
# on the face side the free tips 858,408 and 854,355
L_MASS = path("770,200! 762,230 756,260 751,285 750,300 752,325 760,350 770,375 783,400 795,420 803,434 808,445! "
              "812,434! 818,452 824,472 830,496 835,520 838,541! 840,525 842,508! 850,500 858,488 864,478! 858,468 851,455 "
              "841,433 834,412 831,400! 829,390 827,380 827,371! 838,366 846,360 852,352! 851,340 849,320 "
              "848,300 847,272! 830,240 800,205")
# the free strand over the cheek (tip 852.5,398.5); between it and the mass a slit of cheek shows in the hair's
# shadow (835,390 #afa595), opening below into a small wedge of lit skin
FREE = path("826,366! 831,376 835,386 841,395 852.5,398.5! 849,390 845,381 841,372 838,362!")
CHEEK_SLIT = path("827,371! 831,380 835,389 840,396 846,399 851,400! 845,406 838,410 834,412! 831,400 829,390 "
                  "827,380")
L_LONG = path("846,440! 854,458 862,476 869,494 873,515 875.5,540 877,565 878,592 878,618 877,645! 875,620 "
              "872,596 868,572 862,548 856,526 850,506 843,484 838,462")
# the fringe between the eyes: the mass hangs lower there (down to the locks drawn over the eyes by the head module)
FRINGE_MID = path("880,262! 958,250! 964,269! 969,283! 973,293! 950,292 928,286! 915,290 900,282 888,270!")
# thin loose hairs that break the outline (each a typed stroke: x, y, width)
STRAYS = [
    "1140,478,3 1136,494,3.4 1132,508,2.6 1130.5,519,0.6",
    "1118,515,2 1116,528,2.6 1113.5,539,2 1112,546,0.5",
    "1104,528,2 1101,540,2.4 1098.5,549,0.5",
    "1078,572,3 1073,584,3 1069,593,2 1066.5,599,0.5",
    "1160,398,2 1158,410,2.6 1154,420,0.6",
    "829,500,3 833,518,3.4 836.5,534,2.4 838.5,545,0.5",
    "874,600,3 876,622,3 877,640,2 877.5,650,0.5",
    "846,343,2 849.5,348,2.4 852.5,352.5,1.4 854.5,355,0.4",
    "760,352,2 770,372,3 780,390,2 786,400,0.5",
]

# ------------------------------------------------------------------ tone zones inside the mass (soft)
Z_CENTRE = path("880,186 960,176 1040,196 1066,250 1010,274 900,270")        # 920,215 #332f23 / 950,220 #393027
Z_RIGHT = path("1082,150 1124,150 1160,210 1174,290 1168,390 1140,470 1110,540 1070,596 1058,520 1076,420 1086,320 "
               "1076,240")                                                    # 1120,300 #302a1e  1100,480 #26241c
Z_WARM = path("872,74 940,84 1010,110 1060,150 1076,214 1040,236 990,200 930,160 884,120")     # 930,150 #54412b
Z_LOWL = path("750,298 800,300 847,300 852,345 842,372 856,410 850,440 862,470 870,500 838,541 815,462 790,410 "
              "756,352")                                                      # 800,330 #5c5044  820,450 #483a32
# the outer lower-left lock is a reddish dark brown (752,320 #4b3527  768,350 #4d3b2e  775,375 #503d32)
Z_RED = path("750,300 766,312 782,340 791,372 801,410 813,442 802,438 788,414 773,386 761,358 752,330")
Z_TAN = path("771,200 798,196 800,250 799,292 795,328 783,347 767,340 755,318 750,300 756,260 763,228")       # under the bands
Z_LEFTUP = path("850,79 862,70 874,120 880,190 870,240 848,272 800,290 790,200 800,130 822,102")   # 860,140 #3d3429

F1 = "864,67,4 876,64.5,9 895,65,12 920,65.5,13 950,68,13 980,73,12.5 1005,79,11.5 1030,87,10.5 1055,97,9 " \
     "1078,109,7.5 1098,124,6.5 1114,141,5.5 1125,158,4 1132,172,2 1134,178,1"
F1_SLIT = "888,70.5,1 905,71.5,2.5 925,72.5,3 945,74,2.6 962,77,1"
F2 = "872,71.5,3 890,72,7 915,73.5,8.5 945,77.5,9 975,84,9 1000,92.5,8.5 1025,103.5,7.5 1050,117,6 1066,130,4 " \
     "1075.5,140,1"
F3 = "876,80,2 895,84,5 920,91,6 944,98,6 964,106.5,6 981,115,5.5 996,124,4.5 1008,132,3 1020,141.5,1"
F4 = "877,86,3 890,92,6 905,101,8 925,116,9.5 945,132,10 965,149,10 985,167,9.5 1005,186,8.5 1022,204,7 " \
     "1035,219,5 1042,230,1"
F5 = "994,110,2 1003,121,7 1015,133,10 1028,147,12 1040,161,12 1051,175,10 1059,187,7 1066,199,1"
F6 = "1001,151,2 1012,160,6 1026,172,8.5 1040,188,9 1052,206,8 1060,221,5 1064,230,1"
F7 = "955,190,2 965,195.5,8 978,204,12 992,218,13.5 1004,232,13 1014,243,10 1022,251,6 1028,258,1"
F7_HOOK = "985,200,1 990,206,5 994,213,5 997,219,1"
F8 = "876,90,2 886,104,5 898,121,6.5 911,136,6.5 924,150,6 934,160,4 942,168,1"
F9 = "882,82,2 889,91,4 897,101.5,5 905,112,4.5 910.5,121,3 914,127.5,1"
S1 = "918,173,1 922,182,5 927,192,5.5 931,200,3 933,205,1"
S2 = "908,222,1 915,233,3.5 924,246,4 931,254,2.5 936,260,1"
S3 = "876,164,1 879.5,172,3 884,181,3.5 887.5,190,1"
S4 = "961,226,1 972,238,3.5 984,249,4 1000,261,3.5 1017,269,1"
S5 = "865,202,1 870,214,5 877,230,7 884,246,7 890,258,5 896,268,1"
RIM = "850,80,1 844,87,6 836,95,8 827,104,8 818,113,7.5 810,122,7.5 802.5,132,8.5 797.5,142,8.5 793,152,9 " \
      "789.5,165,11 786,178,14 782.5,191,17 779.5,205,18.5 776.5,220,19 773,236,18.5 769.5,252,18 766,268,15 " \
      "762.5,282,11 760,294,7 758.5,305,2"
SCURVE = "838,97,3 830,106,9 823,117,12 822,128,12 827,138,11 837,149,9 850,161,7 864,173,5 874,181,3 880,187,1"
L2 = "810,151,1 806.5,160,5 802.5,172,7 799,186,8 796,200,8 793,216,9 790.5,233,11 789,250,12 788,267,12 " \
     "788,284,10 789,298,6 790.5,308,1"
L3 = "836,177,1 832,189,6 828.5,202,9.5 825,218,11 822,236,11 820,254,11 819,272,10 818.5,290,9.5 " \
     "819.5,306,8 821.5,320,7 826,332,5.5 833.5,341,3.5 842,348,1"
DD = "838,208,1 837,222,6 836.5,240,9.5 836.5,258,10.5 837.5,276,10.5 839,294,9 841.5,310,6.5 845,322,3 847.5,330,1"
L4 = "842,180,1 848,190,5 854.5,203,7 862,218,8 869,233,7.5 875.5,246,6 880.5,256,3 883,263,1"
# pale streaks in the lower left mass, faint ribbons in the dark right half
PALE = ["788,367,1 793,378,4 799,390,6.5 805,402,6.5 811,415,4 816,427,1"]
# the rim band and L2 run out below y 300 as two fading tan streaks
TAILS = ["764,296,2 766,312,6 769,328,6 773,344,3 776,354,1", "787,300,2 788,316,5 790,332,5 793,346,2"]
FAINT = ["1085,140,1 1105,170,5 1122,210,7 1134,255,7 1140,300,6 1140,345,5 1136,385,2",
         "1060,200,1 1075,235,5 1088,270,6 1098,305,5 1104,340,3 1106,365,1",
         "1140,420,1 1134,450,5 1126,480,5 1118,505,3 1112,525,1",
         "1094,440,1 1086,475,5 1079,512,5 1073,548,3 1070,575,1",
         "1150,230,1 1158,275,4 1160,320,4 1157,365,3 1154,392,1"]
# the separate right-hand locks stay readable: a darker line down each overlap
SEPS = ["1100,300,1 1102,360,3 1106,420,3.4 1114,470,3 1122,500,1",
        "1090,340,1 1089,400,3 1092,450,3.2 1099,500,3 1106,528,1"]
# dark strands inside the lower-left mass (it is streaked, not one flat tone)
LOW_STRANDS = ["778,332,1 786,352,2.6 796,376,3 806,400,2.6 814,420,1",
               "800,322,1 808,346,2.4 818,372,2.8 828,400,2.6 838,432,2.4 846,462,1",
               "822,318,1 828,338,2.2 834,356,2.4 838,372,1",
               "812,452,1 820,474,2.4 827,496,2.6 833,518,1"]
# dark partings between the locks
PARTS = ["960,78,1 990,84,2.2 1020,93,2.4 1045,105,2 1062,116,1",
         "900,80,1 925,85,2 950,91,2.2 975,100,2.2 1000,113,1",
         "800,158,1 794,180,2.4 789,205,2.6 785,228,1",
         "828,186,1 824,206,2.2 820,230,2.4 817,255,2.2 815,280,1",
         "843,196,1 842,220,2 842,250,2.2 843,280,2 846,300,1",
         ]
# the ear between the right-hand locks, deep in the hair's shadow: a dim brown shape with a slightly lighter lobe
# (1085,420 #685e4f  1095,400 #453828  1105,405 #685e4d  1090,360 #453c2f)
# (checked with 20 point colours: the area is hair-dark, 1100,375 #3e352b / 1095,385 #42382f; only the rim
# 1110,395 #7e755d and the lobe 1100,412 #807367 are light: a crescent, not a patch)
EAR_DIM = path("1088,372 1100,370 1110,376 1112,392 1106,404 1094,408 1086,398")
EAR = "1113,377,1 1114,384,4 1113.5,392,5.5 1111,400,5.5 1106.5,407,5 1101,412,4 1097,415,1"

LEFT5 = True
FAN5 = True
MASS = union(union(union(union(union(union(CROWN, R_OUT), R_MID), R_IN), L_MASS), L_LONG), FRINGE_MID)


def _shift(spec, dx, dy, k=1.0, add=0.0):
    P, C, W = pts(spec)
    return " ".join("%.1f,%.1f,%.2f" % (P[i][0] + dx, P[i][1] + dy, W[i] * k + add) for i in range(len(P)))


def _side(spec, d, k):
    """the typed centre line moved sideways by d x its own width (for the streaks inside a lock)"""
    P, C, W = pts(spec)
    out = []
    n = len(P)
    for i in range(n):
        a, b = P[max(0, i - 1)], P[min(n - 1, i + 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]
        L = math.hypot(tx, ty) or 1.0
        out.append("%.1f,%.1f,%.2f" % (P[i][0] - ty / L * d * W[i], P[i][1] + tx / L * d * W[i], max(0.3, W[i] * k)))
    return " ".join(out[1:-1]) if n > 4 else " ".join(out)


def _lock(c, spec, core, edge, tip=None, under="#231c14", ua=0.5, k=1.32, streak=True):
    """one painted lock: dark underside, tan body with a soft edge, cream core dimming to its tip, brushed streaks"""
    P, C, W = pts(spec)
    taper(c, _shift(spec, 1.6, 2.2, 1.12, 0.6), color=under, a=ua, blur=1.3)
    taper(c, _shift(spec, 0, 0, k, 0.8), color=edge, blur=1.2)
    sh = lin((P[0][0], P[0][1]), (P[-1][0], P[-1][1]), [core, core, tip or mix(core, edge, 0.6)], [0, 0.5, 1.0])
    fill(c, taper_path(_shift(spec, -0.3, -0.4, 0.86)), shader=sh, blur=0.7)
    if streak and W.max() >= 6:
        taper(c, _side(spec, 0.22, 0.16), color=edge, a=0.55, blur=0.6)
        taper(c, _side(spec, -0.2, 0.12), color=mix(core, "#ffffff", 0.35), a=0.5, blur=0.6)


def _left6(c):
    """the left clump, my own reading (kept for comparison)"""
    # ---- left clump
    _lock(c, L3, "#a5957a", "#7d6a50", under="#3a2e22")
    _lock(c, DD, "#8f745a", "#6d5641", under="#3a2e22", streak=False)
    _lock(c, L2, "#bdb298", "#8a7859", tip="#8b785c", under="#5a4a36", ua=0.45)
    _lock(c, RIM, CREAM_D, "#9a8a6c", tip="#806a57", under="#4a3b2a", ua=0.35, k=1.1)
    taper(c, "777,214,1 773,236,3 769,258,3 766,278,1", color="#8d7b5e", a=0.6, blur=1.2)
    _lock(c, SCURVE, "#c9c0a4", "#93856a")
    _lock(c, L4, "#b3a78c", "#857456")
    _lock(c, S5, "#9a846c", "#6f5d47", streak=False)
    for s in PALE:
        taper(c, s, color="#b9b0a2", a=0.9, blur=1.1)
    for s in TAILS:
        taper(c, s, color="#8b785c", a=0.6, blur=1.6)
    for s in PARTS[2:]:
        taper(c, s, color="#2a231a", a=0.6, blur=0.9)


def _fan6(c):
    """the crown fan, my own reading (kept for comparison)"""
    # ---- crown fan (back ones first)
    _lock(c, F7, "#9f8b6e", "#74624a")
    taper(c, F7_HOOK, color="#9a8669", blur=0.8)
    _lock(c, F6, "#a59273", "#77664c")
    _lock(c, F5, "#a8956f", "#79694c", tip="#7f6f55")
    _lock(c, S1, "#8e7b62", "#665543", streak=False)
    _lock(c, S2, "#847260", "#5f4f3f", streak=False)
    _lock(c, S3, "#8d8272", "#5e5245", streak=False)
    _lock(c, S4, "#a59a84", "#6f6350", streak=False)
    _lock(c, F9, "#b6aa8c", "#807153")
    _lock(c, F8, "#b9ad90", "#847557")
    _lock(c, F4, "#cfc4a4", "#93845f", tip="#a2947e")
    _lock(c, F3, "#bcae8c", "#85754f")
    _lock(c, F2, "#c9bc98", "#8d7d58", tip="#8d7f5c")
    # the top band: cream from the whorl, running out as a tan strand along the dome's edge
    P, C, W = pts(F1)
    taper(c, _shift(F1, 1.0, 2.6, 1.1, 0.6), color="#231c14", a=0.7, blur=1.3)
    taper(c, _shift(F1, 0, 0, 1.3, 0.8), color="#8d7d58", blur=1.2)
    fill(c, taper_path(_shift(F1, -0.2, -0.5, 0.88)),
         shader=lin((864, 67), (1134, 178), [CREAM, "#cdbd9a", "#a59777", "#837259", "#6a5c47"],
                    [0, 0.25, 0.5, 0.75, 1.0]), blur=0.7)
    taper(c, F1_SLIT, color="#4a3c2a", a=0.9, blur=0.6)
    taper(c, _side(F1, 0.2, 0.14), color="#a39070", a=0.5, blur=0.6)
    for s in PARTS[:2]:
        taper(c, s, color="#2a231a", a=0.6, blur=0.9)


def _left5(c):
    for spec, pal, core, side, cw in h5.CLUMP:
        h5.lock(c, spec, pal, core, side, cw, dark=h5.DK_L, a_dark=0.45)
    for spec, pal, core, side, cw in h5.LEFT:
        h5.lock(c, spec, pal, core, side, cw)
    h5.lock_shape(c, h5.U, (1.6, 0.6), ("#b8ad8c", "#aea282", "#6e6048"), h5.U_CORE, "#c4b995")
    for s in PALE:
        taper(c, s, color="#b9b0a2", a=0.9, blur=1.1)
    for s in TAILS:
        taper(c, s, color="#8b785c", a=0.6, blur=1.6)


def _fan5(c):
    for spec, pal, core, side, cw in h5.FAN:
        h5.lock(c, spec, pal, core, side, cw)
    h5.lock_shape(c, h5.H, (1.2, 2.0), ("#9c8a6e", "#978368", "#7d6b54"), h5.H_CORE, "#ab9a7e")
    taper(c, h5.H_HOOK, color="#3a2e20", a=0.9, blur=0.5)
    taper(c, h5.C0_UNDER, color=h5.DK, a=0.6, blur=0.7)
    fill(c, path(h5.C0), shader=lin((872, 64), (1132, 172), ["#e0d3b1", "#d0c09d", "#a59777", "#978870", "#6f6456"],
                                    [0, 0.30, 0.42, 0.8, 1.0]), blur=0.45)
    with clip(c, path(h5.C0)):
        fill(c, taper_path(h5.C0_CORE), shader=lin((872, 64), (1132, 172), ["#e3d7b6", "#d3c4a2", "#a89978", "#6f6456"],
                                                  [0, 0.36, 0.75, 1.0]), blur=0.9)
    taper(c, h5.C1_UNDER, color=h5.DK, a=0.6, blur=0.7)
    h5.lock_shape(c, h5.C1, (0, 0), ("#d3c4a2", "#c4b38f", "#8d7c62"), h5.C1_CORE, "#ddd0ae", a_dark=0.0)


def draw_hair(c):
    base = lin((760, 0), (1170, 0), [BASE_L, "#4a3c2b", BASE_M, BASE_R], [0, 0.4, 0.7, 1.0])
    fill(c, CHEEK_SLIT, shader=lin((0, 372), (0, 410), ["#a39989", "#b0a696", "#dcd1cc"]), blur=1.2)
    for p in (CROWN, R_OUT):                       # soft where the hair lies against the dark smoke
        fill(c, p, shader=base, blur=2.6)
    for p in (CROWN, R_MID, R_IN, L_MASS, L_LONG, FRINGE_MID, FREE):
        fill(c, p, shader=base, blur=1.3)
    for s in STRAYS:
        taper(c, s, color="#3a3026", a=0.9, blur=0.8)
    with clip(c, MASS):
        fill(c, Z_WARM, "#55432d", a=0.7, blur=9)
        fill(c, Z_CENTRE, "#393126", a=0.75, blur=10)
        fill(c, Z_RIGHT, "#2c261c", a=0.85, blur=10)
        fill(c, Z_LEFTUP, "#3f352a", a=0.6, blur=8)
        fill(c, Z_LOWL, shader=lin((0, 300), (0, 540), ["#5c5044", "#4d4037", "#463931"]), a=0.9, blur=6)
        fill(c, Z_RED, "#4f3729", a=0.8, blur=5)
        fill(c, Z_TAN, shader=lin((0, 200), (0, 346), ["#a08f72", "#917f63", "#75624a", "#5e4c3a"],
                                  [0, 0.4, 0.72, 1.0]), a=0.9, blur=5)
        for s in FAINT:
            taper(c, s, color="#40382b", a=0.4, blur=2.6)
        for s in SEPS:
            taper(c, s, color="#1d1912", a=0.4, blur=1.8)
        for s in LOW_STRANDS:
            taper(c, s, color="#2e251d", a=0.55, blur=1.0)
    (_left5 if LEFT5 else _left6)(c)
    (_fan5 if FAN5 else _fan6)(c)
    fill(c, EAR_DIM, "#463c30", a=0.7, blur=3.0)
    taper(c, EAR, color="#7e735f", a=0.8, blur=1.4)
