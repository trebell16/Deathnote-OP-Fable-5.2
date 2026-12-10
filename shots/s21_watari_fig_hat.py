"""Shot 21, Watari: the hat, the turned-up collar, the notched lapels, the chest line and the buttons."""
from dn import *

# --------------------------------------------------------------------------------------------- hat
# whole hat: crown (left ridge tip, over the top, down the right), brim back right edge, right corner, front edge
# down to the dip in the middle, up the front left edge, left corner, back left edge
HAT = path(
    "832,86! 830,70 836,56 846,45! 856,34 868,22 880,10 890,2 900,-6 916,-14 935,-19 955,-20 973,-17 991,-8 1004,6 "
    "1020,20 1038,32 1054,45 1063,57 1069,72! "
    "1092,86 1117,104 1142,129 1167,158 1182,182 1187,197 1185,214 1179,238! 1163,265 1152,279 1130,305 "
    "1117,316 1075,348 1033,371 992,394 962,414 944,425! 925,416 908,405 867,373 825,343 800,321 778,299 "
    "756,274 742,253! 733,230 725,205 723,186 731,169 757,143 783,118 808,99 825,90")
# the crown as one mass standing on the brim
CROWN = path(
    "832,86! 830,70 836,56 846,45! 856,34 868,22 880,10 890,2 900,-6 916,-14 935,-19 955,-20 973,-17 991,-8 1004,6 "
    "1020,20 1038,32 1054,45 1063,57 1069,72! 1080,100 1092,138 1100,167 1106,196 1106,228 1090,256 1055,280 "
    "1010,294 965,298 940,292 912,292 890,284 868,264 850,242 834,222 824,200 821,165 824,125 828,100")
# lit top of the brim on the left (between its back edge and the crown), fading towards the front
BRIM_TOP_L = path("723,186 731,169 757,143 783,118 808,99 830,88 826,125 822,165 825,203 836,226 852,246 852,280 "
                  "836,312 806,318 778,296 756,272 742,251 733,228 725,205")
BRIM_FRONT_L = path("756,272 778,296 806,318 836,312 852,280 870,290 905,298 932,292 940,300 942,340 944,424 "
                    "925,416 908,405 867,373 825,343 800,321")
BRIM_R = path("1069,74 1092,88 1117,106 1142,131 1167,160 1182,184 1186,198 1178,238 1160,268 1132,302 1118,272 "
              "1110,236 1106,196 1100,167 1092,138 1080,100")
# the crown's lit left side, the dark front-left wall, the dent of the top
CROWN_WALL_L = path("846,45 838,56 831,70 829,90 825,125 821,165 823,205 832,236 848,258 858,246 853,220 852,190 "
                    "856,160 864,138 858,110 854,80 852,56")
CROWN_LEAF = path("866,138 858,160 853,190 855,220 862,248 876,270 892,280 900,268 905,240 906,210 900,180 890,158 "
                  "878,144")
# the softly lit strip of the front wall between the leaf and the crease
CROWN_STRIP = path("900,172 912,184 922,196 928,212 934,235 937,258 928,282 912,288 902,270 908,240 908,210")
RIDGE_OUT_L = "850,43,2 842,54,4 835,68,5 832,84,5 827,120,5 823,160,5 822,198,4 826,225,2"
RIDGE_TIP = "850,43,2 842,54,4.5 835,68,5 832,84,4 836,92,2"          # its bright upper end
RIDGE_V_L = "838,80,3 848,96,4 859,110,5 872,125,5 885,140,6 899,157,6.5 912,173,7 923,188,8"
RIDGE_V_R = "923,188,8 951,179,6 976,167,5 1000,151,4 1025,130,4 1042,109,3 1051,95,2 1055,84,1"
CREASE = "923,188,7 929,208,5 938,233,4.5 943,258,4 939,280,3 931,300,1"
# two pale wedges on the right collar's inner side, just under the brim
WEDGE_R1 = poly("1119,308 1128,304 1126,322 1123,343 1117,362 1114,345 1115,324")
WEDGE_R2 = poly("1135,300 1145,296 1143,320 1140,335 1135,347 1133,326")
CROWN_FOOT = "826,214,3 838,243,5 860,266,6 888,283,6 915,292,5 940,294,4 990,297,4 1040,286,4 1085,260,3 1104,234,2"
STREAK_R = "1090,128,2 1096,142,4 1102,156,4 1106,170,2"
# the brim's top on the left is darker towards the crown: the edge of that shade runs down the brim
BRIM_SHADE_L = path("816,150 826,125 822,165 825,203 836,226 852,246 852,280 836,312 815,300 800,270 791,247 "
                    "800,210 808,180")
