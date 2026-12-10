"""s20 head H3: Soichiro Yagami (hair combed back with spikes over the temple, glasses seen from the side, heavy brow, moustache), the only head in sharp focus. mouth 870,430,280,280; temple 690,220,250,270; jaw 730,470,300,370; neck 600,560,300,300; collar 700,820,200,260). 2500) and the points nudged until the twins sat within ~3 px. What is hidden behind H2 at 2534 (back of the neck, x < 700) was read on frame 2602 and moved by +232 px. His body: the pale shirt collar wing with the long dark line, the neck with its fold line, and the near-black front of the jacket under the jaw. roi 1080,840,140,220: -209 px from 2534 to 2606, H4's speed) and are drawn in s20_taskforce_h4.py; the strip of H4 that lies left of H4's cache window (x < 1070) is painted from here (see _h4_strip)."""
import numpy as np

from dn import *
import skia

INK = "#7a2e22"         # ink line on lit skin
INK_D = "#5e1c14"       # heaviest lines
FOLD = "#7e3327"        # the broad fold lines of nose and mouth (lighter than ink)

# ---------------------------------------------------------------------------------------------- body
# kept from the first version as the base under everything: the jacket shoulder reaching far to the left behind
# H2's chin and the near-black lower jacket (the dark V between H2's shirt collar and his own collar edge)
SHOULDER = path("420,728! 450,700 540,672 650,655 760,640 800,720 850,800! 863,807! 827,847 800,887! 797,900 "
                "840,947 863,960! 853,973 827,967! 793,1007 760,1060! 753,1060! 680,967 633,913 587,860 547,807 "
                "507,767 460,747 440,742!")
JACKET_LOW = path("380,740! 440,742 460,747 507,767 547,807 587,860 633,913 680,967 753,1060 760,1100! 300,1100! 300,800!")
# back of the head, cheek behind the lit shape and the neck: one mass in the shadow tone, down to the collar line
SHADOW = path("630,236! 905,236! 905,500! 985,700! 985,812! 861,806! 849,816 836,833! 826,858 811,881 801,897! "
              "772,899 734,868 695,837 657,805 618,770! 590,752! 590,500! 630,400!")
# the neck's fold line (a long confident curve from behind the jaw down to the collar) with its soft shadow below,
# and the soft dark contour at the back of the neck (read on 2602)
NECK_LINE = "660,612,3 662.5,632,5 678,650.6,5 700,672.5,5 725,691,5 750,710,5 775,735,5 800,760,4.5 825,779,3.5 840.6,788,1.5"
NECK_LINE2 = "720,702,1 725,722.5,3 729.7,747.5,3.5 734,779,3 737.5,807,1"
NECK_LINE3 = "636,604,2 642,654,4 650,691,4 659,735,4 667,772.5,4 673.4,804,3 678,816,1"
NECK_BAND = "690,676,6 730,706,14 780,748,14 822,786,5"
NECK_BACK = "652,400,4 656,470,7 659,540,8 658,607,8 662,634,5"
# jacket collar band left of the shirt collar (mid brown) - its outer edge against the dark jacket
JACKET_BAND = path("590,752! 603,774! 634,828 664,880 676,901 691,943 715,1001 741,1047 759,1060! 720,1100! 699,1080 "
                   "676,1020 638,939 603,847 580,800!")
# shirt collar: the big pale wing under the long dark line, with the brown fold wedge inside it
COLLAR_WING = path("603,774! 600,760! 650,792 700,830 730,853 760,879 789,902 811,922 831,941! 821,958 818,964! "
                   "811,980 804,995.5 795.5,1013 784,1031 771,1049 761,1059! 753,1053 744,1038 733,1015 720,989 "
                   "709,964 700,944 688,920 676,901 664,880 634,828")
WING_FOLD = path("649,793! 664,830 678,862 690,872 700,875.5! 720,902 736,925 748,941! 726,931 700,913 672,901! "
                 "664,870 656,832")
