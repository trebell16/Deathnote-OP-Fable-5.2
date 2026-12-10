"""Shot 23, creature E: the gold skull encrusted with jewels (three-quarter profile, facing right). A diadem of two bands wraps the skull, slanting down to the right, a dark groove between them; the gold below is an OPENWORK: thick pale ribs round big dark cavities (temple, jaw), a dark hollow between the temple and the face; a pale silver bar stone sits in the eye socket; a blade (flange) hangs beside the snout; fangs hang from the upper jaw and stand in the lower jaw. The back of the skull (left) is in olive shadow with dull lace, a diagonal strap and a pendant of big stones that runs on under the jaw. Every lit rib and every cavity is a closed shape typed from cavities), no smooth plates any more. The shadow side gets rows of outlined cells generated between typed guide curves (cell_rows). Crown: scalloped lower edge typed round every stone, stones in dark seats with a bezel ring, wavy strip + worm cavities re-read. Under-jaw pendant re-read at 2904. 2920, 2902..2956: scale 1.000 +- 0.002), so the shot file places it with a pure translation (par 1.0). Read on (pass 6): #5f5a3c, cavity #48402a / #3c3623, deep #2e2115 / #292422, groove #432c2a, black #0a0a05; stones red #d43c6f / #921145, blue #1f447c, light blue #7ca0c3, green #78b273, silver #e1dfdb."""
import math

from dn import *
import skia

from .s23_shinigami_cam import cam_D

KEY = 2920
PAR = 1.0
INK = "#3a3214"
LT, GD, MID, DIM = "#e2dc9a", "#c8c172", "#aaa354", "#888140"
HALF, CAV_OL, DEEP, BLK = "#57522c", "#3a331e", "#261f13", "#0b0a06"
GOLD, GOLD_MID, GOLD_SH = "#bdb45a", "#968c3c", "#5e5622"        # (shadow side, pass 4)


def _shift(x, y, f_from):
    a, b = cam_D(f_from), cam_D(KEY)
    return x + b[0] - a[0], y + b[1] - a[1]


def _sh(spec, f_from):
    """a point string typed in another frame's screen coordinates -> key-frame coordinates (pure pan shift)"""
    out = []
    for tok in spec.split():
        v = tok.rstrip("!").split(",")
        x, y = _shift(float(v[0]), float(v[1]), f_from)
        out.append("%.1f,%.1f" % (x, y) + ("," + v[2] if len(v) > 2 else "") + ("!" if tok.endswith("!") else ""))
    return " ".join(out)


# ------------------------------------------------------------------------------------------------------
# silhouette and shadow side
# ------------------------------------------------------------------------------------------------------
SIL = path("790,470 820,425 870,385 930,358 985,345 1070,343 1145,335 1199,368 1261,385 1315,423 1349,481 1360,540 "
           "1362,612 1364,672 1383,812 1375,845 1335,858 1300,870 1240,860 1200,850 1170,870 1160,905 1190,925 "
           "1239,1005 1236,1066 1206,1078 1171,1069 1120,1060 1085,1090 1090,1180 1075,1290 1060,1420! 760,1420! "
           "770,1000 780,700")
MOUTH = path("1160,800 1200,790 1232,812 1240,850 1300,885 1330,880 1300,960 1262,975 1240,965 1200,940 1170,930 "
             "1150,905 1140,860")
STRAP = path("880,700 915,680 990,760 1060,860 1075,905 1040,920 1000,870 940,790")
STRAP_EDGES = ["915,682,2 990,760,3 1060,860,3 1072,900,2", "882,702,2 940,790,3 1000,870,3 1040,918,2"]
CHEVRON = path("941,746 952,742 975,772 992,806 1000,790 1004,770 1010,776 1006,812 996,826 984,820 962,790 944,760")
LOOP = "930,838 955,830 985,850 997,890 995,940 978,962 955,955 940,925 935,880"
LOOP_IN = "950,860,3 962,890,4 958,925,3"
BACK_STRANDS = ["912,575,2 925,600,5 940,620,5 958,640,2", "935,572,2 950,590,4 975,600,4 985,625,2",
                "958,640,2 948,660,4 930,668,2", "850,880,2 880,905,5 900,950,5 896,990,2",
                "1000,930,2 1020,975,5 1040,1020,5 1036,1060,2"]
# rows of dull lace on the back: typed guide curves that follow the curve of the skull; cell_rows() fills the
# band between two neighbouring guides with outlined cells of seeded length (cells 25..50 px, ribs 4..6 px)
LACE_GUIDES = ["792,480 782,560 778,650 784,740 798,830", "828,462 816,545 812,640 818,730 834,812",
               "866,452 852,540 848,630 856,718 872,796", "905,466 892,550 888,640 896,716",
               "946,496 936,570 932,640 938,690"]
LACE_GUIDES_LOW = ["800,900 812,990 836,1080 850,1180 856,1290", "842,930 858,1010 880,1090 898,1180 904,1290",
                   "905,1010 925,1070 945,1150 955,1230 958,1300", "968,1070 990,1120 1010,1180 1020,1250 1020,1310",
                   "1040,1060 1056,1110 1066,1170 1070,1240 1066,1300"]
