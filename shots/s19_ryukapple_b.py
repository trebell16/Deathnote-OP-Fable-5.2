"""Shot 19 part B art: close-up of the face in profile (lit pale from the left, shadow side slate), the blurred apple at the left, hanging hair, gold sparkles."""
from dn import *
import skia

APPLE_B = path("190,-60 200,42 263,116 305,210 337,347 347,474 342,611 321,716 284,800 232,863 200,884 "
               "120,925 0,950 -200,960 -420,930 -600,850 -720,700 -780,480 -770,250 -700,60 -580,-90 -420,-190 "
               "-220,-235 -40,-225 90,-170 160,-110")
HANDB = path("-60,885 0,884 100,876 200,881 270,900 330,930 380,965 420,1010 445,1050 458,1140! -60,1140!")
HANDB_EDGE = "0,884,1 100,876,2.5 200,881,3 270,900,3 330,930,3 380,965,3 420,1010,3 445,1050,2.5 458,1100,2"


def draw_bg_b(c):
    c.drawPaint(paint("#f3f0e2"))
    c.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#f6f3c4", "#f5f1e6", "#eeedd6"], [0, 0.55, 1])))
    for (x, y, rx, ry, a, col_) in ((380, 230, 90, 150, 0.75, "#b4ac5c"), (300, 420, 60, 70, 0.4, "#c2b86a"),
                                    (520, 980, 140, 70, 0.4, "#c8c88a"), (430, 640, 50, 60, 0.25, "#d8d08a"),
                                    (700, 1050, 90, 40, 0.3, "#c8c88a")):
        fill(c, ellipse(x, y, rx, ry), col_, a=a, blur=40)


def draw_apple_b(c):
    with layer(c, blur=7):
        fill(c, APPLE_B, shader=lin((350, 0), (0, 0), ["#c84a40", "#a02a24", "#6a1410", "#3a0806"],
                                    [0, 0.12, 0.45, 1.0]))
        with clip(c, APPLE_B):
            fill(c, ellipse(60, 450, 160, 420), "#2a0402", a=0.6, blur=60)
            fill(c, ellipse(330, 600, 40, 200), "#d86050", a=0.35, blur=30)


def draw_handb(c):
    fill(c, HANDB, shader=lin((0, 880), (300, 1080), ["#a3a8a2", "#8a9089", "#7a8076"]))
    with clip(c, HANDB):
        fill(c, ellipse(150, 1000, 200, 80), "#6e746b", a=0.5, blur=40)
    taper(c, HANDB_EDGE, color="#3a403e", a=0.8, blur=0.6)


# ---------------------------------------------------------------------------------------- face
FACE_LIT = path("700,-1500! 1600,-1500! 1574,-30 1572,0 1561,28 1550,56 1539,94 1528,139 1519,178 1511,200 1494,222 1472,236 "
                "1450,239 1433,244 1422,244! 1440,258 1462,275 1476,289! 1450,291 1420,289 1394,286! 1400,311 "
                "1411,333 1422,361 1428,383 1425,411 1417,439 1411,460 1400,467 1387,493 1367,507 1364,520 1367,527 "
                "1383,543 1420,560 1433,567! 1431,585 1424,604! 1447,627 1467,653 1447,663 1393,670 1320,663 "
                "1240,663 1193,673 1170,687 1167,697 1180,713 1213,740 1247,767 1260,800 1262,850 1258,920 "
                "1250,1000 1244,2600! 875,2600! 850,850 800,700 765,520 740,400 730,200")
EYE_B = path("1323,172 1314,194 1317,214 1339,228 1367,236 1386,250 1392,264 1378,244 1356,228 1336,206 1328,183")
EYE_FAR = path("1533,275 1550,266 1567,261 1606,261 1590,270 1572,278 1550,279")
LIP_B = ("1063,523,2 1087,517,5 1127,513,7 1180,517,7 1220,527,7 1260,540,8 1300,557,10 1340,577,11 1380,590,9 "
         "1433,597,7 1473,607,6 1527,627,6 1587,653,6 1647,680,7 1687,700,6 1733,727,1")
UPLIP_SHADE = ("1068,519,4 1100,512,12 1150,510,14 1200,516,14 1250,530,13 1300,550,12 1350,572,10 1400,588,6 "
               "1430,594,1")
UNDER = path("1253,713 1300,722 1360,738 1420,757 1470,775 1513,793 1470,795 1400,785 1330,763 1285,740")
NOSE_HI = "1400,30,6 1415,70,14 1425,110,16 1430,150,10 1432,170,1"
LIPHI_1 = ellipse(1170, 580, 52, 16, 4)
LIPHI_2 = ellipse(1243, 490, 30, 10, 2)
SPARKS = [(1016, 368, 9, 5), (1084, 416, 10, 5), (926, 521, 9, 4), (1005, 516, 8, 4), (1089, 495, 10, 4),
          (811, 568, 8, 4), (726, 421, 7, 3), (1090, 490, 6, 3), (880, 330, 5, 3), (690, 540, 5, 3)]


