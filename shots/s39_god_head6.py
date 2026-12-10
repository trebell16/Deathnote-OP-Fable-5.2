"""s39_god_hair6.py. Same interface as s39_god_head.py: draw_face(c) is drawn under the shirt, draw_top(c) over it."""
import math

from dn import *
import skia

SKIN = "#e5dad7"         # lit skin (890,420 #e5dad8  880,350 #e5dad7  930,500 #dfd4d0)
INK = "#3a2f25"

# ------------------------------------------------------------------ construction
# everything the hair and the shirt do not cover: forehead, face, neck down to the collar opening
FACE = path("846,232 960,236 1076,244 1090,300 1096,360 1098,420 1086,455 1076,490 1072,560 1072,640 1074,730! "
            "872,730! 876,640 877,590 874,535 868,490 852,455 836,410 832,370 846,335")
# ---- neck. The beige shadow: under the whole jaw, its left edge falling away to the right down to the pit of
# the throat (950,610 #af9e87  1000,630 #a08b70  1040,625 #97866c  900,560 #b09f89  980,680 #c1b2a6)
NECK_BEIGE = path("872,500! 900,520 940,548 975,570 1010,580 1068,570! 1068,600 1069,640! 1080,646 1095,650 "
                  "1108,662 1113,690 1104,704 1075,708 1045,712 1020,722 998,725 984,721! 982,700 982,680 979,663 "
                  "971,648 958,633 939,611 919,591 901,565 884,538")
NECK_PALE = path("958,648 990,652 1000,688 996,722 981,721 976,690")          # the beige thins out low on the left
THROAT = path("1040,632 1062,628 1068,645 1072,656 1066,672 1048,686 1032,678 1026,662 1030,645")
# the pit of the throat: a dark hatched arm on each side, joined along the bottom (1010,690 #68574a  1090,680 #584a3e)
V_LEFT = path("1014,650! 1008,658 1001,668 1002,678 1005,688 1014,698 1024,710! 1040,711 1060,706 1081,703 "
              "1100,699! 1090,692 1070,690 1052,689 1040,685 1031,679 1027,670 1024,661 1020,653")
V_RIGHT = path("1078,654 1088,650 1098,657 1106,668 1109,682 1108,694 1100,699! 1081,699 1075,688 1073,673")
TENDON = "1038,597,2 1033,608,3.5 1028,622,4 1022,637,4.5 1016,650,5"
NECK_R = "1064,598,2.5 1066,612,2.6 1067.5,626,2.2 1068,640,0.8"
NECK_L = "909.5,618,0.8 912,628,2.2 916,642,3 920.5,657,3 925,670,2.8 928,684,2.6 930,698,2.4 936,706,1.6 942,711,0.6"
NECK_L_SOFT = "911,622,2 915,640,9 919,656,10 923,668,4"          # grey shadow left of the contour
COLLARBONE = path("880,676 902,678 915,684 926,692 930,699! 915,699 895,697 880,695")
# ---- jaw: one dark wedge from the left jaw corner to under the chin (905,526 #7b706d  940,553 #52473a
# 960,580 #645341), then the hatched under-jaw shadow up to the right jaw line
JAW_DARK = path("866,491! 880,502 900,516 920,531 940,545 950,550.5 960,549.5 972,545 980,539! 986,560 990,580 992,596! "
                "972,591 959,584 948,573 937,563 921,549 902,535 881,516 870,504")
UNDERJAW = path("980,539! 1002,532 1024,517 1046,502 1059,493 1070,487! 1066,500 1062,520 1061,560 1063,586! "
                "1055,593 1029,596 1002,595 985,594 975,590 965,580 960,566 962,552")
JAW_R = "981,543,2 1002,532,4 1024,517,4.6 1046,502,4.4 1059,493,3.6 1070,487,1.5"
# ---- cheek hatching: upper edge 1068,400 -> 988,478; left edge = the right contour of the chin's ball
CHEEK_HATCH = path("1088,396! 1068,400 1050,418 1030,440 1018,456 1002,470 990,478! 982,492 979,507 982,520 "
                   "984,533 980,540! 1002,532 1024,517 1046,502 1059,493 1070,487! 1067,470 1074,442 1084,414")
# ---- chin: shadow under the lip (955,473 #726652), the beige right part of the ball (972,525 #a3927f)
UNDERLIP = path("930,472! 938,466.5 948,463 960,461 972,461 984,464 996,472! 990,480 984,492 979,507! 965,498 "
                "950,493 940,487 934,480")
