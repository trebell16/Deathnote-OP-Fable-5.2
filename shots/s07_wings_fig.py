from dn import *
import skia


HAIR = path("893,378! 887,364 882,348 879,334 877,320 876,306 876,294 878,284! 882,277 887,272 892,268! "
            "894,262 898,257 903,252! 907,248 913,245 920,242 928,242! 932,239 938,236 945,234 952,236! "
            "958,238 966,240 974,244! 979,247 986,251 992,256! 997,261 1002,267 1007,275! 1010,282 1013,292 "
            "1015,303 1016,316 1015,330 1013,345 1010,358 1006,372 994,378!")
# the back hair hangs down behind the neck on both sides (the head is tilted back), as far as the collar
# (the sides run straight down and fade into the red shadow by y ~385: see the fade in draw_head)
BACK_HAIR_R = path("1016,330 1017,355 1018,380 1019,405 1020,432 1012,445 997,454! 993,432 991,400 992,376! "
                   "1000,360 1008,340")
BACK_HAIR_L = path("876,330 876,355 878,380 881,402 886,420 892,426! 898,420 899,400 897,378! 890,360 884,340")
# dark parts of the hair mass: (shape, colour, alpha, blur). The brow shadow is three of them: over the left
# socket, over the right socket and the band between that dips to the nose tip
HAIR_DARK = [
    ("904,256 912,252 922,253 928,257 922,262 912,263 905,261", "#2b0108", 0.8, 1.8),          # under the top-left lump
    ("925,264 935,260 948,261 960,263 966,270 962,280 954,283 950,277 945,272 940,277 935,284 927,280 922,272",
     "#280108", 0.9, 2.0),                                                                      # brow, middle
    ("962,268 972,264 982,270 988,280 990,292 984,290 976,286 968,284 963,278", "#2e010a", 0.85, 2.0),  # brow, right
    ("903,266 912,264 920,268 922,278 916,286 908,288 902,284 900,274", "#2e0109", 0.85, 2.0),          # brow, left
    ("880,340 884,334 888,346 891,360 892,374 886,366 882,354", "#2c0109", 0.7, 2.0),          # below the left edge band
    ("1000,318 1004,314 1012,318 1014,334 1011,352 1006,366 1001,360 1001,340", "#30010b", 0.6, 2.4),   # right, low
]
HAIR_LIT = [
    ("906,251 911,246 919,243 928,243 932,247 928,251 919,251 911,254", "#68000f", 0.95),      # top left, brightest
    ("931,246 934,240 940,236 947,234 954,237 957,243 953,249 944,249 936,250", "#49000d", 0.7),  # top middle
    ("957,243 963,240 971,242 978,246 984,251 978,254 968,251 960,250", "#43010c", 0.6),      # top right
    ("980,252 988,254 995,260 1002,268 1008,279 1012,292 1013,306 1011,313 1006,312 1006,296 1001,282 994,271 986,262",
     "#4c040f", 0.9),                                                                           # right outer lock
    ("968,256 976,259 984,266 990,276 994,288 996,299 991,299 987,290 982,280 975,270 968,263", "#4a030e", 0.8),
    ("892,270 895,263 900,257 905,255 907,261 903,268 898,273 893,275", "#4c000e", 0.9),       # left, second row
    ("878,288 881,280 886,275 891,276 892,284 888,290 882,292", "#47010e", 0.85),              # left, third lump
    ("878,300 882,295 887,297 888,308 887,318 883,324 879,316", "#48010e", 0.8),               # left side lock
    ("1002,318 1006,313 1012,316 1014,330 1011,344 1006,349 1003,338 1003,326", "#3f010e", 0.7),   # right, low band
    ("893,280 899,276 903,284 902,296 898,304 894,298 892,288", "#40030e", 0.7),               # left inner lock
]
# dark gaps between the lumps and locks: "x,y,w ..."
HAIR_GAPS = [
    "930,241,0.5 931,246,1.4 932,251,0.5", "955,238,0.5 956,244,1.4 956,250,0.5",
    "904,252,0.5 906,257,1.4 909,262,0.5", "892,269,0.5 891,274,1.4 891,280,0.5",
    "976,250,1 986,257,3.2 995,268,3.6 1001,280,3.2 1004,292,1.5",          # between the two right-hand locks
    "889,278,0.5 890,290,1.8 891,304,1.8 891,314,0.5",                      # left side striations
    "896,272,0.4 895,284,1.4 896,296,0.4", "883,292,0.4 883,304,1.2 884,318,0.4",
]
# eye sockets: a dim band right above each cheek edge (the closed eyes lie in it, lost in the shade)
SOCKET_L = path("903,304 904,296 910,291 919,289 929,289 934,292 931,297 922,299 912,300")
SOCKET_R = path("958,297 961,291 969,288 979,289 988,293 994,303 986,301 973,299")
# the lit face from below. Clockwise from the top left: cheek edge, (nose base), right cheek, the right side down
# to the jaw corner, the chin arch, the left jaw corner, then up the bulging left side
FACE = path("899,313 903,308 908,304 915,301 923,299 931,297! 958,297! 968,298 978,299 986,301 992,304 996,310 "
            "995,318 996,326 999,333 999,345 999,356 998,366 995,374 990,378! 985,372 980,365 974,358 967,353 "
            "959,349 950,347 940,347 930,349 921,353 913,359 906,367 901,374 897,378! 897,366 899,352 899,340 "
            "899,326")
