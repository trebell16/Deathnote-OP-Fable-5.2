"""Shot 21, Watari: the belted coat below the chest line (waist folds, belt lines, front edges, skirt)."""
from dn import *

# the big fold light across the waist: from the roll beside his left sleeve (screen right) to a point at the left
WAIST_UP = "1221,656,8 1200,656,10 1170,668,12 1133,694,12 1096,716,13 1069,725,13 1024,722,12 978,708,7 946,695,2"
WAIST_THIN = "1200,645,2 1170,647,3 1140,651,3 1103,659,1"
# the wide dim blade from the roll down to the belt
WAIST_LOW = "1232,705,5 1218,722,9 1200,742,12 1175,768,17 1157,787,18 1143,806,15 1129,823,12 1115,837,9 " \
            "1104,845,4"
# belt: a thin line above, a wide dim band below
BELT_1 = "1204,836,3 1179,843,5 1151,846,6 1109,845,6 1068,848,6 1040,850,5 1005,853,5 960,855,4 910,860,4 " \
         "860,855,3 820,843,3 785,830,2"
BELT_2 = "1195,850,3 1173,856,4 1151,862,5 1129,867,6 1109,873,7 1082,877,8 1057,880,8 1010,878,8 960,880,8 " \
         "910,885,8 860,885,7 820,880,6 780,875,4"
BELT_UP = "1204,800,2 1205,815,5 1205,830,5 1203,842,3"
# the long U: down the coat's front edge from the gap of light, along the skirt's opening, up the bright blade to
# the belt at screen right
U_CURVE = "686,820,3 698,845,5 716,875,6 730,895,6 744,912,6 764,936,6 785,958,6 800,970,6 818,984,5 860,1008,5 900,1020,5 " \
          "940,1025,6 980,1026,7 1020,1018,6 1040,1009,6 1068,998,6 1090,987,6 1112,973,7 1120,970,9 " \
          "1132,962,14 1140,948,13 1151,928,11 1165,903,10 1179,875,8 1191,853,5"
DROP = "1134,964,8 1132,992,6 1127,1014,4 1123,1034,1"
ARC_2 = "970,990,2 1010,990,4 1060,980,4 1095,965,2"
SEAM = "1200,853,2 1204,909,3 1207,964,3 1211,998,2"
SEAM_DROP = path("1207,1000! 1215,1010 1222,1035 1223,1050 1219,1064 1214,1071! 1208,1062 1205,1045 1204,1020")
SKIRT_PLANE = path("1110,985 1132,975 1132,1000 1128,1040 1125,1080 1105,1080 1108,1030")
LENS = path("900,920 930,915 960,912 1000,912 1040,915 1040,925 1010,945 970,950 935,947 910,940")
DABS = [(826, 911, 8, 5), (860, 920, 9, 5), (1068, 915, 5, 9)]
# beside the gap of light: a thin line and the bright edge running down to the belt
EDGE_THIN = "690,744,1.5 700,757,3 712,778,3 722,797,3 730,814,3 744,840,3 762,856,2.5 780,866,1"
EDGE_X = "684,775,3 690,784,7 700,795,7 712,808,7 724,820,7 736,830,7 750,845,7 765,860,6 780,872,3"
DIM_1 = "712,868,1 719,884,2.5 731,917,2.5 744,950,2.5 752,983,2 756,1002,1"
DIM_2 = "754,985,1 757,1000,2 760,1016,1"


def draw_body(c):
    fill(c, SKIRT_PLANE, "#1c1e21", blur=4)
    fill(c, LENS, "#16181a", blur=2.5)
    for (x, y, rx, ry) in DABS:
        fill(c, ellipse(x, y, rx, ry, 20), "#1e2023", blur=2.0)
    taper(c, WAIST_LOW, shader=lin((1232, 705), (1104, 845), ["#5a6068", "#30343a", "#2a2d31"], [0, 0.45, 1]),
          blur=1.6)
    taper(c, WAIST_UP, shader=lin((946, 0), (1221, 0), ["#151617", "#26282b", "#4a4e52", "#5f696e", "#6a727a"],
                                  [0, 0.23, 0.43, 0.81, 1]), blur=1.4)
    taper(c, WAIST_THIN, color="#2c3035", a=0.9, blur=1.2)
    taper(c, BELT_2, shader=lin((780, 0), (1195, 0), ["#131517", "#16181a", "#2a2d31"]), blur=1.5)
    taper(c, BELT_1, shader=lin((785, 0), (1204, 0), ["#1a1b1e", "#202225", "#45494b", "#4a4f55"],
                                [0, 0.42, 0.75, 1]), blur=1.2)
    taper(c, BELT_UP, color="#33373c", a=0.9, blur=1.2)
    taper(c, ARC_2, color="#1e2023", a=0.9, blur=1.5)
    taper(c, U_CURVE, shader=lin((684, 0), (1191, 0), ["#565c63", "#40464b", "#232528", "#74777d", "#565c63"],
                                 [0, 0.23, 0.58, 0.9, 1]), blur=1.3)
    taper(c, DROP, color="#5a6068", a=0.9, blur=1.3)
    taper(c, SEAM, color="#222428", a=0.9, blur=1.2)
    fill(c, SEAM_DROP, "#777e83", blur=1.5)
    taper(c, DIM_1, color="#30353a", a=0.9, blur=1.2)
    taper(c, DIM_2, color="#1c1e21", a=0.9, blur=1.5)
    taper(c, EDGE_THIN, color="#3a3f45", a=0.9, blur=1.0)
    taper(c, EDGE_X, color="#4b5155", a=0.95, blur=1.1)
