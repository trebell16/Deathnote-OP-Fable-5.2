"""Head of shot 38 (Light, bowed, face in deep shadow under dark hair). Draw order in the shot: draw_neck -> body (shirt, collar) -> draw_head."""
from dn import *
import skia

# ------------------------------------------------------------------------------------------ silhouette
# hair + face + neck as one dark mass. Starts at the notch of the little outer-left spike, runs clockwise over the
# crown, down the right side (thin spike, tip 1131,487; cheek lock, tip 1052,629), neck, and back up the left locks
# (C, B tip 770.5,580.5, A tip 749,517).
HAIR = path(
    "717,359! 704,389! 705,360 706,330 709,297 714,263 722,230 732,205 742.5,184 759,155 780,130 801,111 822,97 "
    "847,86 876,79 901,74 922,68 942.5,65.5 961,64 980,66 1001,71 1022,80 1047,97 1072,115 1097,136 1117.5,159 "
    "1134,184 1147,209 1157,238 1163,272 1166,305 1165,338 1161,372 1156,400 1151,425 1146,451 1139,472 1131,487! "
    "1133,462 1135,440! 1127,457 1117,476 1103,500 1090,517 1080,531 1071,547! 1067,563 1061,588 1056,610 1052,629! "
    "1049,612 1047.5,601! 1042,617 1032,638 1022,657 1013,678! 1013,770! 850,770! 801,705! 800.5,650! 802.5,640 "
    "804.5,620 801,620! 796,607.5 790,592.5 784,575 778,559! 774,570 770.5,580.5! 770,572.5 767.5,550 764,525 "
    "759,500 754.5,479! 751,500 749,517! 744,492.5 739,467.5 734,445 727.5,420 722.5,400 719,380")
# the same outline without the neck stump (for the rim line and the glow)
HAIR_RIM = ("704,389 705,360 706,330 709,297 714,263 722,230 732,205 742.5,184 759,155 780,130 801,111 822,97 "
            "847,86 876,79 901,74 922,68 942.5,65.5 961,64 980,66 1001,71 1022,80 1047,97 1072,115 1097,136 "
            "1117.5,159 1134,184 1147,209 1157,238 1163,272 1166,305 1165,338 1161,372 1156,400 1151,425 1146,451 "
            "1139,472 1131,487")

# ------------------------------------------------------------------------------------------ lit hair (left)
# the rim light reaches the outer left locks: a mauve-grey crescent along the left / top-left outline
CRESCENT = path("680,410! 680,40! 900,40! 893,92 870,112 847,136 833,160 826,180 821,210 819,232! 810,249 788,249! "
                "780,268 779,285 784,320 794,355 801,380 807,405 811,430 810,461! 795,470 786,472! 772,476 762,470 "
                "757,479! 751,500 749,520! 720,520!")
# mid-grey zone between the lit crescent and the dark interior (lock B and the hair above it)
MIDZONE = path("752,395! 800,400 812,440 808,478 800,500 792,540 786,575! 772,585! 762,520 754,479!")
# grey band along the crown (top outline), fading to the right
TOPBAND = path("893,66! 960,52 1040,62 1104,106 1146,170! 1124,192 1082,150 1030,120 980,106 930,106 890,120!")
# thin dark lines that follow the flow of the lit lock (x, y, width)
DARK_LINES = [
    "810,124,0 785,180,2.5 763,236,3 747.5,330,3 744,405,2.5 746,450,0",
    "782,177,0 760,280,2.5 754,380,3 760,430,2.5 766,455,0",
    "772.5,305,0 779,380,2.5 785,430,3 794,461,0",
    "846,104,0 815,140,2 795,172,2.5 778,215,0",
]
# darker flow stripes inside the crescent (x, y, width) and lighter ones
DARK_STRIPES = [
    "838,112,0 812,138,5 786,180,7 766,240,7 752,310,7 746,380,6 748,440,5 752,478,0",
    "872,100,0 842,128,4 815,170,5 800,215,5 792,250,0",
    "770,262,0 768,300,5 772,350,6 778,400,6 780,445,4 778,470,0",
]
LIGHT_STRIPES = [
    "815,112,0 778,145,6 748,190,8 728,250,8 716,320,6 712,370,0",
    "845,96,0 800,128,5 768,170,6 748,215,5 738,260,0",
    "738,330,0 732,380,6 736,430,7 742,470,6 747,505,0",
]