PENDANT_RIBS = ["860,892,6 872,905,8 884,915,6", "880,812,5 898,835,8 908,862,8 912,888,5", "933,916,5 944,940,8 950,965,7",
                "800,822,5 808,850,8 822,884,6", "838,934,5 850,952,8 866,972,6", "915,985,5 925,1005,7 922,1030,5",
                "985,965,5 992,990,7 990,1015,5"]
BLACK_HOLE = path("1003,720 1020,712 1048,718 1064,745 1068,800 1058,832 1040,842 1018,832 1006,800 1002,756")
TONGUE = "996,996 1014,985 1036,1000 1052,1028 1044,1038 1026,1030 1012,1018 998,1012"
UNDER_LIT = [_sh(s, 2904) for s in [
    "1215,935 1240,927 1265,940 1274,970 1270,1000 1252,1010 1235,1020 1220,1010 1222,985 1215,960",
    "1065,1010 1100,990 1130,1000 1150,1020 1165,1040 1140,1045 1100,1035 1070,1030",
    "1192,822 1220,812 1246,826 1258,860 1262,905 1246,925 1238,890 1236,856 1212,838"]]
UNDER_HALF = [_sh(s, 2904) for s in [
    "1105,905 1150,900 1165,920 1160,950 1130,960 1107,940",
    "1140,1045 1170,1030 1200,1062 1240,1076 1262,1080 1150,1085",
    "1030,930 1052,915 1062,950 1058,990 1040,1000 1028,965"]]
UNDER_CAV = [_sh(s, 2904) for s in ["1232,958 1242,952 1252,962 1250,976 1238,978", "1226,842 1238,846 1244,870 1236,880 1228,862"]]

# ------------------------------------------------------------------------------------------------------
# crown: two bands (olive on the shadow side, pale gold from x ~1060), groove between, scalloped lower edge
# ------------------------------------------------------------------------------------------------------
UP_BAND = ("925,402 950,386 985,354 1010,346 1050,343 1078,350 1092,344 1112,338 1150,336 1185,350 1201,360 1222,368 "
           "1244,378 1266,389 1291,403 1316,420 1337,455 1348,481 1357,499 1360,516 1350,531 1300,523 1240,514 "
           "1180,505 1118,496 1060,491 1000,488 930,484")
LOW_BAND = ("880,507 940,500 1001,504 1084,511 1159,521 1234,532 1287,539 1359,546 1366,572 1362,600 "
            "1357,606 1341,612 1326,605 1319,599 1301,608 1273,606 1251,592 1237,574 1226,581 1201,587 1176,579 "
            "1166,564 1155,567 1137,576 1109,578 1084,567 1069,558 1055,563 1037,567 1016,562 1000,553 985,557 "
            "960,563 920,561 880,553")
TOP_LIGHT = "1150,338,2 1186,351,4 1222,368,7 1262,387,7 1294,405,4 1318,424,2"     # pale edge along the top
GROOVE = "930,491,8 1045,498,13 1122,504,14 1199,514,15 1276,529,15 1353,541,10"
WAVE = ("962,438,3 990,431,4 1006,436,4 1021,433,5 1037,426,6 1055,430,7 1073,442,10 1087,449,12 1109,447,8 "
        "1130,440,6 1144,443,6 1159,456,8 1176,466,9 1194,463,7 1212,462,6 1230,469,7 1244,480,8 1262,485,7 "
        "1278,478,6 1294,478,6 1308,486,7 1326,489,7 1344,486,4")
CROWN_WORMS = [
    "1090,360,4 1100,354,7 1112,356,7 1120,362,4", "1094,372,6 1104,369,12 1114,374,12 1117,381,6",
    "1087,402,4 1095,401,9 1101,409,9 1098,419,4", "1159,345,3 1172,347,5 1186,355,3",
    "1137,370,3 1150,366,6 1165,372,6 1178,384,3", "1280,436,6 1287,441,13 1291,449,6",
    "1166,392,3 1172,402,6 1176,414,3", "1262,404,3 1272,410,5 1280,420,3", "1246,455,3 1256,462,5 1268,462,3",
    "1322,470,3 1330,480,5 1336,494,3", "1160,484,3 1172,488,5 1186,486,3", "1236,494,3 1246,500,5 1258,499,3",
    # lower band: notches between the stones
    "1069,546,3 1072,555,6 1071,563,3", "1157,536,3 1163,548,7 1166,560,3", "1238,556,3 1244,568,7 1250,582,3",
    "1322,566,3 1325,580,5 1324,594,3",
]

TEMPLE_HALF = ("984,640 990,612 1006,590 1030,574 1060,574 1090,578 1126,584 1128,620 1125,660 1122,700 1112,716 "
               "1120,752 1124,790 1118,815 1104,826 1100,850 1078,858 1052,850 1050,826 1064,815 1068,780 1066,750 "
               "1056,730 1040,716 1018,708 1000,695 988,670")