# the pale rim line round the brim's edge
RIM_FRONT_L = "725,185,3 726,203,6 734,228,7 743,251,6 758,273,5 780,298,4.5 802,320,4.5 827,342,4.5 " \
              "868,372,4 909,404,4 928,416,3.5 943,423,3"
RIM_FRONT_R = "943,423,3 962,413,3.5 992,393,3.5 1033,370,3.5 1075,347,4 1117,315,4.5 1130,304,4.5 " \
              "1151,278,4.5 1162,264,4.5 1177,238,4 1183,214,3 1185,198,2"
RIM_BACK_L = "725,185,2 733,170,3 758,145,3 784,120,3 809,101,3 828,91,2"
RIM_BACK_R = "1071,76,1 1092,89,2 1116,107,2.5 1141,132,2.5 1165,160,2.5 1180,184,2.5 1185,198,2"
# two small pale planes of the face under the brim's front edge
GLINT_1 = poly("863,383 868,384 874,396 879,404 884,420 888,433 880,424 871,412 866,400")
GLINT_2 = "919,421,2 928,426,4 937,431,4 943,434,2"

# --------------------------------------------------------------------------------------------- collar
# the collar's turned edge: a pale blade from each collar tip up to the brim's corner
BAND_L = poly("650,360 658,344 667,329 678,316 689,302 702,287 716,271 727,258 734,252 737,254 731,264 720,284 "
              "704,302 689,318 673,336 658,356")
BAND_R = poly("1177,246 1181,248 1197,269 1214,289 1230,307 1241,319 1250,333 1259,349 1263,359 1250,353 1238,347 "
              "1228,331 1214,313 1197,293 1181,273 1171,256")
# the collar's inner surface (it runs under the brim; towards the neck it goes black)
COLLAR_L = path("650,360! 658,356 673,336 689,318 704,302 720,284 731,264 737,254! 742,253 756,274 778,298 800,320 "
                "825,341 867,369 888,388! 884,412 866,440 842,460 817,466! 808,463 785,451 754,435 731,420 "
                "708,403 692,391 669,372")
SHADOW_L = path("722,292 737,256 742,253 756,274 778,298 800,320 825,341 867,369 888,388 880,416 852,420 "
                "812,412 772,400 738,386 716,368 712,340")
COLLAR_R = path("1263,359! 1250,353 1238,347 1228,331 1214,313 1197,293 1181,273 1171,256! 1163,265 1152,279 "
                "1130,305 1117,316 1075,348 1046,364! 1056,410 1074,440 1094,463! 1116,447 1147,432 1174,416 "
                "1201,399 1224,383 1243,370")
# lapel edge lines (x,y,width): collar's lower edge to the notch, the notch step, the lapel's lower edge
LAPEL_L = ["650,360,2 669,372,5 692,391,7 708,403,7.5 731,420,7.5 754,435,7 785,451,6 808,463,5 817,466,4",
           "817,466,4 808,490,5 797,518,5 790,537,4",
           "790,537,4 808,547,5 838,560,4 853,569,1"]
LAPEL_R = ["1263,359,2 1243,370,6 1224,383,7.5 1201,399,7.5 1174,416,7.5 1147,432,7 1116,447,6 1094,463,5",
           "1094,463,5 1103,489,5.5 1112,520,5.5 1121,541,5"]
# the long line across the chest: the upper edge of the double-breasted front, from the right lapel's point down
# to the top button
CHEST_LINE = "1121,541,5 1097,551,5 1072,562,5 1040,575,5 1008,585,5 982,593,5 956,596,5 903,596,5 850,598,5 " \
             "798,604,4.5 777,612,4 767,621,3 764,630,1"
UNDER_L = "651,363,1.5 668,376,2 690,394,2 705,405,1"        # thin dark line under the collar's lower edge
NOTCH_SOFT_L = "831,470,3 824,490,6 814,518,6 808,540,3"     # a soft second line beside the notch step
UNDER_R = "1262,362,1.5 1243,375,2 1224,388,2 1205,402,1"
# coat front beside the left arm: lit plane, and the lapel's shadow on it towards the notch
FRONT_L = path("704,402 731,421 748,433 752,470 754,520 757,585 730,600 696,616 672,620 677,593 685,570 691,547 "
               "693,525 695,500 694,475 694,450 697,425")
