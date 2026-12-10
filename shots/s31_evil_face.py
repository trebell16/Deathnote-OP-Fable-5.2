"""camera. draw_lit(c, k): k = 0 is the drawing of 3288..3302, k = 1 the slightly narrowed glare of 3303..3313 (brows and upper lids a few px lower towards the nose). cheeks is two hard-edged pale shapes below the eyes (LIT_L, LIT_R), the nose stays a shadow band between them. Each eye is a ladder of stripes, top to bottom: (left eye only) a light strip along the top of the brow, brow (dark olive band falling to the nose), pale strip / leaf under it, crease stripe, upper lash band with its dark root at the outer corner, pale lid wedge, eye white (almond, outer corner high), red iris with a pale bite on its light side and a small highlight, lower lash line, dark leaves under the eye. iris #ea5e5f, bite #fddabc, light strip above the brow #cfd2a8, leaves under the eye #a9b08c, lit cheek #edefbf..#fbfed9."""
from dn import *
import skia

BROW = "#8b8e67"
LID = "#c2c394"
LASH = "#8f9169"
WHITE = "#e9e8bf"
LINE = "#8f9270"

# ------------------------------------------------------------------------------------------ left eye (viewer's left)
BROW_L = ("455,580! 500,598 540,614 580,630 620,648 660,664 700,682 740,698 780,716 820,736 860,756 882,775! "
          "879,795! 860,780 820,758 780,738 740,718 700,700 660,682 620,664 580,648 540,630 500,612 470,598 455,588!")
# light strip of lit skin lying along the top of the brow
ABOVE_L = path("560,612! 620,618 693,636 760,650 810,668 842,700 852,735 866,758! 860,756 820,736 780,716 740,698 700,682 "
               "660,664 620,648 580,630")
# pale strip under the brow: the leaf at the outer end, then a narrow band down to the inner corner
STRIP_L = ("432,662! 480,640 520,632 560,633 600,642 620,664! 660,682 700,700 740,718 780,738 820,758 850,778! "
           "835,784! 800,766 760,746 720,726 680,708 640,692 600,678 560,668 520,662 480,660")
CREASE_L = "470,661,2 520,663,3 560,669,4 600,680,7 640,696,10 680,714,11 720,732,11 760,752,10 795,772,7 815,792,2"
ROOT_L = "468,680! 500,672 540,668 580,672 610,682 625,700! 622,715 613,707 560,707 523,711! 505,700 485,690"
CORNER_L = "490,688,5 510,700,8 528,718,8 540,742,7 556,765,5 580,790,2"
OUTLINE_L = "490,741,1 505,756,3 523,769,3 551,787,2 584,806,1"
WEDGE_L = "523,711! 560,707 613,707 622,715! 640,726 613,729 580,729 556,731 543,737!"
LASHB_L = ("621,714! 650,718 694,728 730,742 765,758 795,776 812,800! 800,812! 785,792 768,780 752,786! 743,772 722,756 "
           "694,741 650,733 625,729!")
WHITE_L = path("543,737! 556,731 580,729 613,729 650,733 694,741 722,756 743,772 752,786! 743,797 720,811 679,820 "
               "629,815 593,797 561,770")
IRIS_L = path("599,757 612,748 631,744 661,747 682,762 697,784 697,797 684,811 652,818 625,815 606,808 590,795 "
              "587,778! 604,782 622,781! 622,772 610,764!")
LOW_L = "511,761,1 543,784,3.5 584,809,5 629,824,5 679,829,5 720,824,4 756,815,1"
UNDER_L_LEAF = path("734,848! 770,838 815,842! 790,856 750,858")
LEAVES_UL = [("738,862 780,848 825,845! 800,858 760,868", "#a9b08c"), ("700,838 740,829 779,827! 750,838", "#b0b48c")]
SPIKES_L = ["743,770,5 772,788,5 802,804,0.5", "738,784,4 763,802,4 788,818,0.5"]
INNER_L = ["879,795,3 895,786,3 908,778,2.5 920,770,0.5", "906,811,0.5 920,797,2.5 934,783,0.5",
           "884,733,0.5 910,726,2.5 940,718,0.5"]
FROWN_L = ["882,792,4 905,782,3 927,766,2.5 948,735,2.5 955,709,2 943,694,0.5", "917,796,1 942,760,2.5 950,740,1"]