TEMPLE_LIT = [
    # top lump with the arm down the left edge
    ("1012,585 1033,577 1058,579 1082,592 1087,605 1070,603 1052,602 1043,613 1044,628 1050,638 1037,643 1023,639 "
     "1010,640 1002,648 993,660 986,650 985,633 995,620 1007,607 1009,593", 2),
    # the bright upright rib under the lower band, with the tongue to the left between the two cavities
    ("1087,583 1117,582 1121,600 1117,620 1103,627 1103,640 1105,657 1117,660 1120,673 1118,693 1113,707 1103,710 "
     "1090,707 1087,693 1083,680 1070,670 1055,663 1042,650 1050,642 1067,645 1082,640 1087,623 1087,603", 1),
    # the bar under the long cavity
    ("990,670 1008,660 1030,675 1050,690 1070,696 1087,708 1080,720 1067,727 1053,717 1040,715 1027,713 1007,712 "
     "993,720 983,707 985,687", 2),
]
# the stem down to the jaw: a narrow ridge and a dimmer one beside it (ridge lines with widths)
STEM_RIBS = [("1080,712,13 1073,735,15 1070,760,12 1066,792,8", 1), ("1110,760,7 1114,785,10 1108,808,7", 2),
             ("986,752,5 982,780,9 988,806,9 998,824,5", 2)]
TEMPLE_CAV = [
    ("1050,607 1067,605 1080,610 1085,623 1080,638 1067,642 1053,635 1046,622", 0),
    ("1010,643 1023,640 1037,657 1057,670 1077,673 1083,687 1070,693 1053,687 1033,673 1013,657", 0),
    ("1105,628 1117,625 1121,640 1118,657 1107,655 1103,642", 0),
    ("1090,726 1100,722 1106,740 1104,760 1094,768 1088,748", 0),          # slot in the stem
    ("1000,694 1014,688 1030,694 1036,706 1028,716 1012,718 1001,708", 0),  # cell in the bar (seen at 2904)
]
TEMPLE_GLINT = [(1094, 668, 7, 24, 0), (1072, 700, 10, 6, 10), (1098, 600, 9, 12, 0), (1028, 590, 14, 6, -8),
                (1000, 630, 6, 10, 15), (1066, 652, 12, 5, 10)]
# the hollow between temple and face: dim ribs in the shade, a black core
HOLLOW = path("1122,600 1150,590 1200,594 1256,604 1258,642 1236,668 1204,690 1204,740 1225,790 1210,800 1180,800 "
              "1160,806 1140,800 1128,770 1120,720 1124,660")
HOLLOW_RIBS = ["1150,602,8 1158,625,14 1162,650,12 1160,668,6", "1172,594,6 1200,600,10 1230,604,10 1252,612,6",
               "1198,618,6 1220,630,12 1245,640,8", "1128,625,6 1136,650,10 1134,672,6",
               "1150,755,8 1170,765,14 1195,770,10", "1215,770,6 1225,790,10 1222,806,6"]
HOLLOW_CORE = "1128,672 1150,668 1175,676 1190,700 1188,735 1170,750 1145,745 1130,725"

FACE_SIDE = ("1332,728 1345,715 1350,700 1345,740 1338,790 1338,830 1322,846 1300,846 1304,826 1306,808 1298,790 "
             "1284,780 1282,764 1295,756 1315,742")
FACE_LIT = ("1203,700 1223,698 1240,694 1252,686 1258,700 1260,725 1262,748 1272,756 1290,748 1310,736 1328,722 "
            "1332,728 1315,742 1295,756 1282,764 1284,780 1298,790 1306,808 1304,826 1296,840 1275,843 1252,836 "
            "1238,828 1236,810 1240,792 1250,780 1252,766 1242,747 1228,733 1212,720")
BROW_LIT = ("1266,622 1285,617 1305,614 1330,612 1350,616 1362,622 1364,640 1362,662 1357,680 1348,682 1346,664 "
            "1338,650 1322,644 1300,642 1278,646 1265,652 1258,662 1253,655 1257,638")
STRAND = "1183,655 1203,652 1215,660 1217,677 1212,693 1203,702 1193,693 1200,677 1197,663 1185,662"
FACE_CAV = [("1218,660 1233,655 1250,660 1255,673 1250,688 1233,693 1220,687 1217,673", 0)]
SOCKET = ("1263,657 1278,649 1303,645 1327,647 1345,660 1348,680 1343,703 1333,723 1317,727 1300,723 1287,727 "
          "1277,747 1267,757 1260,747 1263,727 1262,700 1261,673")
SOCKET_DARK = ("1263,660 1276,654 1281,690 1288,712 1300,722 1314,726 1312,740 1296,750 1277,752 1267,757 1260,747 "
               "1263,727 1262,700")
BAR = path("1278,660 1290,652 1310,649 1323,657 1327,680 1323,703 1313,718 1300,720 1287,710 1280,687")
FLANGE = "1333,693 1353,687 1370,707 1380,747 1383,793 1382,827 1375,847 1357,843 1340,827 1333,793 1330,747 1332,713"
FLANGE_LIT = ("1347,692 1357,690 1370,707 1380,747 1383,793 1382,827 1375,847 1357,845 1340,832 1334,812 1338,798 "
              "1350,794 1362,790 1368,770 1370,745 1364,720 1356,704")