FRONT_L_SHADE = path("748,433 785,452 815,467 806,492 795,520 789,538 800,548 790,575 757,585 754,520 752,470")
FRONT_R = path("1120,470 1160,450 1200,440 1214,470 1222,500 1228,535 1224,570 1206,598 1185,597 1150,585 "
               "1125,560 1112,520")

# --------------------------------------------------------------------------------------------- buttons
# each: (crescent points, stroke to the right from its top, arc to the left, the disc's centre)
BUTTONS = [
    ("763,643,2 763,652,6 765,662,6 768,669,4 772,673,2", "766,643,3 784,648,3.5 796,654,3.5 804,659,2.5",
     "717,648,1.5 716,643,2.5 722,636,3 734,632,3 748,635,3 760,641,2.5", (774, 660)),
    ("764,701,2 764,710,6 766,719,6 769,724,4 773,726,2", "767,701,3 784,704,3.5 798,709,3.5 807,714,2.5",
     "720,712,1.5 719,707,2.5 722,700,3 734,696,3 750,698,3 762,701,2.5", (775, 716)),
    ("770,753,2 771,762,6 774,771,6 777,777,4 780,779,2", "773,753,3 790,755,3.5 802,759,3.5 810,764,2.5",
     "731,756,1.5 730,750,2.5 733,745,3 742,745,3 756,749,3 768,753,2.5", (782, 768)),
    ("776,797,2 777,806,6 779,813,6 781,818,4 783,820,2", "779,797,3 796,800,3.5 810,805,3.5 817,809,2.5",
     "737,806,1.5 738,800,2.5 741,796,2.5 748,792,2.5 759,791,1.5", (787, 810)),
]
BTN_SHADOWS = [(772, 685, 7, 6), (779, 736, 9, 4), (779, 783, 6, 3)]

EDGE_L = "#888e95"
EDGE_R = "#777b82"


def draw_hat(c):
    fill(c, HAT, "#0a0a0b", blur=0.8)
    with clip(c, HAT):
        fill(c, BRIM_R, shader=lin((1186, 196), (1100, 176), ["#38393d", "#2c2e30", "#1a1b1c"]), blur=4)
        fill(c, BRIM_FRONT_L, shader=lin((762, 290), (936, 356), ["#2f3135", "#202124", "#0c0c0d"]), blur=4)
        fill(c, BRIM_TOP_L, shader=lin((790, 100), (760, 270), ["#858990", "#72767d", "#5f636a", "#4c4f55"],
                                       [0, 0.35, 0.7, 1]), blur=2.5)
        fill(c, BRIM_SHADE_L, "#3a3d42", a=0.8, blur=3.0)
        taper(c, CROWN_FOOT, color="#08080a", a=0.9, blur=3.0)       # the dark band where crown meets brim
        fill(c, CROWN, "#0b0b0c", blur=1.2)
        with clip(c, CROWN):
            fill(c, CROWN_WALL_L, shader=lin((0, 45), (0, 258), ["#4c5055", "#3e4146", "#2c2e32"]), blur=4.0)
            fill(c, CROWN_STRIP, "#2a2c2f", a=0.85, blur=4.0)
            fill(c, CROWN_LEAF, "#0d0d0e", blur=2.0)
        taper(c, RIDGE_OUT_L, color="#6c7177", a=0.7, blur=2.5)
        taper(c, RIDGE_TIP, color="#7d8289", a=0.9, blur=1.3)
        taper(c, RIDGE_V_L, color="#5a5f62", a=0.8, blur=2.2)
        taper(c, RIDGE_V_R, shader=lin((923, 0), (1055, 0), ["#5a5f62", "#4a4e51", "#2e3033"]), blur=2.2)
        taper(c, CREASE, color="#4f5457", a=0.8, blur=2.2)
        fill(c, ellipse(923, 190, 12, 9), "#6a7072", a=0.6, blur=5.0)     # where the two ridges and the crease meet
        fill(c, ellipse(930, 290, 12, 16), "#2c2f32", a=0.6, blur=6)      # soft light at the foot of the crease
        taper(c, STREAK_R, color="#3a3d40", a=0.9, blur=2.0)
        taper(c, RIM_BACK_L, color="#8a8f96", a=0.8, blur=1.0)
        taper(c, RIM_BACK_R, color="#4a4d51", a=0.8, blur=1.0)
        taper(c, RIM_FRONT_L, shader=lin((725, 0), (943, 0), ["#9a9da5", "#62656b", "#3a3c40", "#26272a"],
                                         [0, 0.35, 0.75, 1]), blur=1.2)
        taper(c, RIM_FRONT_R, shader=lin((943, 0), (1185, 0), ["#222326", "#26282b", "#3a3d41", "#70757c"],
                                         [0, 0.4, 0.75, 1]), blur=1.2)