CHIN_BEIGE = path("966,499 972,503 979,508 982,520 983,533 976,542 966,548! 969,535 969,518")
# ---- shadow half of the face (1010,400 #baa78e  1040,420 #b0a085  1075,360 #b1a08f)
SHADE = path("962,296! 964,320 966,350 967,380! 961,384 956,388 954,396 953,402! 947,405 945,412 946,422 947,432 "
             "950,442 955,452 958,462! 975,464 990,478! 1002,470 1018,456 1030,440 1050,418 1068,400 1086,398! "
             "1098,380 1100,340 1092,300 1070,285!")
# the lit patch on the right cheek (1020,350 #ede0df): flat under the eye, cut off diagonally low on the right
PATCH = path("983,316! 1000,314 1030,314 1055,314 1070,314! 1073,330 1072,342! 1066,356 1056,371 1044,381! "
             "1028,381 1012,376! 1000,368 990,358! 985,345 983,332")
TEMPLE = "1072,292,2 1078,306,6 1082,324,8 1084,346,8.5 1084.5,370,8 1083,392,6 1080,404,2"
# ---- nose (972,340 #6c6359; 945,395 #b7a99c  936,394 #968984  958,392 #6c5d4d  968,400 #7e705a)
NOSE_BAND = path("958,296! 964,320 966,350 967,380! 972,384 982,386.5 993,383! 989,370 984.5,352 981.5,332 979,315 "
                 "977,296!")
NOSE_TIP = path("945,378! 951,381 955,389 953,399! 946,406.5 938,403! 935,396 938,387")
NOSE_CONTOUR = "944,381,1 939,386.5,3.5 935.5,393,5 936,399,4 940,403.5,1.5"
# the nostril shadow: a soft triangle from the tip to under the bridge shadow (962,390 #756954  975,395 #695b46
# 985,392 #948670), closed below by the drawn line
NOSTRIL = path("951,384! 960,382 970,383 982,385 996,386! 992,396 983,403 970,407 958,410! 954,399")
NOSTRIL_CORE = path("952,385! 966,383 979,389! 975,398 962,403 954,400!")
NOSE_LINE = "987,400,0.8 980,404,2.6 972,408.5,3.4 965,412.5,3 960,415.5,1.2"
# ---- mouth: a slate brush stroke on the lit side (930,449 #77706e), a thin brown line on the shadow side
MOUTH_A = "906,454.4,1.6 913,452.8,5.4 922,450.2,8 932,447,9.4 942,443.8,8.6 951,441,6 958,439.2,3.4 963,438,1"
MOUTH_B = "963,443.5,1 970,445.5,2.2 980,447,2.6 992,448.2,2.2 1005,448.8,0.8"
# soft painted tones on the lit side: (stroke, colour, opacity, blur)
SKIN_SOFT = [
    ("850,322,3 847,352,11 848,386,13 853,420,11 861,452,7", "#d2c6c4", 0.6, 5.0),      # along the left hair edge
    ("872,482,3 888,500,8 908,516,9 930,532,6", "#d6cac6", 0.6, 4.0),                 # above the jaw wedge
    ("908,324,2 920,334,7 932,348,8 940,364,5", "#dacfcc", 0.5, 4.0),                 # beside the nose
    ("884,590,4 888,625,12 893,660,14 900,700,10", "#ddd2cf", 0.5, 6.0),              # inside the collar
]

# ------------------------------------------------------------------ forehead panes between the fringe locks
# (866,262 #bfb0a0  966,270 #a6988c  1000,266 #a1937a)
T1 = path("860,237! 855,250 851,263 849.5,272! 866,271.5 878,271 888.5,270.5! 878,259 869,248")
T2 = path("956.5,244.3! 960,256 963.5,269 968.5,282.5 973,293! 977,286 983,278 990,273 998,270.4 1009,269.6 "
          "1018,269.5! 1009,267.6 991,262 973.5,254.5")
T2_LIGHT = path("956.5,244.3! 960,256 963.5,269 968.5,282.5 973,293! 976,284 979,274 978,262 970,252")
T3 = path("1033,255.5! 1035.5,267.5 1036.5,271! 1043,271.4 1050,271! 1042,263.3")
# ------------------------------------------------------------------ locks over the eyes
LK_B = path("888,270! 898,281 907,292 912,301 913,309! 917,301 922,293 926.5,287 928,285! 915,272!")
LK_A = path("925,284! 928,293 933,301 940,309.5 949,318! 944,308 938,298.5 933,290 930,284")
LK_FB = path("973,293! 975,302 973,311 968,322! 964,313 960,306 954,300 947,295 938,289 928,286! 945,280! 966,278!")
SPIKE_R = path("1029,268! 1038,270! 1037,279 1035,288! 1033,288! 1031,279")