CREASES = ["1253,777,2 1265,771,4 1277,768,2", "1255,782,2 1262,793,4 1260,801,2", "1270,808,2 1280,805,4 1287,800,2",
           "1252,823,2 1257,828,4 1264,827,2", "1278,826,2 1281,832,3 1283,838,2", "1249,818,2 1256,814,3 1263,820,2",
           "1267,806,2 1273,803,3 1280,812,2", "1355,800,2 1359,810,4 1361,822,2", "1228,790,2 1236,800,3 1234,812,2",
           "1290,735,2 1300,748,4 1304,764,2"]
FACE_GLINT = [(1236, 735, 14, 24, 15), (1300, 628, 24, 7, -5), (1266, 800, 12, 8, 0), (1360, 820, 9, 16, 5),
              (1355, 650, 4, 14, 0)]
ROOT = "1186,790,6 1192,810,12 1193,830,9"       # dim rib down to the back tooth

JAW_HALF = ("1049,812 1068,803 1102,801 1124,809 1136,809 1152,806 1158,818 1155,853 1149,890 1139,918 1146,937 "
            "1161,959 1168,978 1183,990 1199,993 1230,1003 1246,1009 1243,1021 1233,1028 1230,1040 1236,1059 "
            "1230,1074 1211,1079 1183,1079 1161,1065 1136,1043 1108,1015 1077,984 1058,959 1049,928 1044,884 1043,846")
JAW_LIT = [
    # left rib of the ramus, running on into the bar that carries the fang
    ("1052,818 1068,806 1093,804 1103,813 1103,840 1101,868 1105,893 1113,912 1124,924 1138,923 1146,937 1158,956 "
     "1166,974 1177,990 1168,993 1155,987 1139,974 1124,960 1108,949 1097,943 1099,928 1096,909 1089,887 1082,874 "
     "1072,873 1063,878 1058,868 1052,846", 1),
    # right strand of the ramus
    ("1138,810 1152,806 1158,818 1156,853 1150,887 1141,918 1135,915 1138,884 1139,853 1138,828", 1),
    # body of the jaw to the chin
    ("1060,948 1077,945 1097,943 1108,949 1124,960 1139,974 1155,987 1168,993 1186,996 1205,999 1230,1005 1246,1009 "
     "1244,1020 1235,1027 1230,1040 1237,1058 1231,1074 1211,1079 1185,1079 1163,1066 1138,1044 1110,1016 1078,984 "
     "1061,963", 1),
]
JAW_RIM = "1049,872,3 1052,905,6 1057,932,6 1063,950,3"                # thin outer rib left of the lower cavity
JAW_CAV = [
    ("1105,818 1121,812 1135,815 1136,840 1135,868 1130,893 1124,912 1116,909 1108,890 1104,862 1104,837", 1),
    ("1063,879 1074,874 1085,878 1093,893 1097,915 1098,934 1089,945 1077,943 1069,934 1064,915 1061,896", 0),
    ("1073,956 1090,952 1112,962 1134,978 1149,990 1144,1000 1126,998 1104,990 1084,976", 0),
    ("1162,1021 1171,1016 1176,1028 1179,1042 1186,1050 1177,1053 1168,1045 1163,1034", 0),
    ("1188,1024 1197,1022 1201,1032 1197,1045 1188,1049 1185,1038", 1),
]
JAW_CORE = "1072,918 1084,914 1095,920 1096,934 1088,942 1076,940"       # the purple-black bottom of that cavity
JAW_EDGE_SH = "1050,935,6 1078,988,14 1110,1020,14 1138,1048,12 1165,1070,8"     # shade along the under edge
JAW_GLINT = [(1082, 838, 14, 22, 10), (1118, 944, 20, 9, 25), (1215, 1060, 14, 10, 0), (1206, 1012, 26, 6, 10),
             (1146, 850, 4, 26, 5), (1150, 1006, 16, 7, 35)]
TEETH_UP = [("1183,808 1191,805 1197,812 1196,830 1190,838 1184,828", 2),
            ("1201,818 1207,815 1213,820 1214,846 1209,856 1203,848", 1),
            ("1221,838 1231,833 1241,838 1238,856 1228,874 1207,893! 1210,872 1215,852", 0),
            ("1244,842 1251,839 1257,843 1257,866 1252,876 1245,868", 0),
            ("1260,848 1266,845 1272,849 1272,874 1267,884 1261,876", 0),
            ("1275,850 1281,847 1287,851 1288,878 1283,889 1276,880", 0),
            ("1290,852 1296,849 1302,853 1303,880 1298,891 1291,882", 0),
            ("1305,850 1311,847 1317,851 1317,874 1312,884 1306,876", 0),
            ("1319,845 1325,841 1331,846 1330,862 1325,870 1320,863", 1)]
TEETH_LOW = [("1193,919! 1199,945 1200,975 1190,980 1181,975 1185,950", 0),
             ("1203,952 1208,948 1213,953 1214,986 1208,990 1203,985", 0),
             ("1217,960 1222,956 1228,961 1229,993 1223,997 1218,992", 0),
             ("1232,965 1237,961 1243,966 1244,998 1238,1002 1233,997", 0),
             ("1247,970 1252,967 1257,972 1257,1000 1252,1004 1248,1000", 1)]
FANG_SHADE = ["1221,838 1227,836 1222,858 1207,893 1210,872 1215,852", "1193,919 1195,945 1191,979 1181,975 1185,950"]