def draw_front(c):
    """the coat front beside the arms (drawn before the sleeves, whose rolls of light lie on it)"""
    fill(c, FRONT_L_SHADE, shader=lin((752, 0), (812, 0), ["#2a2c31", "#1c1d21", "#0d0d0f"]), blur=3)
    fill(c, FRONT_L, shader=lin((0, 410), (0, 610), ["#4c525a", "#434951", "#383e45"]), blur=2.0)
    fill(c, FRONT_R, "#202226", blur=8)


def draw_collar(c):
    """collar, lapels, chest (drawn before the hat, whose brim covers the collar's top)"""
    fill(c, COLLAR_L, shader=lin((672, 0), (848, 0), ["#70767f", "#555a62", "#3e4248", "#26282c", "#111215"],
                                 [0, 0.2, 0.45, 0.7, 1]), blur=1.5)
    with clip(c, COLLAR_L):
        fill(c, SHADOW_L, "#2a2b30", a=0.95, blur=5)                # the brim's shadow
    fill(c, COLLAR_R, shader=lin((1240, 335), (1150, 400), ["#4c4e54", "#434448", "#2e3034", "#26282c"],
                                 [0, 0.3, 0.75, 1]), blur=1.5)
    fill(c, ellipse(1118, 428, 20, 14, -30), "#27282c", a=0.8, blur=7)
    fill(c, WEDGE_R1, "#3e4146", a=0.9, blur=2.0)
    fill(c, WEDGE_R2, "#33363b", a=0.9, blur=2.0)
    # the turned edges
    fill(c, BAND_L, "#bfc0c8", blur=0.9)
    fill(c, BAND_R, "#b4b5be", blur=0.9)
    taper(c, UNDER_L, color="#15161a", a=0.9, blur=0.6)
    taper(c, UNDER_R, color="#15161a", a=0.9, blur=0.6)
    # the lapel edge lines are pale at the collar tips and dimmer towards the notches
    taper(c, NOTCH_SOFT_L, color="#33363b", a=0.9, blur=2.0)
    taper(c, LAPEL_L[0], shader=lin((650, 0), (817, 0), ["#7d838a", EDGE_L, "#7a7f86", "#5a5e64"],
                                    [0, 0.35, 0.7, 1]), blur=1.0)
    taper(c, LAPEL_L[1], shader=lin((0, 466), (0, 537), ["#4a4d52", "#6a6f75"]), blur=1.0)
    taper(c, LAPEL_L[2], shader=lin((790, 0), (853, 0), ["#6a6f75", "#45484d"]), blur=1.0)
    taper(c, LAPEL_R[0], shader=lin((1263, 0), (1094, 0), ["#74787f", EDGE_R, "#6a6e74", "#55585e"],
                                    [0, 0.35, 0.7, 1]), blur=1.0)
    taper(c, LAPEL_R[1], shader=lin((0, 463), (0, 541), ["#45484d", "#63676d"]), blur=1.0)
    taper(c, CHEST_LINE, shader=lin((766, 0), (1121, 0), ["#2e3035", "#383b40", "#45494e"]), blur=1.6)
    fill(c, GLINT_1, "#7c8088", blur=0.9)
    taper(c, GLINT_2, color="#70747c", a=0.95, blur=0.8)


def draw_buttons(c):
    for (x, y, rx, ry) in BTN_SHADOWS:
        fill(c, ellipse(x, y, rx, ry, 20), "#2b2d31", a=0.8, blur=2.0)
    for cres, right, left, (dx, dy) in BUTTONS:
        fill(c, ellipse(dx, dy, 5, 9), "#34363b", a=0.85, blur=1.5)          # the disc, barely lit
        taper(c, left, color="#62676e", a=0.9, blur=0.9)
        taper(c, right, color="#7d8289", a=0.9, blur=0.9)
        taper(c, cres, color="#a8adb5", a=0.95, blur=0.8)
