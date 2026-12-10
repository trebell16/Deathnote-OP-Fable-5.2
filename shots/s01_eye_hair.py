"""Shot 1, static surroundings of the eye: dark hair mass, spikes, grey strands and ribbons, and the closed lid with the skin right of it. Gradients carry a few Used by s01_eye.py. larger and darker, SPIKE_B a shade darker, the white blade PALE_R a little broader (see the comments at each; method in the NOTES of s01_eye_strands.py). Three layers, all static: draw_hair(c)   behind everything that moves (dark masses, tone zones, strands) draw_lid(c)    the closed lid and the skin right of it; drawn over the moving skin under the eye (s01_eye_under.py) and under the eye itself (s01_eye_lid.py) draw_front(c)  hair strands that stay in front of the eye and of the skin under it The strands themselves live in s01_eye_strands.py."""
from dn import *
import skia

from . import s01_eye_strands as strands

# ---------------------------------------------------------------------------------------- dark masses
# silhouette of the dark hair against the face (left arc, two spikes left of the eye, three spikes in the middle)
MASS = path("0,0! 457,0! 400,52 352,119 324,190 307,262 302,333 305,405 314,476 318,505! 330,528! "
            "345,515 358,480 370,445 378,422! 377,460 373,497 371,512! 387,487 403,447 415,397 420,368! "
            "440,392! 455,400! 470,445 500,500 548,549 600,589 657,607 721,613 766,603 806,574! "
            "862,600 880,640 889,680! 894,674 920,652 943,620 957,597 967,573 977,540 983,500 986,468! "
            "988,484 998,520 1008,560 1018,600 1026,644 1029,676! 1030,676! 1038,628 1048,588 1058,558 "
            "1062,520 1064,480 1066,448! 1072,472 1082,508 1090,540 1106,580 1118,628 1126,676 1130,708! "
            "1136,708! 1140,660 1138,600 1130,540 1122,504 1117,480! 1130,492 1146,516 1162,548 1174,580 "
            "1182,612 1190,652 1196,692 1199,724! 1215,712! 1215,1080! 0,1080!")
# out-of-focus edge of the hair on the left: a mid tone between the black hair and the grey band
EDGE_ZONE = path("385,0! 457,0! 400,52 352,119 324,190 307,262 302,333 305,405 314,476 320,512! 236,505! "
                 "222,420 218,340 222,260 236,200 262,150 300,100 340,50")
ARC_SOFT = path("460,0! 455,10 428,30 408,50 400,70 392,90 380,112 378,132 372,150 362,170 350,190 346,210 338,230 330,250 "
                "322,275 318,300! 290,300! 290,250 300,190 320,130 350,80 390,30 420,0!")
ZONES = [
    # warm base under the eye, from the brow down to the bottom edge; its left side runs along the first long strand
    (path("455,715 600,735 760,740 880,750 915,860 900,1000 880,1110 530,1110 522,1000 510,930 495,860 470,790"),
     "#2c2a28", 28, True),
    # the dark hair left of the eye, round the top of the big pale ribbon, is a shade lighter than black
    (path("300,610 380,600 440,660 430,740 360,770 300,740"), "#201d1b", 14, True),
    (path("150,60 250,120 290,300 290,520 250,700 170,740 120,600 110,400 120,200"), "#13110e", 30, True),
    (path("930,720 1060,700 1180,760 1190,900 1150,1010 1000,1030 920,950 900,820"), "#0f0e0c", 30, True),
    # the brow under the eye and the dark ribbon that carries it on to the right are dark grey, not black
    (path("478,560 500,578 492,622 490,652 540,678 578,694 640,680 700,657 722,668 650,702 578,722 520,706 470,676 "
          "430,642 426,612 452,624 470,636"), "#262324", 5, True),
    # soft light under the fan of ribbons at the lower right (it crosses the edge of the dark mass at x ~ 1210)
    (path("1225,790 1320,770 1400,790 1420,850 1380,930 1310,1010 1235,1040 1205,960 1205,860"), "#171514", 22, False),
    (path("700,728 740,700 800,680 850,672 885,690 890,740 870,790 800,800 730,790 700,760"), "#342e2e", 10, True),
]
# pinkish lit skin between the strands left of the eye (x 425..447)
SKIN_P = path("426,462! 446,470! 448,520! 447,580! 447,617! 443,632! 437,652! 428,656! 424,640! 426,600! 424,540!")
# dark core of the big spike left of the eye (the two ribbons on its right flank are strands in s01_eye_strands.LEFT_FRONT)
SPIKE_B = path("414,410! 417,440 417,480 416,520 413,548 408,575 402,600 396,625 392,650! 372,650! 372,510! "
               "380,497 386,485 392,470 398,455 406,435")