# ------------------------------------------------------------------------------------------------------
# stones: (cx, cy, rx, ry, rot, kind, bezel)   kind r/g/b/l(light blue)/w(silver)/B(deep blue)/d(dim red)
# ------------------------------------------------------------------------------------------------------
STONES = [
    # crown, upper band: the big row, then the small row under the wavy strip
    (1032, 379, 46, 34, -6, "b", 1), (1141, 409, 20, 19, 0, "g", 1), (1223, 418, 42, 28, -4, "r", 1),
    (1312, 430, 17, 34, -35, "g", 1), (1130, 340, 21, 9, 4, "B", 0),
    (1047, 459, 10, 13, 0, "w", 0), (1127, 471, 16, 18, 0, "g", 1), (1210, 483, 13, 16, 0, "g", 1),
    (1281, 503, 13, 14, 0, "w", 1), (1333, 512, 9, 10, 0, "B", 1), (1355, 512, 4, 9, 0, "l", 0),
    # crown, lower band
    (953, 526, 23, 23, 0, "g", 0), (1037, 533, 18, 20, 0, "l", 1), (1118, 537, 34, 27, 0, "r", 1),
    (1203, 554, 26, 20, 6, "l", 1), (1288, 570, 31, 26, 4, "r", 1), (1340, 580, 15, 20, 8, "w", 1),
    (1370, 587, 6, 15, 0, "l", 0),
    # shadow side of the crown
    (966, 460, 11, 12, 0, "r", 0), (940, 395, 7, 7, 0, "w", 0), (832, 482, 10, 14, 0, "g", 0),
    (892, 517, 18, 18, 0, "l", 0), (848, 425, 12, 12, 0, "d", 0), (893, 440, 9, 9, 0, "g", 0),
    # pendant down the back
    (827, 790, 11, 16, 0, "w", 1), (860, 858, 23, 36, -8, "g", 1), (905, 943, 27, 32, 0, "b", 1),
    (952, 1013, 30, 38, 0, "r", 1), (790, 731, 14, 20, 0, "B", 0), (783, 897, 8, 12, 0, "r", 0),
    # pendant under the jaw, read at 2904 and carried by the pan (2904 x - 202.8, y + 222.2)
    (1012, 1092, 22, 30, 0, "w", 1), (1070, 1114, 10, 27, 0, "B", 0), (837, 1102, 15, 28, 0, "g", 0),
    (872, 1154, 17, 22, 0, "w", 1), (897, 1192, 25, 30, 0, "b", 1), (983, 1204, 28, 37, 0, "r", 1),
    (989, 1262, 22, 20, 0, "w", 0), (1067, 1260, 14, 34, 0, "r", 0),
]
SPARKLE = (938, 336)
STONE_COL = {"r": ("#ffb4cf", "#d43c6f", "#921145", "#3c0718"), "g": ("#d6ffd8", "#78b273", "#3d8a4a", "#12301a"),
             "b": ("#cfe4ff", "#3f6cb4", "#1f447c", "#0a1430"), "l": ("#ffffff", "#a9c8e6", "#5c88ba", "#1c2c50"),
             "w": ("#ffffff", "#e1dfdb", "#9a9894", "#3c3a38"), "B": ("#8fa6e0", "#2a3c80", "#141c48", "#06081a"),
             "d": ("#c05a70", "#7a1630", "#480a1c", "#1c0408")}


def stone(c, x, y, rx, ry, rot, kind, bezel):
    """a cabochon in its setting: dark seat (heavier on the upper left), a thin gold bezel ring that catches the
    light on the lower right, the body that darkens to its rim, two facet planes towards the light, reflected
    light in the lower right, a soft white glint"""
    hi, mid, lo, dk = STONE_COL[kind]
    r = max(rx, ry)
    if bezel:
        with xf(c, -1.2, -1.2):
            fill(c, ellipse(x, y, rx + 6.5, ry + 6.5, rot), "#2c2412", blur=1.4)
        stroke(c, ellipse(x, y, rx + 3.2, ry + 3.2, rot), "#8f8850", 2.4 if r < 20 else 3.6, a=0.9, closed=True, blur=0.6)
        with clip(c, rect(x, y, rx + 9, ry + 9)):
            stroke(c, ellipse(x, y, rx + 3.2, ry + 3.2, rot), "#e2dca0", 1.8, a=0.8, closed=True, blur=0.6)
    fill(c, ellipse(x, y, rx + 1.6, ry + 1.6, rot), "#14110a")
    body = ellipse(x, y, rx, ry, rot)
    fill(c, body, shader=rad((x - rx * 0.15, y - ry * 0.2), r * 1.15, [mid, lo, dk], [0, 0.5, 1.0]))
    with clip(c, body):
        with xf(c, x, y, rot=rot):
            fill(c, "%.1f,%.1f! %.1f,%.1f! %.1f,%.1f! %.1f,%.1f!" % (-0.62 * rx, -0.05 * ry, -0.12 * rx, -0.68 * ry,
                                                                    0.42 * rx, -0.34 * ry, -0.1 * rx, 0.12 * ry),
                 hi, a=0.5, blur=r * 0.16)
            if r > 20:        # the big stones show a second, dimmer facet below the first
                fill(c, "%.1f,%.1f! %.1f,%.1f! %.1f,%.1f! %.1f,%.1f!" % (-0.5 * rx, 0.2 * ry, 0.05 * rx, 0.22 * ry,
                                                                        0.3 * rx, 0.62 * ry, -0.25 * rx, 0.66 * ry),
                     mid, a=0.45, blur=r * 0.14)
            fill(c, ellipse(0.32 * rx, 0.5 * ry, rx * 0.5, ry * 0.22, -20), mid, a=0.4, blur=r * 0.2)
            fill(c, ellipse(-0.22 * rx, -0.34 * ry, rx * 0.26, ry * 0.2, -25), "#ffffff", a=0.9, blur=r * 0.12)
        stroke(c, body, dk, 2.5, a=0.6, closed=True, blur=1.2)