COLLAR_LINE = "562,733,2 600,760,4 650,792,5 700,830,5 730,853,5 760,879,5 789,902,5 811,922,5 831,941,4"
# the small pale wedge of the collar's front under the jaw, the turned edge along the line and the curled tip
COLLAR_FRONT = path("761,868! 778,864 800,859 820,849 833,838 843,821! 833,840 820,862 807,880 799,896! 782,884 770,875")
COLLAR_EDGE = path("799,897! 804,895.5 824,913 842,931 855.5,945.5 864,953 866,962! 863,975 860,987! 852,975 846,968 "
                   "840,967! 839,951 833,941! 811,922 795,907")
COLLAR_TIP_LINES = ["833,941,4 839,951,3.5 840,960,3 840,967,1.5", "831,943,3 821,958,3 818,964,1.5"]
# near-black front of the jacket under the jaw (the collar shapes are painted over its left side); its right edge
# is soft against H4's suit
JACKET_FRONT = path("799,897! 807,880 820,862 833,840 844,820 853,813 862,806! 900,800! 992,800! 970,814 972,847 "
                    "988,885 1003,924 1022,985 1040,1040 1052,1100! 700,1100! 733,1015!")

# ---------------------------------------------------------------------------------------------- hair
# one dark red mass; its lower right side is the hairline, typed tip by tip: dark spikes point down / right into
# the forehead, the skin pokes up / left between them. Then the lower edge over the temple and the dark sliver of
# back hair hanging behind the temple.
HAIR = path("630,-30! 985,-30! 1000,8 1040,30 1072,58 1098,92 1114,130 1122,165 1126,200! 1124,213! 1121,206 "
            "1117,195 1110,187! 1104,177! 1100.4,188! 1091,159! 1084,159.5! 1080.7,169.6! 1072,154! 1059,141! "
            "1051,133! 1055,162.7! 1047,140! 1043,139! 1034,136! 1033.3,146.4! 1024,130! 1018,129! 1014.7,133! "
            "1009,126.5! 1000,126! 996,126! 991,125! 980,114 971,105! 963,120! 954,114.5 948,116.5! "
            "962.5,138 973.75,149.5! 955,143 936.25,136! 936,143! 930,149! 942.5,157.4! 929,157! 929.4,174! "
            "931.25,178.6! 924.5,180! 922,183.5! 945.6,198.6! 920.6,192.5! 920.6,208! 920,211! 905,212 871,223 "
            "836,238 801,258! 776,273! 765,290 757,310 751,330 748,342! 735,350 700,352 630,350!")
# short bristles along the lower edge of the hair at the back of the head, and the pale salmon lights that sit
# at the roots of some hairline spikes
BRISTLES_BACK = ["752,338,4 753,350,3 755,362,0.5", "742,344,4 741,354,3 742,364,0.5", "730,348,4 728,358,2.5 727,366,0.5",
                 "716,350,4 713,359,2.5 711,366,0.5"]
# the light gaps between the temple spikes: bright salmon where they meet the skin, fading back into the hair
TEMPLE_GAPS = ["949,118,9 932,109,8 912,99,5 895,92,1", "936,140,6 918,134,6 900,129,3 886,126,1",
               "929,166,8 912,162.5,7 895,159,4 880,157,1", "924,181.5,3.5 908,178.5,3.5 893,177,1",
               "920.5,200,10 904,198,8 888,198,5 874,199,1"]
ROOT_LIGHTS = ["1056,158,1 1055,146,4 1051,134,3 1046,124,1", "1101,184,1 1098,170,4.5 1093,158,3 1088,148,1",
               "1016,131,1 1013,124,3.5 1008,117,1", "998,124,2 990,113,5 980,101,6 964,88,5 940,74,2",
               "965,110,2 957,100,6 944,90,6 925,79,3"]