# ------------------------------------------------------------------------------------------ right eye
BROW_R = ("1088,746! 1100,738 1130,726 1167,711 1203,696 1238,680 1274,664 1310,649 1345,633 1381,615 1410,598 "
          "1437,578! 1444,600! 1417,618 1381,636 1345,654 1310,670 1274,686 1238,702 1203,717 1178,728 1160,742 "
          "1152,758! 1130,762 1108,758")
LID_R = ("1100,745! 1160,738 1203,715 1238,698 1274,680 1310,664! 1345,662 1399,658 1453,660 1489,668! 1460,672 "
         "1420,676 1381,680 1345,686 1310,696 1274,710 1238,730 1210,750 1180,772 1160,788!")
CREASE_R = "1299,668! 1345,654 1399,645 1453,643 1489,652 1512,663! 1489,664 1453,655 1399,657 1345,666 1305,676!"
LASH_R = ("1161,790! 1195,766 1230,742 1260,722 1288,706 1336,686 1389,680 1420,684 1440,694 1456,712 1458,730! 1448,753! "
          "1436,740 1428,722 1416,708 1400,700 1384,698 1336,701 1294,719 1268,736 1245,756 1225,774 1200,790 1175,797!")
WHITE_R = path("1205,792! 1225,776 1245,758 1268,738 1294,721 1336,703 1384,700 1406,708 1415,722 1417,738! 1408,756 1385,772 "
               "1350,788 1310,798 1270,801 1238,798")
CORNER_R = path("1408,712 1420,716 1436,740 1440,748 1426,760 1408,758 1417,738 1415,722")
CORNER_R_LINE = "1408,710,1 1418,726,2.5 1420,742,2.5 1410,758,1"
IRIS_R = path("1271,767 1280,745 1300,730 1328,723 1352,724 1369,732! 1352,746 1344,758! 1362,760 1378,757! 1368,774 "
              "1352,788 1332,797 1312,799 1290,792 1275,780")
LOW_R = "1203,795,1 1238,802,4 1274,806,5 1310,804,5 1345,795,5 1381,779,4.5 1417,758,4 1445,738,2"
UNDER_R_LEAF = path("1178,826! 1221,820 1260,825 1290,830! 1255,836 1215,836")
WRINKLES_R = ["1074,733,0.5 1086,750,3 1092,765,3 1081,790,0.5", "1110,768,0.5 1104,790,3 1096,811,2.5 1074,836,0.5",
              "1131,797,0.5 1112,818,3 1096,833,2.5 1071,879,0.5", "1099,844,0.5 1086,853,2 1074,861,0.5"]

# ------------------------------------------------------------------------------------------ nose bridge, lit skin
NOSE_LINES = ["936,768,0.5 950,800,3 957,850,3 960,920,2.5 962,1000,0.5", "1062,845,1 1055,880,3 1056,915,3 1053,940,0.5"]
# lit skin of the lower face, hard-edged against the shadow the hair throws over eyes and nose: the left cheek (the
# shadow under the eye hangs into it as a tab, tip 820,931) and the right cheek up to the long strand at the right
LIT_L = path("461,804! 507,801 558,817 599,843 645,868 697,881 738,878 763,889 789,909 820,931! 840,919 866,899 886,878! "
             "883,858 890,845 902,828! 922,817 943,808! 946,830 943,853 953,909 958,971 966,1200! 530,1200! 497,1027 "
             "476,955 456,894 448,832!")
LIT_R = path("1056,845! 1100,860 1154,861 1205,858 1256,858 1308,855 1359,843 1400,827 1436,807 1461,786 1492,760 1513,740 "
             "1548,741! 1590,728! 1548,860 1510,977 1437,1200! 1038,1200! 1044,945 1051,880")
LIT = lin((0, 800), (0, 1080), ["#e8ecbb", "#eef2c1", "#fbfed9", "#fdfee0"], [0, 0.2, 0.55, 1.0])

BG = lin((0, 0), (0, 1080), ["#292817", "#5a5837", "#817f5a", "#bec396", "#e1ebc0"], [0, 0.28, 0.37, 0.74, 1.0])


def bg(c):
    """Vertical ramp: dark olive hair at the top, the shadowed face below it."""
    c.drawRect(skia.Rect.MakeLTRB(-500, -500, 2420, 1580), paint(shader=BG))


