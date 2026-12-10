"""Used by s01_eye_hair.py."""
from dn import *
import skia

# typed palette of warm greys (dark to pale)
PAL = {
    "a": "#161312",   # barely lifts off the black hair
    "b": "#211d1c",
    "c": "#2c2726",
    "d": "#393433",   # the far-left strand
    "e": "#453f3e",
    "f": "#514847",   # the edge strands, the ribbons in the spike
    "g": "#5e5756",   # lock core, long strands under the eye
    "h": "#736a69",   # pinkish ribbon left of the eye
    "i": "#867c7c",   # ridge of the big pale ribbon left of the eye
    "z": "#0b0a08",   # the black of the hair mass itself: dark streaks that split the faint bands (density pass)
}


def wg(L, warm=5.0):
    """grey level -> warm grey (r, g, b). Kept for s01_eye_hair.py (see NOTES)."""
    return (L + warm * 0.6, L - warm * 0.1, L - warm * 0.4)


def rib(c, spec, L, blur=2.5, a=1.0, warm=5.0):
    """one soft ribbon from a grey level or a list of levels. Kept for s01_eye_hair.py (see NOTES)."""
    P, C, E = pts(spec)
    if isinstance(L, (list, tuple)):
        sh = lin(tuple(P[0]), tuple(P[-1]), [wg(v, warm) for v in L])
        c.drawPath(taper_path((P, C, E)), paint(a=a, shader=sh, blur=blur))
    else:
        c.drawPath(taper_path((P, C, E)), paint(wg(L, warm), a, blur=blur))


def tone_stops(tone):
    """tone string -> (palette letters, positions 0..1 from the strand's first point to its last).
    "f"          one flat tone
    "df"         first tone at the start, second at the end;  "df@0-35": the change runs from 0 % to 35 % of the way
    "bdc"        start, lit middle (half way), end;  "bdc@40": the middle sits 40 % of the way;
                 "bdc@20-85": the middle tone holds from 20 % to 85 % of the way
    Never more than three tones on a strand."""
    letters, _, at = tone.partition("@")
    assert 1 <= len(letters) <= 3, tone
    if len(letters) == 1:
        return letters, None
    lo, _, hi = at.partition("-")
    if len(letters) == 2:
        if not at:
            return letters, [0.0, 1.0]
        return letters[0] + letters + letters[1], [0.0, int(lo) / 100.0, int(hi) / 100.0, 1.0]
    if not at:
        return letters, [0.0, 0.5, 1.0]
    if not hi:
        return letters, [0.0, int(lo) / 100.0, 1.0]
    return letters[0] + letters[1] * 2 + letters[2], [0.0, int(lo) / 100.0, int(hi) / 100.0, 1.0]


def strand(c, spec, tone, blur=2.5, a=1.0):
    """one soft tapered strand in one, two or three palette tones (see tone_stops)"""
    P, C, E = pts(spec)
    letters, pos = tone_stops(tone)
    if pos is None:
        c.drawPath(taper_path((P, C, E)), paint(PAL[letters], a, blur=blur))
    else:
        sh = lin(tuple(P[0]), tuple(P[-1]), [PAL[k] for k in letters], pos)
        c.drawPath(taper_path((P, C, E)), paint(a=a, shader=sh, blur=blur))


def strands(c, rows):
    for r in rows:
        strand(c, *r)


FAR_LEFT = [
    ("206,40,8 193,100,18 170,170,24 150,250,26 137,330,26 129,420,24 124,500,14", "a", 8),
    ("334,120,8 318,170,22 306,250,30 300,350,32 298,450,32 296,550,30 292,610,22 288,645,8", "bcb@30-70", 8),
    ("207,8,3 201,35,6 196,52,8 187,75,9 178,100,10 162,150,11 149,200,12 141,230,14 133,255,17 126,290,18 "
     "122,330,18 118,370,18 114,410,17 110,450,15 107,490,11 105,526,2", "cec@55", 3),
    ("306,118,1 298,140,4 291,165,8 285,200,11 280,260,14 277,330,16 277,400,17 278,500,18 280,580,18 278,620,18 "
     "275,650,19 267,690,19 257,718,18 245,748,18 233,775,16 225,798,9", "efc@68", 3),
    ("312,190,1 310,215,4 308,235,7 305,270,9 303,310,10 302,360,10 302,410,9 302,450,8 301,520,7 299,585,6 "
     "296,625,6 292,655,6 286,690,5 282,705,1", "f", 2),
    # a short strand at the very left edge of the frame
    ("24,285,2 20,310,8 15,340,10 10,370,10 6,400,8 3,430,3", "c", 4),
    # a pale streak in the soft edge higher up, sweeping up to the right
    ("338,146,1 348,130,4 360,112,5 372,95,5 385,78,2", "e", 3, 0.7),
]