# half-lit temple between the dark hair and the lit forehead, above the glasses' arm
TEMPLE_MID = path("801,258! 836,238 871,223 905,211 920,209! 916,224 908,240 900,252 890,271! 880,271 840,264")
# strands, each typed root (at the hairline) to end, as tapered strokes. D: dark, L: lighter streaks between them
STRANDS_D = [
    "1118,190,1 1111,162,6 1101,127,8 1078,88,9 1036,50,9 990,25,7 940,8,3",
    "1082,169,1 1075,154,5 1055,119,7 1032,92,7 998,62,7 959,42,6 921,30,3",
    "1055,162,1 1050,140,6 1040,115,7 1020,88,8 990,64,8 950,45,7 910,34,3",
    "1035,145,1 1028,128,5 1012,106,7 988,84,8 950,64,8 905,50,6 860,44,2",
    "1015,132,1 1005,118,5 985,102,7 955,84,7 915,69,7 870,59,5 825,55,2",
    "997,126,2 988,118,6 974,102,8 950,86,8 908,73,7 860,66,5 815,64,2",
    "962,120,1 950,106,7 928,84,9 882,60,8 836,45,7 790,40,4",
    "974,149,1 955,138,8 932,126,11 888,115,10 851,99,9 805,88,8 767,86,4",
    "941,156,1 925,151,5 905,147,7 880,148,8 844,136,8 805,130,7 767,132,4",
    "930,177,1 918,172,5 900,170,6 880,172,5 850,170,2",
    "945,197,1 925,190,5 900,185,7 875,191,8 836,181,8 798,180,7 763,186,4",
    "920,210,1 900,208,6 878,212,9 855,216,10 817,224,9 786,238,6"]
STRANDS_L = [
    "1094,165,2 1090,154,6 1075,127,9 1048,92,10 1009,62,9 965,40,6 925,28,2",
    "1030,128,2 1025,115,6 1009,92,9 982,65,10 936,42,9 905,35,5 870,32,2",
    "1113,140,2 1109,127,8 1090,88,12 1059,54,12 1021,27,10 982,10,6",
    "1020,124,1 1000,100,4 970,80,5 930,62,5 885,52,3",
    "948,118,1 930,104,5 900,90,7 860,74,7 815,64,5 775,60,2",
    "930,140,1 905,133,5 875,130,6 840,118,6 800,110,4",
    "920,165,1 895,160,4 865,160,5 830,152,5 795,150,3"]


def _root(spec, n=3):
    """the first n points of a typed strand, tapering out: its crisp root at the hairline"""
    pts = spec.split()[:n]
    x, y, _ = pts[-1].split(",")
    pts[-1] = "%s,%s,1" % (x, y)
    return " ".join(pts)


def _thin(spec, k=0.42):
    """the same typed strand with its widths scaled by k"""
    out = []
    for q in spec.split():
        x, y, w = q.split(",")
        out.append("%s,%s,%.2f" % (x, y, max(0.6, float(w) * k)))
    return " ".join(out)


# two thin strands falling across the forehead from the point where the hairline's strands meet
FORE_STRANDS = ["996,127,2 987,137,3 975,155,3.5 966,175,3.5 962,192,3 960,205,1",
                "998,126,2.5 990,142,4.5 982,162,5 979,185,5 977,205,4 976,219,1"]

# ---------------------------------------------------------------------------------------------- lit face
# the lit shape: forehead (its top lies under the hair), brow ridge, glasses bridge, nose, the lips' front, the
# near-vertical chin / cheek contour, the jaw, up the back edge with the ear line's shoulder, the pointed tongue
# of shadow under the cheekbone, the cheek's back edge up to the glasses' arm
FACE = path("900,252! 905,225 915,200 925,140 950,100 1000,95 1060,120 1100,150 1126,196! 1127,220 1125,250 1122,280 "
            "1122,297! 1127,312 1128,335! 1113,345! 1109,365 1108,400 1109,420 1112,440 1116,455 1118,470 1120,490 "
            "1122,503 1127,515 1130.5,521 1130,527 1125,532.5 1117,536 1110,538! 1085,546 1066,551! 1068,575 1060,600 "
            "1056,612! 1052,618 1040,625 1030,633! 1026,643 1025,655 1026,668 1022,676 1012,683 1002,690 995,699 "
            "991,710! 990,740 992,770 990,787 983,797 970,803 950,810 930,810 910,805 890,795 877,783 863,770 "
            "850,753 840,743 827,730 807,717 787,700 772,683 763,667 761,643 762,610 765,570 770,520 775,491! "
            "783,486 800,484 814,480! 823,466 830,452 837.5,442.5! 852.5,452.5 870,467.5 882.5,481! 881,472.5 "
            "876,450 870,427.5 862.5,410 852.5,395 840,377.5 830,360 824,345 821,330 825,317.5 835,306 850,299! "
            "865,299.5 890,302.5 905,297! 890,271!")