# ---------------------------------------------------------------------------------------- closed lid and skin right of it
# skin between the lower edge of the closed lid and the lid crease (LINE_F), and on to the right of the eye
UNDER_SKIN = path("503,492! 520,520! 548,549! 600,589! 657,607! 721,613! 766,603! 806,574! 812,570! 850,585 866,598! "
                  "845,625 814,636 771,640 750,651 733,655! 712,640! 693,646! 668,648.5 643,645.5 611,636.5 579,622.5 "
                  "546,602.5 530,592.5 514,582.5 500,574!")
LID0 = path("452.5,400! 485,399.5 542,420 600,440 650,460 700,487 750,518 775,538 800,560 806,574! 785,590 766,603 "
            "745,610 721,613 694,611 657,607 621,598 600,589 585,580 548,549 525,525 515,505 507,490! 501,491! "
            "495,482.5 482.5,465 470,445 460,420")
CRESCENT = path("529,608! 550,612 575,621 600,632.5 630,642 650,647 661,649! 659,653.5 640,653.5 621,651 593,644 "
                "564,631 545,620")
LEAF_SMALL = path("673,658! 685,654.5 698,653.5! 688,658.5")
LINE_F = "514,581,0.8 530,591,2.4 546,601,3 579,621,3.2 611,635,3.2 643,644,3 668,647.5,2.6 693,646,1.2"
CREASE1 = "689,501,0.6 700,506,2 712,512,2.8 737,527,3.2 760,545,2.8 775,558,1.2"
CREASE2 = "721,626,1 736,613.5,3 757,603,3.8 779,590,4 796,578,3.4 805,572.5,2"
CREASE_LEAF = path("752,534! 770,552 786,566 797,575! 780,568 764,555")
LINE_2 = "392.5,359,1 408,368,2.6 425,376,3 460,390,3 495,404,2.8 520,413,2.2 540,420,1"
SLIVER_2 = path("495,396! 510,402 525,410 540,419! 524,414 508,406")
PATCH0 = path("740,618! 760,606 780,593 800,580 812,572! 838,584 858,592! 830,594 804,600 764,610 735,622")
# white skin below the grey spike RIB_A1; its right edge is the edge of the grey band G0_BAND, its top right the
# lower edge of the moving prong (s01_eye_under.P3)
PATCH1 = path("716,664! 729,649 771,637 814,633! 830,598! 838,580! 853,581 867,584 878,588! 873,600 867,613 857,630 "
              "847,643 834,653 812,658! 790,659.5 760,661.5 730,664.5 717,666!")
# lit skin between the outer corner of the eye (the dark spur under the lid lines) and the grey prong
PATCH_C = path("812,572! 816,558 830,561 850,560 863,553! 880,553 900,556! 890,556 877,561 860,568 847,573 838,576! 838,584!")
RIB_A3 = "704,671,4 760,672,12 820,668,12 857,660,4"
RIB_A1 = path("693,649! 729,628 764,613.5 804,603 830,596! 812,606 770,621 730,640 706,652")
RIB_A2 = path("729,649! 771,637 814,633! 792,641 760,649 742,652")
G0_BAND = path("905,560! 912,577 905,600 900,620 896,640 892,663 889,680! 871,708 856,725 839,743 821,758 800,775! "
               "790,760 800,730 812,700 812,658! 834,653 847,643 857,630 867,613 873,600 880,585")
WEDGE_U = path("660,690! 680,672 700,665! 717,666.5! 760,662! 790,660! 812,658.5! 818,676! 800,694 764,716 730,726 "
               "700,727! 680,712 668,702")
G0_TOP = path("912,465! 915,483 917,507 916,523 917,537! 923,530 928,525! 925,540 918,557 912,577 906,596! "
              "893,592! 890,555! 895,543 900,527 903,507 907,483")
# (its third prong, pointing left, moves when the eye opens: s01_eye_under.P3)
# grey blades standing in the two notches between the middle spikes (they fill the notches below y ~ 585)
G1 = path("990,434! 1002,468 1014,500 1026,540 1034,572 1038,581! 1058,558! 1048,588 1038,628 1030,676! 1029,676! "
          "1026,644 1018,600 1008,560 998,520 988,484")
G2 = path("1100,426! 1106,460 1112,484 1114,502! 1122,504! 1130,540 1138,600 1140,660 1136,708! 1130,708! "
          "1126,676 1118,628 1106,580 1090,540 1090,500 1094,460")
G3 = "1150,545,4 1160,575,10 1168,610,14 1174,650,18 1178,690,20 1180,730,20 1181,770,20 1181,805,18 1179,835,12 1176,855,5"
PALE_R = "1166,584,2 1172,600,8 1181,640,11 1190,680,13 1193,700,15 1196,740,16 1197,770,16 1196,790,16 1194,810,14 1192,830,11 1190,848,3"
SPIKE_BOX = rect(936, 430, 272, 310)
S7 = path("1301,601! 1304,644 1306,700 1308,704! 1268,704! 1280,676 1290,644")