# left of the cheek edge: three lit strands slanting up and out (\ \ \) with dark hair between them, the lowest
# one running into the pale band along the jaw; two small fringe points hang over the cheek's top left corner
# (each is a lit tooth on the cheek edge: flat on top, slanted underneath, its tip up and out)
SLIVERS = [
    "900,316.5! 890,318! 894,322 900,326.5!",
    "900,331! 886,332.5! 890,337 895,341 900,343.5!",
    "900,345.5! 889,347! 893,351 900,355.5!",
    "899,358! 891,360! 894,364 898,368!",
]
SLIVER_TIPS = ["899,317.2,0.5 894,317.8,1.4 890,318.3,0.8", "899,331.6,0.5 892,332.4,1.6 886,333,0.8",
               "899,346,0.5 894,346.8,1.4 889,347.4,0.8"]
FRINGE_PTS = ["902,300,3 904,306,2.2 905,312,0.4", "911,298,2.6 913,303,1.8 914,307,0.4"]
EDGE_R = "995,318,0.5 996,326,1.4 998.5,334,2 999,346,2 998.5,358,1.6 997,367,0.5"
# nose from below: the tip at the top, lit legs down to the nostril wings, dark between them at the base
NOSE = path("945,275! 951,285 958,297! 931,297! 939,285")
NOSE_BASE = path("945,283 950,289 954,296! 936,296! 940,289")
NOSTRIL = ellipse(947, 292.5, 4.2, 2.6)
NOSE_LEG_L = "931,297,1.2 935,291,2.8 940,283,3 945,275.5,1.6"
NOSE_LEG_R = "945,275.5,1.6 950,283,2.6 954,290,2.6 958,297,1.2"
UNDER_NOSE = path("931,297! 958,297! 954,303 946,305 937,303")
# mouth: the upper lip seen from below is a flat ^, faint on the left and dark on the right; the shade under
# the lower lip below it
MOUTH = "953,308,1.4 957,311,4 962,316,4.2 967,321,1.4"
MOUTH_L = "920,313.5,0.6 929,311.5,1.6 938,309.5,1.8 947,307.5,1.4 953,308,1.4"
LIP_SHADE = path("937,322.5 941,320.5 947,320 952,322 957,326 951,327.5 944,327.5 939,326")
UPPER_PLANE = path("899,313! 908,304 931,297! 958,297! 996,310! 996,316 975,311 950,307 925,310 899,319")
# shadow under the jaw (arch) and the stripe of shade down the right side of the neck
UNDERJAW = path("897,378! 901,374 906,367 913,359 921,353 930,349 940,347 950,347 959,349 967,353 974,358 980,365 "
                "985,372 990,378! 991,392! 976,396 962,392 950,389 940,390 930,392 920,393 910,392 900,388 897,384")
UNDERJAW_DEEP = path("900,378 906,370 912,372 918,380 924,388 920,392 910,391 902,386")
NECK_SHADE = path("958,390! 976,396 978,399! 976,410 975,422 974,434 972,446! 969,438 966,425 963,412 961,400")

# ------------------------------------------------------------------------------------------------ shirt
BODY = path("845,488! 818,489 800,493 782,498 763,502 747,506 734,511 726,518 721,528 718,539 714,552 709,568 703,584 "
            "699,594 698,604! 692,620 682,639 671,657 663,673 658,689 650,712 640,740! 700,760 740,800 727,833 "
            "720,860 723,900 730,950 740,1100! 1180,1100! 1183,933 1180,900 1167,867 1140,833 1120,800 1150,760! "
            "1235,730! 1222,707 1215,686 1209,670 1201,655 1193,639 1185,620 1179,605 1173,589 1169,573 1167,557 "
            "1165,542 1164,534 1159,526 1151,518 1138,511 1119,502 1104,498 1090,497 1070,490 1057,485 1047,479 "
            "1038,487 1030,495! 1000,446! 898,446! 867,470")
_SHIRT_YS = [440, 530, 700, 850, 950]
_SHIRT = ["#8e1237", "#861034", "#4b0a20", "#1b030c", "#050201"]