def half(c, spec, color=HALF, blur=2.2):
    """a bed of gold turned away from the light (olive)"""
    fill(c, path(spec), color, blur=blur)


def lit(c, spec, tone=0, rib=False):
    """a lit rib (closed outline, or a ridge line with widths when rib=True): the ground turns olive round it, an
    olive turning band runs inside the typed outline, so the pale core is narrower than the shape; shade on the
    lower-left inner edge and a lighter core (tone 0 full light, 1 gold, 2 dim)"""
    pp = taper_path(spec) if rib else path(spec)
    stroke(c, pp, HALF, 5, a=0.9, closed=True, blur=2.0)
    fill(c, pp, (GD, MID, DIM)[tone], blur=0.8)
    stroke(c, pp, "#463e1c", 1.3, a=0.5, closed=True, blur=0.6)
    with clip(c, pp):
        stroke(c, pp, "#6e6936", 11, a=0.85, closed=True, blur=2.6)
        with xf(c, 4, -4):
            stroke(c, pp, "#6a6536", 8, a=0.55, closed=True, blur=3.5)
        with xf(c, 2, -2):
            fill(c, pp, (LT, GD, MID)[tone], a=0.35, blur=8)


def cav(c, spec, tone=0):
    """a cavity of the openwork: the gold turns olive into it, the hole itself is dark and deepest away from its
    lower-right rim (tone 0 dark olive, 1 deep brown, 2 black, 3 a shallow olive one)"""
    pp = path(spec)
    stroke(c, pp, "#6a6436", 5, a=0.7, closed=True, blur=2.0)
    fill(c, pp, (CAV_OL, DEEP, BLK, "#55502c")[tone], blur=0.8)
    stroke(c, pp, "#231c0d", 2.2, a=0.8, closed=True, blur=0.7)
    with clip(c, pp):
        with xf(c, -3, -3):
            fill(c, pp, ("#2a2415", "#15110a", "#000000", "#3c3722")[tone], a=0.8, blur=4.5)
    with clip(c, pp, diff_=True):
        with xf(c, 1.5, 2.0):
            stroke(c, pp, LT, 2.0, a=0.35, closed=True, blur=1.2)       # lit lip on the lower right


def worm(c, spec):
    """a worm cavity of the crown (centre line + widths): brown, not black, with a dark upper lip"""
    taper(c, _w(spec, 1.7), color="#7a7440", a=0.7, blur=2.2)
    taper(c, spec, color="#3e3418", blur=0.9)
    with xf(c, -0.8, -1.2):
        taper(c, _w(spec, 0.45), color="#1e170a", a=0.8, blur=0.8)


def glints(c, table, a=0.55):
    for x, y, rx, ry, rot in table:
        fill(c, ellipse(x, y, rx, ry, rot), "#ece8b8", a=a, blur=min(rx, ry) * 0.7)