# ---------------------------------------------------------------------------------------------- features
SIDEBURN = path("772.5,310! 776,311! 790,332.5 802.5,352.5 815,372.5 825,395 829,406! 820,400 805,385 792.5,365 782.5,340")
EAR_LINE = "780,487,1 787,520,4 790,553,6.5 791,587,7 789,620,6 787,650,4 787,665,1"
ARM_STREAK = "850,296,2 870,298,5 890,299.5,6 905,302,5 915,304.5,3 922.5,307.5,1"     # shadow line under the arm
CHEEK_FOLD = path("890,578! 877,603 857,623 843,637! 850,657 863,677 880,697 902,700! 887,695 877,680 868,660 865,640 "
                  "870,623 880,603")
CHEEK_FOLD_IN = "890,578,1.5 880,603,5 870,623,6 865,640,6 868,660,6 877,680,5.5 887,695,4 902,700.5,1.5"
CHEEK_FOLD_OUT = "843,637,1.5 850,657,3 863,677,3 880,696,2"
# glasses: thick arm running back over the temple into the hair, the dark hinge mass at the brow's end, the lens
# seen from the side (frame heavy on the left and bottom, thin on the nose side), its pale glare
ARM = path("800,257! 840,263 880,270 910,275.5 940,281 970,288 1000,294.5 1040,301 1064,297! 1066,312! 1040,318.4 "
           "1020,313 1000,308 970,304 940,299.5 915,295 880,289 840,281 810,276 776,273!")
HINGE = path("1045,298! 1064,297 1073,298 1077,296.5 1086,298 1093,302.5 1100,310 1104.5,319.5 1110,331 1113.6,338! "
             "1105,353! 1097,350! 1092,347.5! 1069,349.5! 1057,345! 1046,349! 1038,338 1036,326 1040,318!")
# the far lens seen edge-on: a dark band standing out beyond the bridge of the nose
BRIDGE_DARK = path("1097,350! 1113.6,338! 1127,336! 1124,350 1122,370 1121,390 1118,404! 1108,400 1096,388 1096,366")
LENS_OUT = path("1057,345! 1069,349.5! 1093,347.5! 1097,350! 1097,370 1097.5,385 1093.5,394 1090,403 1086.5,413 "
                "1083,424 1084,433 1082,439.5 1077,442 1071,440 1062,435 1053,429 1048,423! 1046.5,416 1048,405 "
                "1051,385 1054,365")
LENS_IN = path("1067.5,350! 1093,348! 1094,362 1094.5,380 1092.5,388 1089.5,395 1086.5,403 1083,413 1079,424 "
               "1074.5,430! 1066.5,423.5 1060.5,418.5 1057,414.5! 1058,408 1060.5,395 1063.5,380 1066,365")
LENS_SH = lin((1072, 350), (1066, 428), ["#d09482", "#eec4b6", "#f6dcd6", "#ebe4df"], [0, 0.17, 0.42, 1.0])
LENS_SKIN_R = path("1078,350 1094,349 1094.5,380 1090,386 1083,378 1079,366")
LENS_EYE = path("1095,360 1090,367 1087,376 1087,384 1090,389.5 1095,390")
LENS_STREAK = path("1068,354 1072,356 1070,372 1067,388 1065,402 1062,412 1058,411 1060,396 1062.5,380 1065,365")
LENS_BRIGHT = path("1084,392 1089,395 1086.5,402 1082,407 1076,406 1076,400 1079,395")
GLARE_MARK = "1084,390.5,1 1079,392.5,2.2 1074.5,396,2.6 1071,400,2.2 1068.5,404.5,1"
FRAME_HI = "1061,352,2 1058.5,370,3.5 1055.5,390,4 1052.5,408,4 1052,417,3.5 1056,424,3 1064,429.5,3 1072,434,2"
FRAME_LOW = "1047,418,1 1049.5,424.5,2.5 1055,430.5,3.5 1063,435.5,4 1071,439.5,4 1077,441,3.5 1082,438.5,2"
FRAME_EDGE = path("1067,351 1064.5,366 1062,381 1059.5,396 1057,409 1056.5,414.5! 1060,418.5 1066,423.5 1074,430",
                  closed=False)