STRANDS = [
    ("860,167,0 863,197,3 876,230,4 901,263,4 932,297,0", "#45454a", 0.9),       # S1
    ("901,142,0 905,180,3 913,213,3.5 928,247,0", "#3e3e43", 0.9),               # S2a
    ("914,142,0 922,176,3 934,205,3.5 949,228,0", "#3e3e43", 0.9),               # S2b
    ("930,180,0 955,213,3 980,238,3.5 1011,261,0", "#3a3a3f", 0.9),              # S3
    ("940,118,0 967.5,139,3 992.5,158,0", "#444448", 0.8),                       # S4
    ("858,240,0 860,262,4 863,288,0", "#48484d", 0.9),                           # S5
    ("874,347,0 882,363,3 891,381,0", "#3a3a3f", 0.9),                           # S6
    ("817.5,151,0 814,197,3 820,238,5 830,263,5 855,297,0", "#4b4a4f", 0.9),     # S7 hook (inner edge of the lit zone)
    ("1040,100,0 1075,128,3 1105,160,3 1128,200,0", "#2c2c30", 0.8),             # faint strand, upper right
    ("1010,150,0 1050,200,3 1080,260,3 1100,330,0", "#232327", 0.8),
]

# ------------------------------------------------------------------------------------------ face / neck (in shadow)
# everything below the fringe line (y ~ 447) is a touch lighter and bluer than the hair
FACE = path("843,452! 900,447 1000,446 1112,450! 1103,500 1090,517 1080,531 1071,547! 1067,563 1061,588 1050,607! "
            "1042,617 1032,638 1022,657 1013,678! 1013,770! 850,770! 825,700 815,640 822,607! 826,560 838,524!")
FRINGE_SHADE = path("843,440! 1115,440! 1108,480 1060,492 1000,490 960,478 900,470 850,472!")
NOSE_SHADE = path("948,500 962,488 978,496 990,520 992,540 975,548 955,542 944,522")
NOSE_HL = "965,494,0 966,500,3 966.5,506,0"
MOUTH = "917,566,0 940,567.5,3 965,568,3.5 990,568,3 1007,567,0"
LIP_SHADE = "947,596,0 962,598,5 978,598,5 993,596,0"
# the cheek lock that hangs by the jaw on the right, and lock D (dark hair between lock B and the lit jaw strip)
LOCK_D = path("778,559! 786,520 795,490 801,501! 817.5,534 822,563 824,590 822.5,607.5! 814,585 806,584! 801,620! "
              "796,607.5 790,592.5 784,575")
# lit jaw strip J: from under the hair by the ear down to the chin point (944,657)
JAW = path("762.5,443! 770,450 776,462.5 782.5,472.5 792.5,477.5 800,487.5 812.5,502.5 825,514 840,522.5 845,535 "
           "852.5,550 865,570 880,587.5 890,597.5 910,620 930,643 944.5,656.5! 923,643 900,623 890,617.5 880,605 "
           "865,587.5 845,567.5 830,552.5 820,540 815,525 810,510 800,497.5 790,487.5 779,477.5 772.5,467.5 765,452.5")
# small lit sliver T above the strip (between two hair strands)
JAW_T = path("826,484! 834,497 840,517.5! 836,519.5 830,510 826.5,496")
# lit side of the neck N: two prongs at the top (left tip 806,584; right prong up along lock D), cut by the collar
NECK_LIT = path("806,584! 805.5,600 804.5,620 802.5,640 800.5,650! 810,660 820,675 830,687.5 857,706! 850,687.5 "
                "845,662.5 837.5,637.5 830,612.5 825,590 820,562! 821,585 822.5,607.5! 815,596")