def cell_rows(c, guides, key, rib="#6c6638", a=0.75):
    """openwork of the shadow side: the band between two neighbouring typed guides is cut into cells of seeded
    length; every cell is a rounded, slightly lopsided hole with a dull rib round it, so the lace runs in rows
    that follow the form of the skull"""
    rows = [sample_spline(g, closed=False, step=5.0)[0] for g in guides]
    for gi in range(len(rows) - 1):
        ra, rb = rows[gi], rows[gi + 1]
        na, nb = len(ra), len(rb)
        rg = rng_for("s23", "E", key, gi)
        i = int(rg.random() * 3)
        while i < na - 4:
            n = int(4 + rg.random() * 9)
            j = min(i + n, na - 1)
            ia, ja = i, j
            ib, jb = int(round(i * (nb - 1.0) / (na - 1.0))), int(round(j * (nb - 1.0) / (na - 1.0)))
            pa0, pa1, pb0, pb1 = ra[ia], ra[ja], rb[ib], rb[jb]
            am, bm = ra[(ia + ja) // 2], rb[(ib + jb) // 2]
            e0, e1 = 0.12 + rg.random() * 0.1, 0.86 - rg.random() * 0.1
            jx = lambda k=11.0: (rg.random() - 0.5) * k

            def L(p, q, t):
                return float(p[0]) + (float(q[0]) - float(p[0])) * t + jx(), float(p[1]) + (float(q[1]) - float(p[1])) * t + jx()

            pts_ = [L(pa0, pb0, e0), L(am, bm, e0 - 0.06), L(pa1, pb1, e0), L(pa1, pb1, 0.5),
                    L(pa1, pb1, e1), L(am, bm, e1 + 0.06), L(pa0, pb0, e1), L(pa0, pb0, 0.5)]
            # pull both ends in so a rib is left between two cells of a row
            cx_, cy_ = sum(p[0] for p in pts_) / 8.0, sum(p[1] for p in pts_) / 8.0
            pts_ = [(cx_ + (x - cx_) * 0.88, cy_ + (y - cy_) * 0.86) for x, y in pts_]
            pp = path(" ".join("%.1f,%.1f" % p for p in pts_))
            i = j + 1
            if rg.random() < 0.22:              # a gap in the net: the bed shows
                continue
            stroke(c, pp, rib, 3.4, a=a, closed=True, blur=1.2)
            with xf(c, 1.0, -1.2):
                stroke(c, pp, "#948c4c", 1.2, a=a * 0.4, closed=True, blur=0.7)
            fill(c, pp, "#15130b", a=0.9, blur=1.2)


def draw_back(c):
    fill(c, SIL, shader=lin((1300, 500), (800, 900), ["#4a4628", "#34321e", "#22200f", "#12110a"], [0, 0.35, 0.7, 1.0]))
    with clip(c, SIL):
        cell_rows(c, LACE_GUIDES, "net", rib="#625c32", a=0.7)
        cell_rows(c, LACE_GUIDES_LOW, "netlow", rib="#565028", a=0.6)
        for s in BACK_STRANDS:
            taper(c, _w(s, 1.6), color="#7c7640", a=0.75, blur=2.0)
            with xf(c, 1.5, -2):
                taper(c, _w(s, 0.5), color="#a69e56", a=0.5, blur=1.2)
        fill(c, STRAP, "#26240f", blur=3)
        for s in STRAP_EDGES:
            taper(c, _w(s, 2.2), color="#8a8448", a=0.85, blur=1.0)
            with xf(c, 1.0, -1.2):
                taper(c, _w(s, 0.7), color="#b8b068", a=0.6, blur=0.8)
        stroke(c, path(LOOP), "#4a4424", 9, a=0.8, closed=True, blur=1.6)
        stroke(c, path(LOOP), "#989050", 5.5, a=0.9, closed=True, blur=1.0)
        with xf(c, 1.2, -1.2):
            stroke(c, path(LOOP), "#c2ba70", 1.8, a=0.6, closed=True, blur=0.8)
        taper(c, _w(LOOP_IN, 1.6), color="#989050", a=0.85, blur=1.0)
        for s in PENDANT_RIBS:
            lit(c, s, 2, rib=True)
        fill(c, CHEVRON, shader=lin((1010, 760), (940, 800), [GOLD, GOLD_MID, GOLD_SH]), blur=1.0)
        stroke(c, CHEVRON, INK, 1.6, a=0.7, closed=True)
        # the back sinks into the dark on the far left and at the bottom
        fill(c, path("740,440 800,430 826,600 812,800 836,1000 880,1200 900,1440 740,1440"), "#050403", a=0.9, blur=38)
        fill(c, path("740,1300 1100,1310 1100,1440 740,1440"), "#050403", a=0.6, blur=45)
        # pendant gold under the jaw
        for s in UNDER_HALF:
            half(c, s, "#56512c")
        lit(c, TONGUE, 0)
        for s in UNDER_LIT:
            lit(c, s, 1)
        for s in UNDER_CAV:
            cav(c, s, 1)
        fill(c, BLACK_HOLE, "#0d0b08", blur=3)
        fill(c, MOUTH, "#0b0906", blur=3)


def draw_crown(c):
    for band in (UP_BAND, LOW_BAND):
        pp = path(band)
        fill(c, pp, shader=lin((960, 0), (1140, 0), ["#4c4828", "#6a6538", "#a69f50", "#c8c068"], [0, 0.4, 0.75, 1.0]), blur=1.0)
        with clip(c, pp):
            with xf(c, 3, -4):
                stroke(c, pp, "#6f6a38", 8, a=0.6, closed=True, blur=3)        # olive along the lower edge
            fill(c, path("1100,330 1380,330 1380,620 1180,620 1140,470"), LT, a=0.35, blur=30)
        stroke(c, pp, INK, 2.2, a=0.85, closed=True, blur=0.9)
    taper(c, TOP_LIGHT, color="#f1eed0", a=0.75, blur=1.6)
    taper(c, GROOVE, color="#2e2118", blur=1.0)
    taper(c, _w(GROOVE, 0.35), color="#120c08", a=0.8, blur=1.0)
    taper(c, WAVE, color="#3c2f18", blur=0.9)
    with xf(c, 1.5, 2.5):
        taper(c, _w(WAVE, 0.3), color="#e4dea4", a=0.5, blur=1.0)             # lit lip under the wavy strip
    for w in CROWN_WORMS:
        worm(c, w)


def draw_lace(c):
    # hollow between temple and face
    fill(c, HOLLOW, "#221f14", blur=4)
    with clip(c, HOLLOW):
        for s in HOLLOW_RIBS:
            taper(c, s, color="#55502c", a=0.9, blur=2.2)
            with xf(c, 2, -2):
                taper(c, _w(s, 0.45), color="#787240", a=0.7, blur=1.6)
        fill(c, path(HOLLOW_CORE), "#0e0c08", a=0.85, blur=7)
    # temple
    half(c, TEMPLE_HALF)
    for s, t in STEM_RIBS:
        lit(c, s, t, rib=True)
    for s, t in TEMPLE_LIT:
        lit(c, s, t)
    for s, t in TEMPLE_CAV:
        cav(c, s, t)
    fill(c, BLACK_HOLE, "#0d0b08", blur=2.5)
    glints(c, TEMPLE_GLINT)
    # face
    taper(c, ROOT, color="#6a6538", a=0.9, blur=2.0)
    half(c, FLANGE, "#3a311f", blur=1.5)
    half(c, "1196,650 1230,640 1262,612 1300,606 1362,612 1366,660 1352,696 1340,716 1322,846 1262,846 1236,836 "
            "1228,812 1240,780 1228,740 1204,712 1196,690", "#5a5530")
    half(c, FACE_SIDE, "#372f1f", blur=2.5)
    lit(c, STRAND, 1)
    lit(c, FACE_LIT, 0)
    lit(c, BROW_LIT, 0)
    lit(c, FLANGE_LIT, 1)
    stroke(c, path(FLANGE), INK, 1.8, a=0.7, closed=True, blur=0.9)
    for s, t in FACE_CAV:
        cav(c, s, t)
    # eye socket: olive ring, dark strip on its left running down into the tear, the silver bar stone
    sk = path(SOCKET)
    fill(c, sk, "#6b6535", blur=1.8)
    with clip(c, sk):
        fill(c, path(SOCKET_DARK), "#3a311f", blur=3.0)
        fill(c, path("1322,650 1350,660 1350,700 1336,724 1326,700 1330,672"), "#58522c", a=0.8, blur=3)
    stroke(c, sk, "#3a3018", 1.6, a=0.6, closed=True, blur=1.0)
    fill(c, BAR, shader=lin((1278, 690), (1328, 690), ["#77767a", "#d9d8d6", "#ffffff", "#e6e5e1"], [0, 0.28, 0.6, 1.0]),
         blur=0.9)
    with clip(c, BAR):
        fill(c, ellipse(1306, 680, 11, 28, 4), "#ffffff", a=0.95, blur=4)
        fill(c, path("1278,660 1290,652 1292,690 1296,716 1287,712 1280,690"), "#6e6d70", a=0.75, blur=3)
        fill(c, path("1298,706 1326,698 1322,722 1298,724"), "#b3b1ad", a=0.7, blur=4)
    stroke(c, BAR, "#2a2618", 1.4, a=0.5, closed=True, blur=0.6)
    for s in CREASES:
        taper(c, s, color="#3e3516", a=0.9, blur=0.8)
    glints(c, FACE_GLINT)
    # lower jaw
    half(c, JAW_HALF)
    taper(c, JAW_RIM, color=MID, a=0.8, blur=1.5)
    for s, t in JAW_LIT:
        lit(c, s, t)
    with clip(c, path(JAW_HALF)):
        taper(c, JAW_EDGE_SH, color="#5a5021", a=0.7, blur=4)
    for s, t in JAW_CAV:
        cav(c, s, t)
    fill(c, path(JAW_CORE), "#1c1414", blur=2.5)
    glints(c, JAW_GLINT)
    stroke(c, path(JAW_HALF), INK, 1.6, a=0.45, closed=True, blur=1.0)
    # teeth: cream, olive at the gum, the two fangs brown on their shadow side
    for spec, t in TEETH_UP:
        pp = path(spec)
        fill(c, pp, shader=lin((0, 806), (0, 892), [("#a9a064", "#8f8850", "#6f6a3c")[t], "#d8cf98", "#e8e0b0"]), blur=0.5)
        stroke(c, pp, INK, 1.4, a=0.7, closed=True, blur=0.6)
    for spec, t in TEETH_LOW:
        pp = path(spec)
        fill(c, pp, shader=lin((0, 920), (0, 1004), ["#e8e0b0", "#d8cf98", ("#a9a064", "#8f8850")[t]]), blur=0.5)
        stroke(c, pp, INK, 1.4, a=0.7, closed=True, blur=0.6)
    for s in FANG_SHADE:
        fill(c, path(s), "#a8763e", a=0.7, blur=2.2)


def draw_E(c):
    with layer(c, blur=1.1):                 # the source is an upscaled SD master: soft
        draw_back(c)
        draw_crown(c)
        draw_lace(c)
        for st in STONES:
            stone(c, *st)
        x, y = SPARKLE
        fill(c, circle(x, y, 12), "#e8f0f4", a=0.9, blur=5)
        fill(c, circle(x, y, 4), "#ffffff", blur=1)


def _w(spec, k):
    out = []
    for tok in spec.split():
        v = tok.rstrip("!").split(",")
        if len(v) > 2:
            v[2] = "%.2f" % (float(v[2]) * k)
        out.append(",".join(v) + ("!" if tok.endswith("!") else ""))
    return " ".join(out)


BBOX = (750, 300, 660, 1130)