TEMPLE_LINE = "1097,228,1 1099,245,4 1102,262,6 1105,280,7 1108,298,6 1111,312,2"
# brow: a band growing from 5 px at its tail to 12 px where it runs into the hinge; a fleck off its tail
BROW = path("938,262! 957,260.5 979.5,261.6 1002,264 1023,268 1036,274 1045.5,281 1054.5,289 1066,298! 1050,301! "
            "1040,295 1030,289 1016.7,282.5 1003,278 990,275 975,271 957,267.5")
BROW_FLECK = "927,262,1 933,261,3.5 939,263,1"
# eye in profile behind the lens: heavy upper lid, the white as a small bright wedge, the iris as a brown half
# disc on its right, the lid's skin in the arm's shadow, lower lid, the dark wedge under the eye, crow's feet
LID_SHADOW = path("985,306! 1000,309 1020,314 1040,319 1046,330! 1040,334 1030,329 1016,326 1000,325 990,325! 992,316")
LID = "972.7,327.5,1.5 982,326,4 991,325.5,5.5 1009,326,6.5 1022.7,329,7.5 1034,334,8 1042,341,7 1046,348,3"
LID_UNDER = path("976,330! 991,330 1009,331 1022,334 1034,339! 1024,343 1012,340 1003,341 1009,352! 1000,348 991,342 983,335")
EYE_W = path("1003,341! 1012,340 1023,343.4! 1024,359 1018,360.5! 1009,351.5")
IRIS = path("1024,340 1031,341 1036,348 1036,358 1031,366 1025,366 1024,355")
SOCKET_PINK = path("1036,340! 1046,348 1057,347! 1055,358 1046,362 1036,360")
LOWLID = "972.7,327.5,1 982,335,3 991,342,4 1000,348.5,4.5 1007,353.6,4.5 1018,361.6,5 1026,366,5 1030,369,2"
UNDER = path("1021.6,375! 1031.8,373! 1031,386 1029.5,399! 1026,388")
CROW = ["936.4,316,1 944,319,3.5 952,322.5,3.5 959,325.5,1", "908,331,1 920,331.5,2.5 933,332,4 942,332,3.5 948,331.5,1"]
CROW_WEDGE = path("940,341.5! 952,339 962,337.5 969,339! 976,349 984,362 991,374.5! 982,366 974,356 966,347 958,343 948,342")
# nose: the wing's crease rising to a peak with its small shaded triangle, the fold running back over the
# moustache and down the cheek, the short line down from their junction, the shaded underside with the nostril
WING_LINE = "1000,499,3.5 1010,495,5.5 1020,489,6.5 1032.5,475,6.5 1042.5,463,6 1051,454,3"
WING_TRI = path("1052,453! 1059,466 1068,484! 1056,477 1046,470 1041,464")
NASO = ("1010,502,4.5 995,500,5 980,503,5 960,506,5 942.5,509,5 927.5,511.5,5.5 915,516.5,6 907,525,6 "
        "900.5,538,5 895,554,4 891,566,1.5")
# the pale shade that widens inside the fold where it turns down the cheek (picked #d9a790, barely darker than skin)
NASO_SHADE = path("942,511! 927.5,513 916,518.5 909,527 903,539 897,555 892,567! 899,556 907,541 915,530 925,522 938,516")
NASO_Y = "1010,502,4 1011,512.5,5 1015,521,5 1022.5,530,5 1027.5,540,4 1029,548,2"
UNDER_NOSE = path("1020,519! 1045,521 1067.5,520 1082.5,526 1097.5,534 1110,538! 1100,542 1085,546 1060,552 1045,552 "
                  "1030,548! 1027.5,540 1022.5,530")