def _shift(spec, dx, dy):
    P, C, E = pts(spec)
    return P + (dx, dy), C, E


def _ball(c, white, iris, bite, hl, glow):
    fill(c, white, WHITE, blur=1.2)
    with clip(c, white):
        fill(c, circle(glow[0], glow[1], 62), shader=rad(glow, 62, ["#f8d2b0cc", "#f6dab800"]))
        fill(c, iris, shader=rad((glow[0], glow[1] - 6), 60, ["#f0625e", "#ea5a5a", "#d24a4c"], [0, 0.6, 1.0]), blur=0.9)
        fill(c, ellipse(bite[0], bite[1], bite[2], bite[3], bite[4]), "#fde0c4", a=0.55, blur=2.5)
        stroke(c, iris, "#7a3a34", 2.2, a=0.55, closed=True, blur=0.8)
        fill(c, ellipse(hl[0], hl[1], hl[2], hl[3], hl[4]), "#fff3e6", blur=0.8)


def face(c, k=0.0):
    d = 9.0 * k                                   # the narrowed glare: upper lids about 9 px lower, brows 4
    fill(c, LIT_L, shader=LIT, blur=2.2)
    fill(c, LIT_R, shader=LIT, blur=2.2)
    # ---- left eye
    fill(c, ABOVE_L, "#cfd2a8", blur=3)
    fill(c, path(_shift(STRIP_L, 0.4 * d, 0.6 * d)), "#c7c99b", blur=1.5)
    taper(c, _shift(CREASE_L, 0.4 * d, 0.8 * d), color="#a4a77f", blur=1.4)
    for spec, colr in LEAVES_UL:
        fill(c, path(spec), colr, blur=2.2)
    taper(c, OUTLINE_L, color="#989a74", blur=1.0)
    _ball(c, WHITE_L, IRIS_L, (603, 773, 14, 7, 12), (688, 797, 10.5, 5.5, -8), (640, 782))
    taper(c, LOW_L, color=LINE, blur=1.0)
    fill(c, path(_shift(WEDGE_L, 0.3 * d, 0.5 * d)), "#bcbd97", blur=1.3)
    fill(c, path(_shift(ROOT_L, 0.3 * d, 0.6 * d)), BROW, blur=1.3)
    taper(c, _shift(CORNER_L, 0.2 * d, 0.5 * d), color=BROW, blur=1.1)
    fill(c, path(_shift(LASHB_L, 0.4 * d, d)), BROW, blur=1.2)
    for s in SPIKES_L:
        taper(c, s, color="#8a8d68", blur=1.0)
    fill(c, path(_shift(BROW_L, 0.4 * d, 0.45 * d)), BROW, blur=1.3)
    # ---- right eye
    fill(c, UNDER_R_LEAF, "#a2a87a", blur=2.5)
    fill(c, path(_shift(LID_R, -0.4 * d, 0.6 * d)), LID, blur=1.6)
    fill(c, path(CREASE_R), "#9da073", blur=1.3)
    fill(c, CORNER_R, "#c6c89c", blur=1.5)
    _ball(c, WHITE_R, IRIS_R, (1362, 749, 12, 7, -8), (1296, 774, 14, 10, -15), (1322, 760))
    taper(c, LOW_R, color=LINE, blur=1.0)
    taper(c, CORNER_R_LINE, color=LINE, blur=1.0)
    fill(c, path(_shift(LASH_R, -0.4 * d, d)), BROW, blur=1.2)
    fill(c, path(_shift(BROW_R, -0.4 * d, 0.45 * d)), BROW, blur=1.3)
    # the irises glow: a soft red halo over whites and lids
    with glow_layer(c, 16, a=0.4):
        fill(c, IRIS_L, "#e8504e")
        fill(c, IRIS_R, "#e8504e")
    # ---- lines: frown, wrinkles, nose
    for s in FROWN_L + INNER_L + WRINKLES_R + NOSE_LINES:
        taper(c, s, color=LINE, blur=1.1)


def draw_lit(c, k=0.0, g=0.0):
    """k: narrowed glare 0..1; g: fall of the fringe 0..1 (s31_evil_hair.draw_hair)."""
    from .s31_evil_hair import draw_hair, draw_hair_back
    bg(c)
    draw_hair_back(c)
    face(c, k)
    draw_hair(c, k, g)