# neck running down into the open collar (lit skin), ending in a V
NECK = path("896,376! 898,388 899,408 901,430 902,441 899,464 897,482 903,493 917,499 934,507 947,514 953,522! 963,518 "
            "974,507 984,497 997,478! 994,460 991,440 990,420 990,400 990,378!")
# collar: left leaf (lit, seen flat) with the rolled stand running from it down to the V; right leaf in shade,
# seen edge-on, with a lit strip along its front edge
COLLAR_L = path("892,424 870,438 861,451 851,466 837,479! 849,493 861,509 866,512! 872,499 878,485 884,466 889,445 892,426!")
STAND_L = "893,427,3 895,445,5 892,466,5.5 889,484,6 895,497,6.5 909,508,7 928,515,7 942,525,6 950,534,3"
COLLAR_R = path("1018,433! 1030,441 1042,449 1055,457 1067,467 1078,476 1086,485! 1076,490 1059,482 1049,478! 1034,487 "
                "1026,493 1017,495! 1005,486 1001,478 1007,466 1010,452")
STRIP_R = "1018,433,1.5 1009,443,3.5 1000,450,4 998,454,3"
LIT_R = "1004,455,1 1009,456,1.8 1007,470,1.8 1001,480,1.6 988,492,0.8"

# shadow shapes (cel tones) on the shirt
SH_ARMPIT_L = path("781,600 786,618 785,640 780,662 778,690 782,720 790,750! 830,760! 822,720 812,690 806,660 800,640 796,620 790,604")
SH_ARMPIT_R = path("1114,594 1125,620 1135,647 1140,673 1138,699 1140,740! 1098,740! 1088,699 1083,663 1088,636 1098,599")
SH_BELLY = path("956,684 977,689 998,699 1017,710! 1000,716 975,712 955,702 946,692")

# fold and seam lines: "x,y,w ..." tapered ink
FOLDS = [
    "739,520,1 746,534,2.5 754,549,3 760,565,3 766,581,3.5 772,594,4 776,598,1.5",            # left armhole seam
    "699,605,2 707,594,2 717,580,0.5",                                                         # nick on the left sleeve
    "779,536,0.5 780,557,2 782,578,2.2 784,599,2.5 787,618,3 784,636,3 780,655,2",             # sleeve / torso line
    "805,565,0.5 818,568,2 834,570,0.5",                                                       # short chest fold
    "792,639,1 797,620,2.5 805,607,3 813,598,3 829,592,3 850,589,3 874,588,3 892,584,3 908,581,3 924,582,2.5 937,586,1",
    "874,602,0.5 900,598,2 926,598,2 947,599,0.5",                                             # under the chest arc
    "933,539,2 929,547,3 932,560,3 937,573,3.5 939,581,1.5",                                   # placket top
    "935,610,0.5 928,630,2 924,642,2.5 926,663,2.5 929,684,2 931,705,0.5",                     # placket
    "750,642,0.5 742,658,2 729,676,0.5", "763,639,0.5 760,651,2 755,663,0.5",                  # left sleeve creases
    "1140,539,1 1133,552,2.5 1126,565,3 1119,578,3 1114,592,3.5 1112,605,1.5",                 # right armhole seam
    "1159,560,0.5 1151,573,2.2 1143,586,2.5 1138,599,2.5 1133,615,0.5",                        # right sleeve fold
    "1154,605,0.5 1140,626,2.2 1133,647,0.5",
    "1080,539,0.3 1062,547,1.4 1040,557,1.4 1022,568,0.3",                                     # soft chest fold
    "1067,570,0.5 1051,584,2.5 1030,594,3 1009,602,3 983,610,2.5 959,614,0.5",                 # strong diagonal fold
    "946,631,0.5 969,624,2.2 996,620,2.5 1014,626,2.2 1022,634,0.5",                           # arch under it
    "956,684,0.5 977,689,2.5 998,699,2.5 1017,710,0.5",                                        # stomach fold
    "930,557,0.5 935,568,1.8 940,578,0.5",
]
COLLAR_LINES = [
    "892,432,0.5 886,455,1.6 879,478,1.8 872,499,1.5 866,512,0.8",                             # leaf / stand fold, left
    "879,478,0.5 881,495,2 892,507,2.2 909,516,2.2 928,520,2.2 942,530,2 950,537,1",           # under the stand
    "902,441,1 899,464,2 897,482,2.2 903,493,2.2 917,499,2.2 934,507,2.2 947,514,2 955,517,1", # stand / skin
    "837,479,0.8 849,493,1.6 861,509,2 866,512,1",                                             # leaf's lower edge
    "997,478,1 984,497,2.5 974,507,2.5 963,518,2.5 953,528,2.5 942,539,2.5 934,547,2.5 930,555,1.5",   # right front edge
    "1021,437,0.5 1022,457,1.8 1017,478,1.8 1015,493,0.5", "1011,457,0.5 1013,478,1.5 1014,490,0.5",
]
NECK_LINES = [
    "913,422,1 922,447,2.2 928,464,2.2 930,475,1",                                             # tendon
    "960,462,1 962,470,2 963,478,1",                                                           # pit of the throat
]