LOW_LEFT = [
    # the long diagonal strand that crosses the fan and falls to the bottom edge: a broad dim body and a thin lit line
    ("205,805,10 222,838,22 238,872,24 252,907,24 264,945,24 273,985,24 280,1030,24 284,1080,22", "b", 5),
    ("163,730,1 170,747,4 185,775,6 200,800,8 215,827,9 228,855,10 240,885,10 251,910,10 262,940,10 270,970,11 "
     "277,1000,13 281,1030,14 284,1060,14 285,1080,13", "bec@42", 2.5),
    ("382,690,6 374,720,13 362,752,15 348,780,15 330,807,14 308,836,13 288,859,9", "e", 4),
    ("406,683,12 402,705,26 393,737,30 379,770,30 363,796,28 343,824,27 319,851,25 297,872,19 281,886,8", "ffd@10-70", 4),
    ("420,706,2 416,730,8 410,755,10 400,782,10 386,808,10 364,832,9 342,853,6 330,863,1", "d", 3),
    ("392,675,3 387,700,8 377,733,9 363,767,9 347,793,8 327,820,8 303,847,7 283,867,6 272,883,2", "gig@25-75", 2),
    ("143,812,1 130,825,4 103,846,5 72,861,6 42,872,7 16,879,8 -4,884,8", "cba@40", 3),
    ("172,842,1 158,851,9 138,861,15 112,871,17 80,880,16 50,887,12 22,893,3", "cba@35", 5),
    ("190,881,1 174,886,10 146,892,14 112,899,15 78,906,13 48,911,9 24,914,3", "edb@30", 5),
    ("198,938,2 183,943,11 160,947,15 125,951,16 95,953,14 62,955,10 32,956,3", "edb@30", 4.5),
    ("213,1015,2 190,1008,10 150,1002,14 110,998,14 75,996,11 55,995,3", "b", 5),
    ("0,1012,8 25,1024,10 46,1036,8 62,1046,2", "b", 5),
]
FAR_LEFT_2 = [
    # the crisp dark line between the edge band and the lit hair edge (it fades out by y ~ 415)
    ("329,205,1 322,232,5 316,258,7 312,290,7 310,330,7 309,365,6 308,395,4 307,415,1", "b", 1.5),
    # dark streaks that split the faint column between the lone strand and the edge strands (top to bottom they
    # run almost straight down; the middle one drifts right and is cut by the diagonal strand)
    ("155,395,4 154,450,10 154,520,11 155,590,9 156,625,3", "z", 4, 0.55),
    ("182,390,4 183,450,9 184,520,10 186,600,11 189,680,13 188,740,10 184,765,3", "z", 4, 0.55),
    ("228,440,3 229,500,9 229,560,10 228,620,7 227,645,2", "z", 4, 0.5),
    # the dark mark at x 200 starts higher up as a thin dark hair
    ("213,58,1 207,110,5 203,160,6 200,205,5", "z", 3, 0.6),
]
UNDER_2 = [
    ("560,693,6 585,689,14 615,682,17 645,674,16 675,664,12 698,655,5", "d", 2.5, 0.7),
    # the hair between the short ribbons and the left spike is darker than the warm base under the eye: a soft
    # dark column
    ("845,850,20 850,900,36 858,950,40 868,1000,36 875,1050,24", "z", 10, 0.5),
]
MID_LOW_2 = [
    # the two ribbons inside the left spike lie in a soft grey bed (the hair round them is not black)
    ("975,670,16 965,720,34 952,780,44 936,840,46 918,890,36 905,915,14", "c", 8, 0.8),
]
RIGHT_FAN_2 = [
    # the grey wedge next to the white blade is lighter along its right side: a broad band left of the ridge
    ("1284,708,8 1274,740,20 1260,775,24 1244,810,22 1228,845,16 1212,878,9 1202,900,3", "e", 3),
    # a soft lighter patch under the nose strip where the two long strands begin
    ("1392,708,10 1388,725,22 1382,745,22 1374,765,12", "c", 5),
]
LEFT_2 = [
    # the hair under the pale notch is dark grey, not black: a soft bed (behind the eye). (A grey strand tried on the
    # spike right of the notch made a false edge and was taken out again.)
    ("345,520,40 342,550,60 345,580,60 350,605,40", "b", 8, 0.45),
    # the pale notch left of that spike is ~8 px broader on its right side: a strand in the tone of the brow shadow
    ("377,422,3 372,440,9 366,460,12 359,482,13 351,502,13 343,518,10 337,527,4", "g", 2),
]
LEFT_FRONT_2 = []      # (a dark diagonal tried here read wrong on the signed difference picture and was taken out)
LOW_LEFT_2 = [
    # a fourth broad band between the second and third broad bands of the fan (it lies where the second was first
    # typed; the second itself sits ~25 px higher)
    ("196,912,1 176,918,10 148,924,16 112,929,17 80,932,14 52,934,8 30,935,2", "dcb@30", 5),
    # two faint bands under the fan, near the bottom edge
    ("205,1058,2 170,1054,10 130,1049,13 90,1045,12 62,1042,4", "b", 5, 0.6),
    ("200,1078,2 170,1074,8 140,1071,10 118,1068,3", "a", 5, 0.6),
]