def draw_face_b(c, dark=0.0, sparks=None):
    """sparks: None = all the gold sparkles (none while the face is fully in shade); 0..1 = how far they have
    come out (they come out one after the other; the transition times this, see SPARK_T in s19_ryukapple.py)"""
    if sparks is None:
        sparks = 1.0 if dark < 1 else 0.0
    # shadow side: the whole right of the frame
    fill(c, rect(1150, -1500, 3000, 4100), shader=lin((1400, 0), (1920, 0), ["#36404a", "#2c353f", "#252e37"]))
    fill(c, ellipse(1330, 720, 200, 110, 10), "#46505b", a=0.6, blur=40)
    fill(c, EYE_FAR, "#161d23", blur=2.0)
    fill(c, FACE_LIT, shader=lin((700, 0), (1450, 0), ["#b8bcbe", "#aaaeb0", "#a2a6a9"]))
    with clip(c, FACE_LIT):
        fill(c, ellipse(1300, 160, 160, 220, -10), "#9da1a4", a=0.5, blur=50)
        taper(c, NOSE_HI, color="#c6cacc", blur=5)
        fill(c, EYE_B, "#30383f", blur=1.8)
        taper(c, UPLIP_SHADE, color="#8f9499", blur=3)
        fill(c, LIPHI_1, "#eef1f2", a=0.9, blur=9)
        fill(c, LIPHI_2, "#e6eaec", a=0.8, blur=7)
    if dark > 0:
        # before the light comes on (2422..2426) the whole face is in the grey-blue shade
        fill(c, FACE_LIT, "#48545e", a=0.85 * dark)
    fill(c, UNDER, "#283039", blur=4)
    taper(c, LIP_B, color="#1a2228", blur=0.8)
    for i, (x, y, rx, ry) in enumerate(SPARKS):
        k = clamp((sparks * 1.02 - 0.08 * i) / 0.3, 0.0, 1.0)
        if k <= 0.003:
            continue
        fill(c, ellipse(x, y, rx * 1.8, ry * 1.8, -15), "#f3c060", a=0.35 * k, blur=6)
        fill(c, ellipse(x, y, rx, ry, -15), "#fbe6a0", a=0.9 * k, blur=2)


# ---------------------------------------------------------------------------------------- hair
# dark locks at the top right: spines + widths read at 2429 (they run down-right to sharp tips)
DARK_LOCKS = [
    "697,-7,57 740,143,52 797,271,30 847,364,0",
    "797,-7,50 840,143,46 890,271,26 929,354,0",
    "840,-7,45 883,107,40 926,214,24 954,325,0",
    "833,-7,22 860,60,18 885,110,10 897,136,0",
    "883,-7,30 911,71,26 940,179,14 954,250,0",
    "904,-7,30 933,64,26 969,143,14 983,182,0",
    "969,-7,35 1004,71,30 1040,143,16 1065,177,0",
    "1011,-7,35 1054,71,30 1097,143,16 1126,189,0",
]
# pale / olive (backlit) hair over the left of the face and the background
HAIR_TOP = path("370,-20 722,-20 712,120 705,250 690,330 640,370 580,400 520,420 460,400 420,340 395,250 "
                "380,120")
OLIVE_STREAKS = ["433,-20,20 447,214,26 430,380,18 408,507,0", "600,-20,30 580,150,36 545,300,30 505,450,14",
                 "680,-20,26 655,120,30 620,260,22 585,380,8", "500,100,16 470,300,22 440,450,10",
                 "640,250,20 600,420,24 560,560,10"]
LOW_LOCKS = ["507,470,14 500,600,14 492,700,8 486,750,0", "640,470,30 615,600,34 590,750,22 557,886,0",
             "620,500,20 650,640,28 675,760,18 689,857,0", "700,540,40 740,700,60 790,850,60 830,980,40 843,1075,0",
             "860,900,20 900,980,26 940,1040,18 964,1085,0"]
WHITE_LOCKS = ["650,90,22 683,214,30 715,321,28 729,400,24 736,480,8",
               "540,-20,18 520,143,22 495,286,16 470,400,4",
               "469,-20,16 455,150,18 430,330,12 410,450,0", "400,250,30 395,400,30 400,520,10"]


def draw_hair_b(c):
    with layer(c, blur=3):
        fill(c, HAIR_TOP, shader=lin((0, 0), (0, 420), ["#717259", "#7f8066", "#a9ab8c00"]), blur=12)
        for spec in OLIVE_STREAKS:
            taper(c, spec, color="#5e604c", a=0.8)
        for spec in LOW_LOCKS:
            taper(c, spec, color="#a6aa90", a=0.85)
        for spec in WHITE_LOCKS:
            taper(c, spec, color="#f4f5ec", a=0.95)
    for spec in DARK_LOCKS:
        taper(c, spec, color="#596056", a=0.6, blur=5)
        taper(c, spec, color="#353d45", blur=1.2)


def draw_b_art(c, dark=0.0, apple=True, sparks=None):
    draw_bg_b(c)
    if apple:
        draw_apple_b(c)
    draw_handb(c)
    draw_face_b(c, dark, sparks)
    draw_hair_b(c)