# ------------------------------------------------------------------ left eye (viewer's left)
# stack: brow 870,275 #685b4e, light 870,283 #7e725d, crease 870,288 #554935, light 870,292 #756959,
# lash 875,297 #52453b; iris 886,304 #64383d -> 886,314 #8d565a; white 858,306 #cdc3bd; under it 880,321 #b09897
ZONE_L = path("847,271! 868,271 889,270.5! 898,281 906,291 911,300! 906,301.5 880,300.4 856,301.5 848,306! 846,290")
BROW_L = "846,277,3 852,276.6,6.5 862,276.2,8 875,275.6,8 888,274.8,8 897,274,7 903,273,4"
CREASE_L = "847,288.5,1.6 857,287.8,3.4 870,287.2,3.8 884,287,3.8 896,288,3.6 904,289.6,2.6 909,291,1"
LASH_L = path("846.5,298.5! 852,295 862,293.6 876,293.2 890,293.2 900,293.6 908,295.5! 911,301! 902,300.6 "
              "890,300.4 876,300.4 862,300.6 854,301.6 850.5,304 848.5,308.5!")
EYE_L = path("850,303! 856,301 866,300.4 880,300.2 894,300.4 904,301.5 910,303.5! 908,309.5 904.5,314.5 898,317.2 "
             "884,318 868,317.6 858,316 853,313.5 850.5,309")
IRIS_L = path("864,300! 897,300! 898,307 896.5,313.5 892.5,317.4 886,318.2 874,318.2 868,317 864.8,312")
WHITE_L2 = path("897.5,302! 906,307.5! 898,315!")
LOW_L = "852,312.5,0.8 857,316,1.6 866,317.8,1.6 880,318.6,1.4 894,318,1.4 902,316,1.4 907,311.5,0.8"
PINK_L = "858,320,1 872,321.5,3 888,321.4,3 902,319,1"
CORNER_L = path("904,301 912,300 913,309 908,313")
WISP_L = "905,316,0.8 912,319.5,3 920,322.5,3 926,325,0.8"
# ------------------------------------------------------------------ right eye, in the shadow half
# brow 1020,273 #4a3c28, light 1020,278 #786b55, crease 1020,283 #635640, light 1020,288 #887e68,
# lash 1025,293 #65574b; iris 1038,300 #573d3a -> 1038,314 #855353; white 1006,306 #b1a79a; outer 1058,308 #655e4f;
# under the eye 1030,323 #dbc9c7; socket 990,310 #a59881
ZONE_R = path("974,297! 977,288 982,280 990,274 1000,270.5 1018,269 1036,270 1052,272 1062,277 1068,284 1071,293 "
              "1071,305! 1068,311 1064,314! 1068.5,308.5 1064,304.5 1057,300.6 1045,297.6 1031,296.8 1018,297.2 "
              "1007,298.8 999,301.6 993,305! 997,310.5 1000,316! 992,319 984,318 978,314 975.5,306")
SOCKET_R = path("982,297 989,299.5 994,304 997,311 1001,317 996,322 989,322 984,317 982.5,306")
BROW_R = "975,297,1.4 978,290,4 984,283,6.4 992,277.6,7.8 1004,274.2,8.4 1020,272.8,8.4 1036,273.6,8.2 " \
         "1048,275.8,7.2 1056,279.5,5 1061,283,1.5"
CREASE_R = "987,292,1.2 994,287.2,3 1005,284.4,3.6 1020,283.4,3.8 1036,284,3.8 1049,286.8,3.8 1059,291.2,3.2 " \
           "1066,298,1.2"
LASH_R = path("991,304! 996,298 1004,293.8 1016,290.4 1031,289.6 1046,291 1058,294.8 1066,301 1070.5,309.5! "
              "1066,307.5 1059,302.8 1046,298.8 1031,297.8 1016,298.6 1005,301.4 998,304.8")
EYE_R = path("993,305! 999,302.4 1007,299.8 1018,298.2 1031,297.8 1045,298.6 1057,301.6 1064,305.3 1068.5,308.5! "
             "1064,314 1057,318 1047,320.4 1034,321 1021,320.6 1010,318.6 1002,315 997,310.5")