NECK_SOFT = path("822,600 850,585 900,625 940,660 960,700 950,770 850,770 828,700")


# part of the outline that catches the rim light (for the glow behind the figure)
HAIR_GLOW = ("749,517 744,492 734,445 722,400 717,359 704,389 706,330 714,263 732,205 759,155 801,111 847,86 "
             "901,74 961,64 1022,80 1072,115")
# everything of the dark mass below the collar line belongs to the body pass (the shirt is drawn over the neck)
BELOW_COLLAR = path("800.5,650! 857,706! 888,769! 960,800! 1028,704! 1013,678! 1070,690! 1070,830! 770,830! 770,652!")


def draw_neck(c):
    """Neck stump (in shadow) with its lit left strip; the shirt collar is drawn over it."""
    fill(c, path("801,600! 825,560 950,640 1040,620! 1013,678! 1029,700! 1047,716! 1047,840! 850,840! 801,705!"), "#27282e")
    fill(c, NECK_SOFT, "#31323a", a=0.8, blur=14)
    fill(c, NECK_LIT, shader=lin((810, 590), (850, 705), ["#96959a", "#8e8d93", "#6a6b72", "#606168"], [0, 0.35, 0.8, 1.0]),
         blur=0.8)


def draw_head(c):
    c.save()
    c.clipPath(BELOW_COLLAR, skia.ClipOp.kDifference, True)
    fill(c, HAIR, "#19191a", blur=0.7)
    with clip(c, HAIR):
        # face and neck tone under the fringe
        fill(c, FACE, "#25262b", blur=2.5)
        fill(c, NECK_SOFT, "#31323a", a=0.8, blur=14)
        fill(c, FRINGE_SHADE, "#1a1a1d", a=0.7, blur=7)
        taper(c, "972,452,0 975,480,9 981,510,10 986,532,0", color="#1c1d21", a=0.7, blur=3.5)
        fill(c, NOSE_SHADE, "#1f2024", a=0.8, blur=6)
        taper(c, NOSE_HL, color="#34353a", blur=0.8)
        taper(c, MOUTH, color="#1b1c20", blur=1.0)
        taper(c, LIP_SHADE, color="#1e1f23", a=0.8, blur=2.0)
        fill(c, NECK_LIT, shader=lin((810, 590), (850, 705), ["#96959a", "#8e8d93", "#6a6b72", "#606168"],
                                     [0, 0.35, 0.8, 1.0]), blur=0.8)
        # lit hair
        fill(c, TOPBAND, "#454548", blur=11)
        fill(c, MIDZONE, "#423e44", blur=5)
        fill(c, CRESCENT, shader=lin((705, 300), (818, 285), ["#766f73", "#6a6468", "#575257", "#423e43"],
                                     [0, 0.4, 0.75, 1.0]), blur=3)
        for s in DARK_STRIPES:
            taper(c, s, color="#454045", a=0.65, blur=2.5)
        for s in LIGHT_STRIPES:
            taper(c, s, color="#8a8286", a=0.4, blur=2.5)
        for s in DARK_LINES:
            taper(c, s, color="#3a363b", a=0.85, blur=0.8)
        fill(c, LOCK_D, "#34373c", blur=1.2)
        for spec, colr, a in STRANDS:
            taper(c, spec, color=colr, a=a, blur=1.0)
        # lit jaw strip
        fill(c, JAW, "#6e6d71", blur=0.7)
        fill(c, JAW_T, "#6e6d71", blur=0.7)
    c.restore()
    # thin dark rim line along the lit outline
    stroke(c, path(HAIR_RIM, closed=False), "#3c4447", 2.2, a=0.55, blur=0.8)