NOSTRIL = "1040,524,2 1052,527,5 1062,530,5 1070,532.5,2"
# moustache: slanted blunt end at the back, slightly notched top, bristles along the lower edge; its front runs
# into deep shadow
MOUST = path("905,611! 910,600 917.5,585 925,572.5 931,565 936,561! 939,562.5! 944,557.5! 947,559! 953,555! 957,556! 970,552 990,550 "
             "1010,549 1025,548 1045,552 1060,552 1070,550! 1072,570 1068,590 1060,604! 1050,605 "
             "1045,600 1035,597 1020,596 1000,597 980,598 960,601 940,605 920,609")
MOUST_FRONT = path("1060,546 1085,542 1104,539 1110,560 1106,588 1092,606 1070,614 1054,608 1056,580")
MOUST_FRONT_CORE = path("1062,550 1084,549 1094,564 1091,590 1076,603 1060,600 1060,575")
# mouth, open a little: the dark line from the corner, the mid-tone inside on the right, two tooth marks at the
# front; the leaf of shadow under the lower lip with its two lines
MOUTH_LINE = "909,637.5,1 920,635,4 935,632,5 952.5,629.5,4.5 967,628,3 982,626.5,1"
MOUTH_IN = path("910,636.5! 928,630 944,625.5 962,621.5 982,617.5 1011,612 1034,610.5 1046,614! 1050,618 1046,624 "
                "1035,632 1020,631.5 1005,628.5 996,627 982,627 967,629.5 948,633 929,636.5")
# teeth: the bright wedge under the moustache at the front of the mouth, with two dark marks
TEETH_W = path("1022,606.5! 1034,602 1044,600.5 1051,602! 1054,611 1050,616! 1042,612.5 1032,611")
TEETH = ["1040,612,1 1044,615,3 1049,617.5,1", "1045,608.5,1 1049,611.5,2.5 1053,614,1"]
LIP_SH = path("931,677.5! 945,671 965,666 985,666 1005,669 1020,672.5 1022.5,676! 1010,682.5 990,690 970,692.5 950,687.5 935,681")
LIP_LINES = ["943,683,1 958,679,3 975,676,3.5 990,675,2.5 1002,676,1", "950,688,1 965,688.5,2.5 980,687,2.5 992,684,1"]

# ---------------------------------------------------------------------------------------------- tones
# hair: picked top #bc4614, #a63009, #8a1a04, #7a0f06, bottom of the temple #6d0b04
HAIR_SH = lin((980, 0), (900, 260), ["#bc4614", "#a63009", "#8f1e06", "#7a0f06", "#6d0b04"], [0, 0.3, 0.55, 0.8, 1.0])
# shadow skin: #a74b3c at the temple, #994635 behind the cheek, #8d4033 on the neck; darker towards the back
SHADOW_SH = lin((0, 300), (0, 760), ["#a74b3c", "#994635", "#8d4033"])
SHADOW_BACK = lin((625, 0), (690, 0), ["#5e241ae6", "#5e241a00"])
# lit skin, a warm tan: #cb8e70 by the ear line, #d8a485, #e4bda2, #edc4ac at the front
FACE_SH = lin((770, 0), (1090, 0), ["#ca8d6f", "#d8a587", "#e3ba9f", "#edc4ac"], [0, 0.19, 0.5, 1.0])