IRIS_R = path("1016,297.4! 1049,298.2! 1050.5,305 1049,312 1044.5,317.5 1037,320.6 1027,320.6 1020,318 1016.5,311.5")
LOW_R = "997,310.5,0.8 1002,315.4,1.8 1010,318.8,2 1021,320.8,1.6 1034,321.2,1.6 1047,320.6,1.6 1057,318.2,1.6 " \
        "1064,314,0.8"
PINK_R = "1004,322.5,2 1018,324.5,5 1034,325,5.5 1048,324.2,5 1060,321,2.5"


def _hatch(c, region, ang, gap, w, color, seed, a=1.0, blur=0.7):
    """parallel pen strokes leaning `ang` degrees off vertical (top to the left), inside the typed region"""
    b = region.getBounds()
    dx, dy = math.sin(math.radians(ang)), math.cos(math.radians(ang))
    L = b.width() + b.height() + 20
    cx, cy = b.centerX(), b.centerY()
    n = int(L / gap) + 2
    with clip(c, region):
        for i in range(-n // 2, n // 2 + 1):
            j = (rnd(seed, i) - 0.5) * gap * 0.18
            ox, oy = cx + dy * (i * gap + j), cy - dx * (i * gap + j)
            ww = w * (0.85 + 0.3 * rnd(seed, i, "w"))
            taper(c, "%.1f,%.1f %.1f,%.1f" % (ox - dx * L / 2, oy - dy * L / 2, ox + dx * L / 2, oy + dy * L / 2),
                  ww, color, a=a, w0=0.8, w1=0.8, blur=blur)


def draw_face(c):
    """face, neck, hatching, jaw wedge, nose, mouth (drawn under the shirt)"""
    fill(c, FACE, SKIN)
    with clip(c, FACE):
        for s, colr, a, bl in SKIN_SOFT:
            taper(c, s, color=colr, a=a, blur=bl)
        tex_fill(c, FACE, noise(0.021, 0.027, 3, 5.0), a=0.10, blend="soft")
    # ---- neck
    fill(c, NECK_BEIGE, shader=lin((895, 0), (1068, 0), ["#b8a791", "#af9e87", "#a08b70", "#97866c"],
                                   [0, 0.3, 0.65, 1.0]), blur=3.2)
    fill(c, NECK_PALE, "#c9bbae", a=0.7, blur=6)
    fill(c, THROAT, "#ad9b7d", a=0.85, blur=3.5)                      # 1045,650 #a99779
    fill(c, COLLARBONE, "#cdbfae", a=0.85, blur=1.8)
    taper(c, NECK_L_SOFT, color="#cbc2c4", a=0.6, blur=3.0)
    taper(c, NECK_L, color="#5c5048", blur=0.6)
    fill(c, V_LEFT, shader=lin((1002, 660), (1090, 700), ["#685748", "#6a5a4a", "#625244"]), blur=1.4)
    fill(c, V_RIGHT, "#6c5d4b", blur=1.2)
    _hatch(c, V_RIGHT, 10.0, 8.0, 3.6, "#45382c", "v6r", a=0.9)
    with clip(c, rect(996, 646, 34, 70)):
        _hatch(c, V_LEFT, 14.0, 7.6, 3.2, "#45382c", "v6l", a=0.8)
    stroke(c, V_LEFT, "#4a3d31", 1.6, a=0.7, closed=True, blur=0.7)
    stroke(c, V_RIGHT, "#4a3d31", 1.4, a=0.6, closed=True, blur=0.7)
    taper(c, TENDON, color="#5e4f3d", blur=1.2)
    # ---- shadow half
    fill(c, SHADE, shader=lin((950, 400), (1090, 400), ["#c4b49c", "#baa78e", "#b0a085", "#a89678"],
                              [0, 0.4, 0.7, 1.0]), blur=1.0)
    with clip(c, SHADE):
        taper(c, "986,390,3 990,406,9 990,426,11 984,446,8", color="#ab997f", a=0.55, blur=4.0)
        taper(c, TEMPLE, color="#8a7a66", a=0.8, blur=2.4)
        tex_fill(c, SHADE, noise(0.03, 0.02, 3, 9.0), a=0.14, blend="soft")
    fill(c, PATCH, shader=lin((990, 330), (1066, 372), ["#eee2e0", "#ede0df", "#e6d8d4"]), blur=1.3)
    # ---- chin and the shadow under the lip
    fill(c, CHIN_BEIGE, shader=lin((955, 0), (986, 0), ["#d9cdc0", "#b5a48e", "#a3927f"]), blur=2.4)
    fill(c, UNDERLIP, shader=lin((932, 470), (992, 486), ["#84776a", "#756b56", "#5a4d3a"]), blur=1.8)
    # ---- hatching: cheek band above the jaw line, under-jaw below it (stripe 1022,470 #4c3d2f, gap 1027,470 #655647)
    fill(c, CHEEK_HATCH, "#655647", blur=0.9)
    _hatch(c, CHEEK_HATCH, 17.0, 7.8, 3.3, "#3f3226", "h6c")
    fill(c, UNDERJAW, "#544839", blur=0.9)
    with clip(c, UNDERJAW):                   # a paler patch under the jaw line
        taper(c, "1016,532,2 1032,522,8 1046,512,8 1058,503,4", color="#8a7f76", a=0.4, blur=3.0)
    _hatch(c, UNDERJAW, 13.0, 7.8, 3.6, "#352a1f", "h6n")
    taper(c, JAW_R, color="#3d3227", blur=0.8)
    # 885,509 #6b5e55  905,524 #736865  925,539 #6f645f  935,547 #584e44  945,553 #594f43
    fill(c, JAW_DARK, shader=lin((870, 495), (975, 580), ["#685b52", "#746a64", "#70655f", "#584e44", "#5c4d3d"],
                                 [0.1, 0.3, 0.5, 0.62, 1.0]), blur=1.2)
    with clip(c, rect(948, 540, 60, 70)):          # the pen strokes of the under-jaw shadow run on under the chin
        _hatch(c, JAW_DARK, 13.0, 7.8, 3.4, "#3c2f23", "h6n", a=0.8)
    # ---- nose
    fill(c, NOSE_BAND, shader=lin((970, 296), (976, 386), ["#5c5048", "#645b51", "#6c6359", "#635850"],
                                  [0, 0.3, 0.65, 1.0]), blur=1.2)
    fill(c, NOSTRIL, shader=lin((953, 0), (996, 0), ["#766b57", "#6f624c", "#84745e", "#9c8b74"], [0, 0.4, 0.75, 1.0]),
         blur=2.2)
    fill(c, NOSTRIL_CORE, "#6c5f4b", a=0.9, blur=1.3)
    fill(c, NOSE_TIP, shader=lin((938, 384), (956, 402), ["#bcb0a5", "#b0a499", "#b4a595"]), blur=1.0)
    taper(c, NOSE_CONTOUR, color="#968984", a=0.42, blur=1.6)
    taper(c, NOSE_LINE, color="#5e4f3b", a=0.95, blur=0.8)
    # ---- mouth
    P, C, W = pts(MOUTH_A)
    fill(c, taper_path(MOUTH_A), shader=lin((906, 454), (962, 438), ["#625b5a", "#6f6866", "#857973"]), blur=0.9)
    taper(c, MOUTH_B, color="#7a6850", blur=0.7)


def _eye(c, eye, iris, base, grad, blobs, hls):
    fill(c, eye, base, blur=0.8)
    with clip(c, eye):
        for (x, y, rx, ry, colr) in blobs:
            fill(c, ellipse(x, y, rx, ry), colr, blur=1.2)
        b = iris.getBounds()
        fill(c, iris, shader=lin((0, b.top()), (0, b.bottom()), grad, [0, 0.3, 0.75, 1.0]), blur=1.0)
        # the lash throws a shadow along the top of the eyeball
        fill(c, rect(b.left() - 16, b.top() - 3, b.width() + 34, 6.5), "#2c211d", a=0.45, blur=2.0)
    for (x, y, rx, ry, colr) in hls:
        fill(c, ellipse(x, y, rx, ry), colr, blur=1.0)


def draw_eyes(c):
    # ---- left eye: dark brow under the pane, olive bands, a thick straight lash that drops at the outer end
    fill(c, ZONE_L, shader=lin((848, 0), (908, 0), ["#82765f", "#786c58", "#6a5e4c"]), blur=1.0)
    fill(c, taper_path(BROW_L), shader=lin((846, 0), (903, 0), ["#645749", "#5f5243", "#54473a"]), blur=0.9)
    taper(c, CREASE_L, color="#554935", blur=0.8)
    _eye(c, EYE_L, IRIS_L, "#7f746d", ["#4f2c30", "#64383d", "#834e52", "#8d565a"],
         [(857.5, 308, 5.0, 6.5, "#a59b95")],
         [(858, 307.5, 3.7, 5.2, "#eee5e1"), (872.5, 305.5, 4.7, 4.7, "#f6eeea")])
    fill(c, WHITE_L2, "#d8cec9", blur=0.9)
    fill(c, CORNER_L, "#867c78", a=0.8, blur=1.5)
    taper(c, PINK_L, color="#b09897", a=0.6, blur=1.2)
    taper(c, LOW_L, color="#9a7878", a=0.55, blur=1.0)
    taper(c, "849,299,3 862,297.5,7 880,297.5,8 898,298,7 909,301,3", color="#3a2f25", a=0.22, blur=2.5)
    fill(c, LASH_L, shader=lin((848, 0), (910, 0), ["#5a4c42", "#52453b", "#4a3d34"]), blur=0.8)
    taper(c, WISP_L, color="#a59a95", a=0.7, blur=1.3)
    # ---- right eye, in the shadow half: arched brow, arched lash, pointed corners
    fill(c, ZONE_R, shader=lin((980, 0), (1072, 0), ["#7e715b", "#786b55", "#70644f"]), blur=1.4)
    fill(c, SOCKET_R, "#a59881", blur=1.6)
    # the hair's shadow closes the eye area on the right (1072,300 #55493d  1078,310 #605349  1080,330 #6a5d4c)
    taper(c, "1069,281,3 1073,292,8 1076,304,9 1078,316,8 1081,330,6 1083,344,2", color="#5a4e41", a=0.85, blur=2.0)
    taper(c, "992,296,2 1001,291.5,4 1016,288.6,4.4 1031,288,4.4 1045,289.6,4 1056,293,3 1063,298,1.5",
          color="#887e68", blur=1.0)
    taper(c, BROW_R, color="#4a3c28", blur=0.9)
    taper(c, CREASE_R, color="#635640", blur=0.9)
    _eye(c, EYE_R, IRIS_R, "#7b7161", ["#3e2a29", "#553b39", "#7c4d4d", "#855353"],
         [(1008.5, 308, 4.3, 5.2, "#b1a79a"), (1059, 306.5, 5.0, 3.6, "#655e4f")],
         [(1026.5, 302.6, 5.4, 5.4, "#efe2dd"), (1052, 306.7, 2.4, 3.4, "#cfc2bc")])
    taper(c, PINK_R, color="#dbc9c7", a=0.7, blur=1.8)
    taper(c, LOW_R, color="#8a6660", a=0.55, blur=1.0)
    taper(c, "993,301,3 1006,296,7 1026,293.6,8 1046,294.4,8 1059,298,7 1068,305,3", color="#3a2f25", a=0.22,
          blur=2.5)
    fill(c, LASH_R, shader=lin((992, 0), (1070, 0), ["#5a4c40", "#5e5044", "#54463a"]), blur=0.8)
    fill(c, SPIKE_R, "#4b402c", a=0.85, blur=1.2)


def draw_panes(c):
    """forehead skin between the fringe locks (drawn over the hair)"""
    fill(c, T1, shader=lin((852, 270), (878, 248), ["#c9bbad", "#bfb0a0", "#ad9e8e"]), blur=0.8)
    fill(c, T2, shader=lin((975, 268), (1016, 268), ["#ab9e88", "#a39680", "#998c74"]), blur=0.8)
    fill(c, T2_LIGHT, shader=lin((958, 248), (974, 288), ["#9d8f82", "#ab9c8f", "#c0b1a5"]), blur=0.9)
    fill(c, T3, "#9b8f82", blur=0.8)


def draw_locks(c):
    fill(c, LK_B, shader=lin((895, 268), (914, 308), ["#473b2c", "#4f453a", "#6a5f55"]), blur=0.8)
    fill(c, LK_FB, shader=lin((950, 284), (968, 322), ["#4d4334", "#554a3f", "#675e53"]), blur=0.8)
    fill(c, LK_A, shader=lin((926, 285), (941, 317), ["#463d30", "#53473d", "#7e7167"]), blur=0.7)


def draw_top(c):
    """everything in front of the collar: hair, forehead panes, eyes, the locks over them"""
    from .s39_god_hair6 import draw_hair
    draw_hair(c)
    taper(c, NECK_R, color="#33291f", blur=0.6)
    draw_panes(c)
    draw_eyes(c)
    draw_locks(c)


def draw_head(c):
    draw_face(c)
    draw_top(c)