def _vgrad(ys, cols):
    y0, y1 = ys[0], ys[-1]
    return lin((0, y0), (0, y1), cols, [(y - y0) / float(y1 - y0) for y in ys])


def _wider(spec, k):
    P, C, E = pts(spec)
    return P, C, E * k


def draw_shirt(c):
    fill(c, BODY, shader=_vgrad(_SHIRT_YS, _SHIRT), blur=0.8)
    with clip(c, BODY):
        fill(c, SH_ARMPIT_L, "#3a0518", a=0.55, blur=5)
        fill(c, SH_ARMPIT_R, "#3a0216", a=0.75, blur=5)
        fill(c, SH_BELLY, "#2c0412", a=0.6, blur=3)
        for s in FOLDS:                     # a soft wide shade under every fold, then the line itself
            taper(c, _wider(s, 2.6), color="#4a0a22", a=0.32, blur=2.2)
            taper(c, _wider(s, 1.25), color="#4a0a22", a=0.8, blur=1.1)
    fill(c, NECK, "#8f072a", blur=0.7)
    fill(c, NECK_SHADE, "#5e071c", blur=1.4)
    fill(c, COLLAR_R, "#6e0a26", blur=1.8)
    fill(c, COLLAR_L, "#87173a", blur=0.7)
    taper(c, STAND_L, color="#881539", blur=0.9)
    taper(c, STRIP_R, color="#a03056", blur=0.7)
    taper(c, LIT_R, color="#8c2046", a=0.8, blur=0.7)
    for s in COLLAR_LINES:
        taper(c, s, color="#4a0820", a=0.9, blur=0.8)
    for s in NECK_LINES:
        taper(c, s, color="#5a061a", a=0.9, blur=0.8)


HAIR_ALL = union(union(HAIR, BACK_HAIR_L), BACK_HAIR_R)


def draw_head(c):
    fill(c, HAIR_ALL, "#34020a", blur=2.0)
    with clip(c, HAIR_ALL):
        for s, colr, al, bl in HAIR_DARK:
            fill(c, s, colr, a=al, blur=bl)
        for s, colr, al in HAIR_LIT:
            fill(c, s, colr, a=al, blur=1.4)
        for s in HAIR_GAPS:
            taper(c, s, color="#27020a", a=0.7, blur=1.2)
        # the hair's sides lose their light going down and end up as dark as the red shadow behind
        fill(c, rect(850, 320, 200, 150), shader=lin((0, 328), (0, 388), ["#29020b00", "#29020bff"]))
    fill(c, SOCKET_L, "#480618", a=0.9, blur=1.6)
    fill(c, SOCKET_R, "#420413", a=0.9, blur=1.6)
    fill(c, UNDERJAW, "#5a061a", blur=0.9)
    with clip(c, UNDERJAW):
        fill(c, UNDERJAW_DEEP, "#4c0618", a=0.6, blur=2.5)
    fill(c, FACE, "#9a062c", blur=1.3)
    for s in SLIVERS:
        fill(c, s, "#930a2c", blur=1.0)
    for s in SLIVER_TIPS:
        taper(c, s, color="#a02a44", a=0.7, blur=0.8)
    with clip(c, FACE):
        fill(c, UPPER_PLANE, "#860828", a=0.5, blur=3.0)
        taper(c, EDGE_R, color="#74091f", a=0.7, blur=1.0)
    for s in FRINGE_PTS:
        taper(c, s, color="#3a0612", a=0.75, blur=1.0)
    fill(c, UNDER_NOSE, "#790421", a=0.8, blur=1.6)
    fill(c, NOSE, "#5e0619", blur=0.9)
    fill(c, NOSE_BASE, "#440712", blur=1.2)
    fill(c, NOSTRIL, "#3a0a12", a=0.9, blur=1.0)
    taper(c, NOSE_LEG_L, color="#701a2c", blur=0.7)
    taper(c, NOSE_LEG_R, color="#641226", blur=0.7)
    taper(c, MOUTH, color="#56011a", blur=0.8)
    taper(c, MOUTH_L, color="#7c0624", a=0.8, blur=0.7)
    fill(c, LIP_SHADE, "#6a0320", a=0.9, blur=1.0)


def draw_figure(c):
    draw_shirt(c)
    draw_head(c)