STRANDS = [
    # far left: a dark mark (everything else lives in s01_eye_strands)
    ("200,200,3 199,260,8 197,343,5", "#040403", 0.8, 4),
    # two stray dark hairs that leave the out-of-focus edge of the hair at the top left and cross the brow shadow
    ("355,137,1 366,112,3.5 380,88,4 392,70,3 401,58,1", "#383333", 0.85, 1.4),
    ("347,138,1 366,120,3 390,100,3.5 406,90,3 418,84,1", "#3d3838", 0.8, 1.4),
]


def draw_hair(c):
    """Dark hair, tone zones and the strands behind the eye. Static."""
    fill(c, EDGE_ZONE, "#2b2524", blur=12)
    fill(c, MASS, "#0b0a08")
    with clip(c, MASS):
        fill(c, SPIKE_BOX, shader=lin((0, 446), (0, 740), ["#474245", "#292528", "#1a1816", "#13110f", "#13110f00"],
                                      [0.12, 0.34, 0.56, 0.83, 1.0]), blur=6)
    fill(c, ARC_SOFT, shader=lin((297, 155), (350, 182.5), ["#141110", "#2a2524", "#4a4443", "#5c5756"], [0, 0.4, 0.8, 1.0]), blur=4)
    for zshape, zcol, zblur, zclip in ZONES:
        if zclip:
            with clip(c, MASS):
                fill(c, zshape, zcol, blur=zblur)
        else:
            fill(c, zshape, zcol, blur=zblur)
    fill(c, SKIN_P, "#675d5d", blur=2)
    # grey lock right of the eye and the blades in the notches between the spikes
    fill(c, G0_BAND, shader=lin((880, 600), (810, 760), ["#443d3d", "#3e3838", "#383232", "#2c2727"]), blur=1.5)
    fill(c, G0_TOP, shader=lin((912, 470), (880, 590), ["#8c898a", "#8a8588", "#8a8386", "#8f898a"]), blur=0.7)
    fill(c, G1, shader=lin((0, 440), (0, 690), ["#7c797c", "#6f696d", "#645f61", "#555253"], [0.12, 0.4, 0.68, 0.88]), blur=0.7)
    fill(c, G2, shader=lin((0, 430), (0, 710), ["#757172", "#5e5958", "#535353"], [0.09, 0.46, 0.89]), blur=0.7)
    strands.rib(c, G3, [57, 77, 81, 55], 2.5, 1.0, 8)
    strands.rib(c, PALE_R, [78, 121, 141, 94], 1.4, 1.0, 9)
    fill(c, S7, "#2e2a2b", blur=1.5)
    for spec, colr, a, bl in STRANDS:
        taper(c, spec, color=colr, a=a, blur=bl)
    strands.draw_back(c)


def draw_lid(c):
    """The closed lid and the skin right of it. Static; the open eye is painted over it."""
    fill(c, UNDER_SKIN, shader=lin((505, 0), (560, 0), ["#757072", "#7f7a7c", "#8a8587", "#8b8688"], [0, 0.3, 0.75, 1]))
    fill(c, LID0, shader=lin((470, 430), (760, 590), ["#c6c4c5", "#d4d1d5", "#dddbdc"]))
    fill(c, CRESCENT, "#cfcccd")
    fill(c, LEAF_SMALL, "#c9c6c7")
    fill(c, WEDGE_U, shader=lin((700, 668), (760, 715), ["#4b4546", "#474142", "#433d3e"]), blur=1.2)
    fill(c, PATCH_C, "#d2cdd1", blur=1.2)
    fill(c, PATCH0, "#d0cdce")
    fill(c, PATCH1, "#cfcccb")
    fill(c, RIB_A1, "#6e6c70")
    fill(c, RIB_A2, "#8f8b8c")
    taper(c, RIB_A3, color="#6a6566", a=0.8, blur=2)
    fill(c, CREASE_LEAF, "#9f9b9c")
    fill(c, SLIVER_2, "#c9c6c7")
    taper(c, LINE_2, color="#2a2627")
    taper(c, LINE_F, color="#3a3536")
    taper(c, CREASE1, color="#2c2829")
    taper(c, CREASE2, color="#262223")


def draw_front(c):
    """Hair in front of the eye and of the skin under it. Static."""
    fill(c, SPIKE_B, "#2a2625", blur=2)
    # this grey strand crosses in front of the lower lashes at the inner corner
    fill(c, RIB_A1, "#6e6c70", blur=0.6)
    strands.draw_front(c)