UNDER_LOW = [
    ("483,795,1 491,815,8 505,847,14 515,868,16 523,890,17 530,930,17 534,955,17 537,980,17 540,1030,17 "
     "542,1080,16", "egg@20", 2.5),
    ("533,818,1 541,834,7 550,850,11 560,875,13 569,900,14 577,925,14 583,950,14 588,975,14 593,1000,14 598,1030,14 "
     "602,1060,13 604,1080,12", "egg@20", 2.5),
    ("578,850,1 596,880,5 613,912,6 628,945,6 641,980,6 650,1020,6 654,1060,6 655,1080,5", "cdc@35", 2),
    # short ribbons rising to the right between them and the lock right of the eye (lower-left end first)
    ("726,798,2 740,790,8 757,780,9 772,771,8 786,763,2", "f", 2),
    ("673,843,1 688,832,8 705,818,10 718,807,8 727,799,2", "fg", 2),
    ("690,880,1 708,870,8 728,858,10 748,846,9 764,837,2", "ef", 2.5),
    ("782,824,4 800,811,9 820,796,10 840,781,10 860,765,9 880,751,8 900,737,6", "fd", 2),
    ("822,845,5 833,836,7 845,826,6 855,816,1", "f", 2),
    ("648,964,3 670,953,12 700,936,15 730,918,16 760,899,16 780,884,15 792,873,8", "fgg@20", 3),
    ("660,1036,3 700,1015,12 740,993,15 780,972,16 815,953,16 845,937,8", "def@40", 3.5),
    ("690,1060,6 730,1035,20 770,1010,25 808,986,25 842,965,18 856,955,7", "dee@30", 4),
    # two dim bands lying almost flat at the lower left
    ("320,1018,3 360,1014,14 400,1010,18 440,1005,18 475,1000,14 492,997,4", "cd", 4),
    ("330,1068,6 380,1062,16 430,1056,18 470,1050,12 492,1046,4", "b", 5),
    # a faint broad band at the bottom edge, right of the long strands' feet
    ("790,1090,10 805,1055,22 822,1025,24 838,1000,18 848,985,6", "c", 5),
    ("880,912,2 888,928,7 902,949,11 917,971,12 931,991,12 944,1013,12 953,1037,12 959,1060,12 962,1085,11", "fg", 2),
]
LEFT_BACK = []      # nothing: none of my strands lies behind the eye here
LEFT_FRONT = [
    ("421,374,2 419,395,8 416,415,12 414,432,14 413,460,14 412,520,16 412,580,16 413,620,15 416,645,5", "deg@50", 2.0),
    ("433,386,2 431,406,6 428,430,9 427,460,9 427,520,10 427,580,10 427,620,10 428,642,4", "h", 1.8),
    ("442,384,3 441,404,12 440,428,15 439,452,14 439,474,4", "g", 2.2),
    ("504,545,3 497,565,13 490,585,17 484,607,18 477,628,18 471,645,10", "c", 1.0),
    ("447,640,4 458,644,12 472,650,18 488,659,18 505,669,15 525,678,12 545,684,9 562,688,4", "c", 1.0),
]
UNDER_FRONT = [
    ("540,747,4 560,736,14 590,723,20 620,711,22 650,700,22 680,690,20 708,681,10", "efg@60", 1.5),
    ("530,772,2 550,766,10 575,760,12 600,756,12 625,752,10 648,749,3", "e", 2),
    ("730,788,2 748,770,6 772,746,9 794,726,10 816,703,10 834,685,8 848,671,3", "e", 2),
    ("728,798,1 742,785,5 757,772,8 780,750,11 802,730,13 824,707,13 842,689,11 856,674,6 862,667,1", "fgf@50", 1.5),
    ("796,777,1 810,765,8 826,750,12 843,734,14 860,715,15 876,697,15 891,681,14 903,669,10", "ghh@30", 1.5),
]
MID_LOW = [
    ("961,680,2 957,696,11 947,736,19 934,776,20 918,816,20 904,840,18 892,864,14 886,876,4", "f", 3),
    ("984,659,2 981,693,10 975,740,16 967,790,18 957,840,19 947,880,20 938,905,20 933,920,15 930,928,4", "f", 2.5),
    ("1158,850,6 1153,900,12 1144,950,14 1130,1000,16 1110,1045,16 1094,1080,14", "dcb", 4),
    ("1183,845,8 1181,880,13 1176,920,15 1167,960,16 1152,1000,17 1133,1035,18 1118,1065,18 1108,1085,17", "gfd@35", 4),
]
# the big pale lock in the lower middle: blunt end at the lower left, tip at the upper right; a bright core runs
# along its lower edge and a thin dark crease divides the core from the dimmer upper half
LOCK = path("1128,850! 1113,867 1090,890 1063,913 1037,943 1013,973 1000,993 1003,1012 1012,1028 1023,1037! "
            "1047,1027 1080,1007 1107,980 1123,947 1130,907 1131,870")