def draw_body(c):
    fill(c, JACKET_LOW, shader=lin((0, 760), (0, 1000), ["#170506", "#110501", "#1a0806"]))
    fill(c, SHOULDER, shader=lin((0, 600), (0, 900), ["#591d19", "#7b3528", "#7f392e", "#8b483a"], [0, 0.33, 0.63, 1.0]))
    with clip(c, SHOULDER):   # the part behind H2's chin is darker: one dark tone fading out to the right
        c.drawPaint(paint(shader=lin((560, 0), (700, 0), ["#3c1814e6", "#3c181400"])))
    fill(c, SHADOW, shader=SHADOW_SH)
    with clip(c, SHADOW):
        c.drawPaint(paint(shader=SHADOW_BACK))
        taper(c, NECK_BAND, color="#6a251c", a=0.75, blur=4)
        taper(c, NECK_BACK, color="#5a1c14", a=0.8, blur=2.5)
    taper(c, NECK_LINE, color="#4e1610")
    taper(c, NECK_LINE2, color="#5a1c14", blur=0.6)
    taper(c, NECK_LINE3, color="#521812", blur=0.6)
    fill(c, JACKET_BAND, shader=lin((0, 800), (0, 1060), ["#71342a", "#73392f", "#5a2a22"]))
    fill(c, JACKET_FRONT, shader=lin((0, 810), (0, 1000), ["#210c0a", "#200b09", "#240d0a"]), blur=1.8)
    fill(c, COLLAR_WING, shader=lin((0, 790), (0, 1050), ["#ac6d58", "#b7846e", "#b48976", "#936855", "#845a4b"],
                                    [0, 0.31, 0.54, 0.81, 0.92]))
    fill(c, WING_FOLD, "#7d4335")
    fill(c, COLLAR_FRONT, shader=lin((770, 880), (835, 835), ["#c08c73", "#be8c76", "#bb9179"]))
    fill(c, COLLAR_EDGE, shader=lin((800, 900), (862, 975), ["#b88a78", "#ad867b", "#94685c"]))
    taper(c, COLLAR_LINE, color="#2e0c0a")
    for s in COLLAR_TIP_LINES:
        taper(c, s, color="#2e0c0a")


def draw_hair(c):
    fill(c, HAIR, shader=HAIR_SH)
    with clip(c, HAIR):
        for s in STRANDS_L:
            taper(c, s, color="#c2542c", a=0.5, blur=2.0)
        for s in STRANDS_D:
            taper(c, s, color="#6a0d05", a=0.42, blur=2.6)
            taper(c, _thin(s), color="#640b04", a=0.6, blur=0.7)     # a thin crisp line down the strand
            taper(c, _root(s), color="#640b04", a=0.8, blur=0.7)     # crisp where it leaves the hairline
        for s in TEMPLE_GAPS:
            taper(c, s, color="#c96a4b", a=0.7, blur=1.0)
        for s in ROOT_LIGHTS:
            taper(c, s, color="#e58f74", a=0.8, blur=0.8)
        for s in STRANDS_D[6:]:                  # the temple spikes lie over those gaps
            taper(c, _root(s, 4), color="#640b04", a=0.85, blur=0.6)
    for s in BRISTLES_BACK:
        taper(c, s, color="#6d0b04", a=0.85, blur=0.8)
    fill(c, TEMPLE_MID, "#b45844")


def draw_glasses(c):
    taper(c, TEMPLE_LINE, color=INK)
    fill(c, BROW, "#7b2d23")
    taper(c, BROW_FLECK, color="#7b2d23")
    fill(c, ARM, shader=lin((780, 0), (1040, 0), ["#761c14", "#8b352b", "#8a332a"], [0, 0.46, 1.0]))
    fill(c, BRIDGE_DARK, "#69201a")
    fill(c, LENS_OUT, "#8f4a40")
    taper(c, FRAME_HI, color="#9c584e")
    taper(c, FRAME_LOW, color="#703428")
    fill(c, LENS_IN, shader=LENS_SH)
    with clip(c, LENS_IN):
        fill(c, LENS_SKIN_R, "#d39787", a=0.6, blur=3)
        fill(c, LENS_STREAK, "#f8e0d9", blur=2)
        fill(c, LENS_BRIGHT, "#fad4d0", a=0.75, blur=2.5)
        fill(c, LENS_EYE, "#9a5a4e", blur=1.5)
    taper(c, GLARE_MARK, color="#b8948c")
    stroke(c, FRAME_EDGE, "#7a3a32", 1.4, a=0.8)
    fill(c, HINGE, shader=lin((1045, 300), (1110, 340), ["#8a3028", "#6e1e18", "#6a1d17"]))


def draw_face(c):
    fill(c, MOUST_FRONT, "#4a140f", a=0.95, blur=5)
    fill(c, MOUST_FRONT_CORE, "#370904", a=0.95, blur=3)
    fill(c, FACE, shader=FACE_SH)
    fill(c, SIDEBURN, "#7b241a")
    taper(c, EAR_LINE, color=INK)
    taper(c, ARM_STREAK, color="#8b352b")
    fill(c, CHEEK_FOLD, "#c98a78")
    taper(c, CHEEK_FOLD_IN, color=INK)
    taper(c, CHEEK_FOLD_OUT, color="#96483a")
    # eye
    for s in CROW:
        taper(c, s, color=INK)
    fill(c, CROW_WEDGE, INK)
    fill(c, LID_SHADOW, "#cf9484")
    fill(c, LID_UNDER, "#d39c8c")
    fill(c, SOCKET_PINK, "#c98478")
    fill(c, EYE_W, "#f6e4dc")
    fill(c, IRIS, "#854039")
    taper(c, LID, color=INK_D)
    taper(c, LOWLID, color=INK)
    fill(c, UNDER, INK)
    # nose
    fill(c, UNDER_NOSE, shader=lin((1020, 0), (1080, 0), ["#d09a88", "#b46a58", "#ad624f"]))
    fill(c, WING_TRI, "#c08070")
    taper(c, WING_LINE, color=FOLD)
    fill(c, NASO_SHADE, "#d6a38c")
    taper(c, NASO, color=FOLD)
    taper(c, NASO_Y, color=FOLD)
    taper(c, NOSTRIL, color="#7a3226")
    # mouth
    fill(c, MOUTH_IN, shader=lin((930, 0), (1040, 0), ["#c08570", "#b06a55", "#a65d49"]))
    taper(c, MOUTH_LINE, color=FOLD)
    fill(c, TEETH_W, "#f4e6da")
    for s in TEETH:
        taper(c, s, color="#3a2a20")
    fill(c, LIP_SH, "#b9806a")
    for s in LIP_LINES:
        taper(c, s, color="#8a4d3b")
    fill(c, MOUST, shader=lin((940, 0), (1070, 0), ["#4a1c19", "#471b18", "#3e1210"]))


# ---------------------------------------------------------------------------------------------- H4 behind him
# H4's cached picture starts at x 1070 of his key frame (the shot's cache window), but his near shoulder shows left
# of that, between H3's chin and the window. That strip is H4's own art (s20_taskforce_h4.draw_h4_left), painted
# from here under H3 and carried by H4's camera: the frame is found from the pan the canvas already carries (H3's
# camera pans monotonically), then the strip is drawn with inverse(CAM_H3) * CAM_H4.
_TAB = {}


def _h4_rel(c):
    try:
        from . import s20_taskforce as S
        if "pan" not in _TAB:
            fs = list(range(2462, 2607))
            pans = []
            for f in fs:
                m = S.CAM_H3.matrix(f)
                pans.append(-m.getTranslateX() / m.getScaleX())
            _TAB["pan"] = (pans, fs)                      # -pan rises with the frame number
        pans, fs = _TAB["pan"]
        m = c.getTotalMatrix()
        f = float(np.interp(-m.getTranslateX() / (m.getScaleX() or 1.0), pans, fs))
        inv = skia.Matrix()
        if not S.CAM_H3.matrix(f).invert(inv):
            return None
        return skia.Matrix.Concat(inv, S.CAM_H4.matrix(f))
    except Exception:
        return None


def _h4_strip(c):
    try:
        from . import s20_taskforce_h4b as H4
        left = getattr(H4, "draw_h4_left", None)   # (its cache window in s20_taskforce.py now reaches x 880): no strip
    except Exception:
        left = None
    rel = _h4_rel(c)
    if left is None or rel is None:
        return
    with xf(c, m=rel):
        with clip(c, rect(898, 100, 176, 1020)):
            with layer(c, blur=1.5):
                left(c)


def draw_h3(c):
    _h4_strip(c)
    draw_body(c)
    draw_face(c)
    draw_hair(c)                 # the hair's typed hairline covers the top of the lit shape
    for s in FORE_STRANDS:
        taper(c, s, color=INK)
    draw_glasses(c)