LOCK_TONES = ((1010, 1015), (1126, 858), "bcd")      # gradient from the blunt end to the tip, three palette tones
LOCK_CORE = ("1021,1014,4 1039,1005,12 1058,994,15 1074,981,16 1088,968,15 1100,952,13 1108,934,10 1114,911,5 1118,891,1",
             "fgf", 3)
LOCK_CREASE = ("1043,987,1 1062,974,3 1080,960,3 1097,945,3 1113,930,1", "b", 2, 0.6)

RIGHT_FAN = [
    # the grey wedge next to the white blade: broad under the nose strip, its left side upright along the blade,
    # narrowing to the point where it meets the blade in a V; a lighter ridge runs down its right side
    ("1248,690,84 1243,735,84 1238,760,75 1231,800,64 1222,840,46 1210,880,23 1200,905,3", "bc@30-90", 2),
    ("1292,705,3 1284,735,7 1272,767,8 1256,806,8 1238,844,8 1220,876,6 1203,905,2", "gf", 2),
    ("1368,712,3 1362,745,9 1352,790,13 1338,820,14 1320,850,14 1300,882,14 1280,914,14 1260,942,14 1240,970,14 "
     "1220,1000,13 1204,1022,13 1186,1048,12", "b", 6, 0.5),
    ("1407,713,2 1402,735,7 1395,759,9 1385,788,10 1372,817,10 1342,875,10 1307,928,10 1268,982,10 1238,1028,10 "
     "1220,1070,10 1212,1095,10", "b", 6),
    ("1456,725,2 1449,750,6 1440,778,8 1427,811,8 1411,844,8 1384,902,9 1356,948,9 1320,996,9 1287,1036,9 "
     "1264,1070,8 1252,1095,8", "eeb@60", 2.5),
    ("1535,790,1 1505,808,6 1481,826,10 1435,872,13 1388,922,14 1341,963,15 1295,1005,15 1257,1044,14 1236,1068,12 "
     "1218,1095,12", "bea@35", 4),
    ("1549,862,1 1511,882,9 1465,907,13 1418,940,14 1385,962,14 1350,984,14 1318,1008,13 1288,1034,12 1262,1058,11 "
     "1238,1085,11", "bda@40", 5),
    ("1449,947,1 1395,986,8 1349,1020,10 1311,1047,9 1285,1066,8 1262,1083,8", "abc", 6, 0.35),
]


# the fan is cut off along the lower edge of the nose strip: this line follows that edge as it is typed in
# s01_eye.py (BLACK_R), about 2 px below it
FAN_CLIP = poly("1150,712! 1203,706! 1240,703! 1311,706! 1406,713! 1511,726! 1600,748! 1640,762! 1700,790! 1700,1080! "
                "1150,1080!")


def draw_back(c):
    """strands that lie behind the eye and the skin shapes under it"""
    strands(c, FAR_LEFT)
    strands(c, FAR_LEFT_2)
    strands(c, LOW_LEFT)
    strands(c, LOW_LEFT_2)
    strands(c, UNDER_LOW)
    strands(c, LEFT_BACK)
    strands(c, LEFT_2)
    strands(c, UNDER_2)
    strands(c, MID_LOW_2)
    strands(c, MID_LOW)
    p0, p1, tones = LOCK_TONES
    c.drawPath(LOCK, paint(a=1.0, shader=lin(p0, p1, [PAL[k] for k in tones]), blur=3.0))
    strand(c, *LOCK_CORE)
    strand(c, *LOCK_CREASE)
    with clip(c, FAN_CLIP):
        strands(c, RIGHT_FAN[:1])
        strands(c, RIGHT_FAN_2)
        strands(c, RIGHT_FAN[1:])


def draw_front(c):
    """strands in front of the eye and of the skin under it"""
    strands(c, LEFT_FRONT)
    strands(c, LEFT_FRONT_2)
    strands(c, UNDER_FRONT)
