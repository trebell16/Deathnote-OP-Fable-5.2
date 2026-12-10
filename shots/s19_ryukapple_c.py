"""does not change by more than 0.3 grey levels over these 30 frames). that frame's screen coordinates: out-of-focus apple rim at the left, cream glow with olive-gold blobs, lit blond hair sweeping down across the frame, dark fringe spikes at the top, the cheek and lips, the shadow side of the face at the right. Everything is soft: blurred fills, gradients and blurred tapered strokes, no ink lines except the mouth line. (two to four typed stops per gradient)."""
from dn import *
import skia


def vgrad(stops, x=0.0):
    """Vertical gradient from (y, colour) stops."""
    y0, y1 = stops[0][0], stops[-1][0]
    return lin((x, y0), (x, y1), [s[1] for s in stops], [(s[0] - y0) / float(y1 - y0) for s in stops])


def hgrad(stops, y=0.0):
    """Horizontal gradient from (x, colour) stops."""
    x0, x1 = stops[0][0], stops[-1][0]
    return lin((x0, y), (x1, y), [s[1] for s in stops], [(s[0] - x0) / float(x1 - x0) for s in stops])


# ---------------------------------------------------------------------------------------- background glow
# (x, y, rx, ry, rot, colour, alpha, blur)
BG_BLOBS = [
    (455, 570, 120, 240, 0, "#f6ebbe", 0.8, 60),      # brightest cream pool
    (250, 800, 110, 60, 0, "#f0dcc2", 0.8, 40),       # pinker cream above the hand
    (540, 1040, 240, 70, 0, "#e2ce94", 0.7, 50),
    (305, 255, 62, 100, 0, "#866614", 1.0, 26),        # big olive-gold blob by the apple
    (340, 175, 56, 34, 0, "#ab8f38", 0.7, 24),
    (365, 300, 36, 60, 0, "#b89c48", 0.5, 26),
    (318, 592, 50, 44, 0, "#a8842f", 0.95, 22),       # gold blob low on the apple's rim
    (335, 870, 44, 30, 0, "#cdb276", 0.6, 24),        # faint olive patches low down
    (430, 870, 30, 40, 0, "#d2ba80", 0.5, 24),
    (490, 1020, 40, 30, 0, "#d2bc82", 0.5, 24),
    (628, 760, 26, 50, 0, "#d2b66c", 0.6, 16),       # gold seen between the locks
    (345, 866, 40, 28, 0, "#c4a85e", 0.5, 16), (440, 900, 34, 36, 0, "#cbb26c", 0.45, 16),
    (480, 1030, 36, 34, 0, "#c8ae68", 0.5, 16), (590, 1045, 40, 24, 0, "#d2bc7c", 0.4, 16),
    (520, 940, 44, 36, 0, "#f6ecca", 0.7, 20), (400, 780, 50, 30, 0, "#f4e8c4", 0.5, 24),
]


def draw_bg_c(c):
    c.drawPaint(paint("#eadc98"))
    c.drawPaint(paint(shader=lin((0, 0), (0, 1080), ["#e9db8e", "#ecdea0", "#ecdcae"], [0, 0.5, 1])))
    for (x, y, rx, ry, rot, col_, a, bl) in BG_BLOBS:
        fill(c, ellipse(x, y, rx, ry, rot), col_, a=a, blur=bl)


# ---------------------------------------------------------------------------------------- apple (far left)
APPLE = path("-60,-60! 92,-60! 100,0 120,24 152,64 184,112 216,168 240,224 264,296 280,352 290,416 296,480 "
             "297,540 295,600 288,650 272,700 250,740 222,772 190,805 152,840 104,872 40,892! -60,900!")
# the lit rim: deep red band hugging the right edge, orange-red where it is brightest (y 330..700)
RIM_DEEP = "168,84,20 200,136,50 228,196,76 252,260,96 272,324,112 285,384,124 293,448,130 297,512,132 296,576,128 290,636,116 276,690,96 254,736,70 226,770,44 196,800,20"
RIM_RED = "236,214,10 258,278,36 276,340,58 288,400,72 295,460,80 297,520,84 296,580,84 290,636,78 277,688,60 256,732,36 232,764,10"
RIM_HOT = "288,390,4 294,440,22 297,500,34 297,560,36 294,615,32 287,660,22 278,696,6"


def draw_apple_c(c):
    with layer(c, blur=4.5):
        fill(c, APPLE, shader=hgrad([(0, "#150600"), (150, "#411d02"), (300, "#551503")]))
        with clip(c, APPLE):
            # the top of the apple is almost black, the middle a warm brown
            fill(c, ellipse(110, 120, 190, 150), "#0c0100", a=0.9, blur=60)
            fill(c, ellipse(170, 520, 110, 190), "#4a2204", a=0.6, blur=60)
            fill(c, ellipse(60, 820, 150, 90), "#100400", a=0.7, blur=40)
            taper(c, RIM_DEEP, shader=vgrad([(84, "#540000"), (400, "#8d1e04"), (800, "#5a1404")]), a=0.95, blur=20)
            taper(c, RIM_RED, shader=vgrad([(214, "#96180a"), (480, "#c63c1e"), (764, "#9a2a12")]), a=0.95, blur=11)
            taper(c, RIM_HOT, color="#e05a36", a=0.95, blur=7)
    # red light spilling just outside the rim
    taper(c, "290,400,2 298,470,10 300,540,12 297,610,10 290,660,2", color="#e8794a", a=0.35, blur=6)


# ---------------------------------------------------------------------------------------- hand (bottom left)
HAND = path("-60,884! 0,884 104,872 200,878 264,896 320,928 368,968 400,1008 424,1048 440,1100! -60,1100!")
HAND_EDGE = "0,884,3 104,872,4 200,878,5 264,896,5 320,928,5 368,968,5 400,1008,5 424,1048,4 438,1085,3"
HAND_RIM = "0,900,30 104,890,34 200,896,40 258,914,44 310,944,44 354,984,40 386,1022,36 410,1062,30 424,1095,26"


def draw_hand_c(c):
    fill(c, HAND, shader=lin((40, 1090), (330, 900), ["#3e3329", "#6c5a44", "#84694c", "#967a5c"],
                              [0, 0.45, 0.75, 1.0]), blur=2.5)
    with clip(c, HAND):
        taper(c, HAND_RIM, color="#b89872", a=0.85, blur=12)
        fill(c, ellipse(120, 960, 150, 40, 8), "#5e4d3a", a=0.5, blur=30)
    taper(c, HAND_EDGE, color="#7a5f44", a=0.55, blur=1.8)


# ---------------------------------------------------------------------------------------- skin (lit cheek)
SKIN = path("690,-40! 698,200 700,330 705,450 725,520 760,600 790,700 820,780 860,840 900,900 935,960 970,1020 "
            "1005,1100! 1960,1100! 1960,-40!")
SKIN_SH = hgrad([(700, "#ccb492"), (1000, "#bca27c"), (1250, "#aa8b6c"), (1480, "#9c7e62")])
GLARE_A = "690,315,70 900,402,84 1100,490,56 1165,506,24"
GLARE_B = "800,565,50 950,560,70 1100,585,50 1190,585,30"


def draw_skin_c(c):
    fill(c, SKIN, shader=SKIN_SH, blur=16)
    with clip(c, rect(690, -40, 1300, 1160)):
        # pale pinkish glare across the cheek (the light pours in from the left)
        taper(c, GLARE_A, color="#dccdbc", a=0.75, blur=24)
        taper(c, GLARE_B, color="#d6c4ae", a=0.6, blur=24)
        # a little lighter above the cheek, redder and darker towards the brow
        fill(c, ellipse(1150, 230, 150, 120), "#bda284", a=0.45, blur=50)
        fill(c, ellipse(1250, 70, 120, 40), "#bea084", a=0.5, blur=30)
        fill(c, ellipse(1420, 20, 190, 100), "#9d7a58", a=0.55, blur=45)
        fill(c, ellipse(1400, 130, 60, 16, 5), "#b89a7a", a=0.5, blur=14)


# ---------------------------------------------------------------------------------------- shadow side (right)
DARK_SH = hgrad([(1200, "#534334"), (1550, "#43362c"), (1920, "#2d271d")])
# nose: half-lit reddish brown, melting into the dark
NOSE_MID = path("1585,-40! 1566,40 1532,120 1500,200 1490,262 1500,296! 1560,300 1606,280 1634,246 1648,200 "
                "1652,110 1668,40 1700,-40!")
DARK_TOP = path("1712,-40! 1697,10 1680,40 1663,70 1652,105 1650,168 1647,210 1633,245 1604,277 1562,300 "
                "1494,306! 1496,350! 1700,430! 1960,430! 1960,-40!")
# nose front, under the nose, the lower lip's tip: the crispest shadow edges
DARK_MID = path("1492,300! 1497,320 1504,342 1512,363 1515,384 1515,400 1512,420 1501,441 1490,465 1479,486 "
                "1462,508 1454,536 1456,556 1462,580 1470,597! 1490,607 1510,618 1524,632 1531,650 "
                "1527,668! 1524,690! 1960,690! 1960,296!")
# shadow under the lower lip and down the chin: soft
DARK_CHIN = path("1529,672! 1518,679 1473,687 1396,686 1318,680 1250,672 1207,668! 1196,688 1234,719 1284,758 "
                 "1329,786 1351,819 1356,880! 1960,880! 1960,672!")
DARK_LOW = path("1342,800! 1356,850 1358,900 1352,960 1337,1020 1312,1100! 1960,1100! 1960,800!")
MOUTH_UP = "1112,506,1.5 1135,504,3 1160,503,3.5 1208,505,4 1275,521,4 1333,541,4.5 1392,566,5"
MOUTH_LENS = "1150,507,3 1208,511,8 1262,526,12 1318,545,13 1373,566,12 1410,580,8"
MOUTH_MAIN = ("1330,546,3 1352,554,9 1373,563,11 1407,580,11 1440,593,8 1473,599,7 1501,605,8 1529,616,10 "
              "1562,633,10 1596,650,7 1629,666,2")
MOUTH_2ND = "1150,493,1 1170,490,3.5 1198,488,4 1228,489,1"
EYE_SMEAR = "1396,176,4 1410,190,12 1424,203,16 1440,218,17 1455,233,13 1468,246,6"
NOSE_HI = "1546,-10,14 1540,20,22 1530,50,24 1522,84,20 1515,121,14 1510,150,4"


def draw_face_c(c):
    # the nose: reddish half-tone
    fill(c, NOSE_MID, shader=hgrad([(1470, "#8f6a4f"), (1650, "#70523e")]),
         a=0.92, blur=24)
    taper(c, NOSE_HI, color="#c8a47c", a=0.55, blur=16)
    taper(c, "1548,-10,8 1541,20,12 1532,50,13 1524,84,11 1517,118,7 1513,147,2", color="#e4c69a", a=0.85, blur=3.5)
    # closed eye: an out-of-focus dark smear
    taper(c, EYE_SMEAR, color="#644a34", a=0.85, blur=9)
    taper(c, "1410,192,3 1424,205,7 1440,220,8 1454,233,5 1462,241,2", color="#5c442e", a=0.4, blur=5)

    fill(c, DARK_TOP, shader=DARK_SH, blur=10)
    fill(c, ellipse(1730, 0, 70, 70), "#45392d", a=0.8, blur=30)          # the edge melts away at the top
    fill(c, ellipse(1640, 285, 70, 36, -30), "#45392d", a=0.6, blur=26)   # and round the nose tip
    fill(c, DARK_LOW, shader=DARK_SH, blur=24)
    fill(c, DARK_CHIN, shader=DARK_SH, blur=13)
    fill(c, DARK_MID, shader=DARK_SH, blur=6)
    with clip(c, rect(1150, -40, 800, 1160)):
        # under the lip: lighter where it starts at the left, darkest in its middle
        fill(c, ellipse(1250, 700, 60, 22, 30), "#6b5746", a=0.5, blur=14)
        taper(c, "1340,745,16 1400,768,40 1460,785,46 1520,800,36 1560,808,16", color="#281f16", a=0.55, blur=14)
        fill(c, ellipse(1330, 745, 40, 16, 32), "#3a2f24", a=0.5, blur=12)
        # far cheek line lost in the dark
        taper(c, "1640,690,10 1690,708,28 1740,728,34 1790,752,26 1830,772,8", color="#1f190f", a=0.7, blur=12)
        # the right of the frame sinks darker in the middle, grey light streaks cross the top corner
        fill(c, ellipse(1840, 640, 150, 190), "#2a231a", a=0.6, blur=60)
        taper(c, "1690,26,26 1760,56,44 1830,90,52 1900,120,52 1960,146,46", color="#5a544c", a=0.5, blur=16)
        taper(c, "1790,-20,20 1860,6,30 1960,36,30", color="#4c463e", a=0.4, blur=14)
        fill(c, ellipse(1780, 300, 120, 80), "#39332a", a=0.5, blur=50)

    fill(c, "1460,558 1480,574 1502,584 1500,604 1470,598", "#6b5644", a=0.55, blur=4)
    # lower lip: paler than the cheek, bright where it catches the light
    fill(c, ellipse(1400, 640, 110, 26, 7), "#c2a686", a=0.6, blur=13)
    fill(c, ellipse(1472, 642, 56, 17, 10), "#d0b596", a=0.7, blur=9)
    fill(c, ellipse(1245, 574, 110, 28, 8), "#dcc6a8", a=0.85, blur=17)
    fill(c, ellipse(1212, 570, 44, 15, 10), "#efe0c8", a=0.7, blur=9)
    fill(c, ellipse(1312, 494, 36, 9, 6), "#cfb394", a=0.6, blur=7)
    fill(c, ellipse(1070, 492, 36, 9, 0), "#e8d6b6", a=0.75, blur=9)

    # mouth line: the only crisp line in the picture
    taper(c, MOUTH_LENS, color="#8a7458", a=0.85, blur=2.6)
    taper(c, MOUTH_2ND, color="#806448", a=0.6, blur=2.0)
    taper(c, MOUTH_UP, color="#4e3a28", a=0.85, blur=1.4)
    taper(c, MOUTH_MAIN, shader=hgrad([(1330, "#4a3626"), (1630, "#261b12")]),
          blur=2.2)


D1 = ("426,-20,52 432,50,56 444,100,60 458,150,64 488,200,66 512,250,72 533,300,74 550,350,70 562,395,62 "
      "572,470,50 580,560,36")
D1_SH = vgrad([(100, "#433218"), (185, "#866239"), (320, "#987141"), (530, "#b2925c")])
GOLD_WASH = path("440,140 470,250 520,400 600,430 670,420 660,300 640,180 560,130")   # golden between the bands
D1_LOW = "574,470,10 578,520,34 580,560,34 582,620,20 581,660,12 573,753,7 563,843,0"        # ends in a thin pointed strand
D2 = ("585,-20,120 584,50,88 593,100,70 609,150,62 622,200,55 629,250,52 638,300,47 650,350,44 659,395,42 "
      "668,470,40 676,560,44")
D2_SH = vgrad([(30, "#4d3a22"), (120, "#765930"), (270, "#b99c5c"), (470, "#b49558")])
D3 = "690,-20,80 692,50,76 715,100,72 738,150,70 752,185,40 760,205,16"
D3_SH = vgrad([(40, "#674e32"), (150, "#6e5537")])
S1 = "742,170,24 750,209,14 778,243,11 808,278,10 850,312,7 884,334,0"           # D3 ends in two thin crisp blades
S1B = "760,165,3 771,180,6 800,217,7 830,256,6 850,280,4 880,300,0"
HAIR_BED = path("335,-30! 350,40 372,100 395,150 430,200 470,240! 700,240! 700,-30!")   # pale tan under the top
HAIR_TOP = path("640,-30! 650,60 690,140 740,185 790,180 815,140 812,-30!")             # tan-brown towards the fringe
FRINGE = "352,-10,30 372,50,28 392,100,24 404,140,12 410,165,0"
FRINGE_LINE = "341,26,1 357,64,3 373,104,3 384,130,2 395,152,0"
STRAND_FAR = "239,-10,9 232,25,8 224,60,6 219,90,4 217,112,0"         # lone dark strand at the far left
P0 = "405,140,6 413,170,26 425,250,36 436,330,38 448,395,36 455,440,20"
P1 = "488,-20,60 502,50,62 522,100,60 545,150,52 562,190,34 572,215,0"
P1_MID = "556,175,10 567,200,36 582,250,30 597,300,30 606,335,16 610,350,0"       # shaded where it dips
P1_LOW = "603,320,6 610,350,26 620,395,28 626,470,22 628,550,18"
P2 = ("642,35,8 648,75,24 657,100,30 668,150,40 675,200,40 680,250,40 687,300,38 695,350,34 701,395,30 "
      "707,447,28 723,513,28 743,573,26 767,627,24 790,680,22 813,773,20 867,860,20 920,947,20 973,1033,18 "
      "1007,1085,16")
P2_SH = vgrad([(70, "#b1976f"), (260, "#f0e3c1"), (700, "#dbc5a1"), (1070, "#ccb28c")])
P2_EDGE = "795,713,10 803,780,22 806,860,22 803,940,16 800,990,4"     # pale strip between lock D and the diagonal
# locks of the lower half: outlines typed corner by corner, each ends in a point
T1A = "455,440,8 463,480,14 471,550,14 474,610,10 473,670,7 470,720,5 466,756,0"
T1A_SH = vgrad([(440, "#c6b582"), (620, "#c6b582"), (720, "#a07a52")])
WISP = "407,436,3 400,465,7 390,495,7 380,520,2"
LOCK_L = path("520,330! 527,380 533,480 540,580 540,680 530,780 513,867 499,927! 527,873 553,793 573,727 "
              "588,667 595,613 600,560 600,470 585,400 560,350!")
LOCK_L_SH = vgrad([(480, "#c1a46f"), (740, "#b7a069")])
LOCK_L_LINE = "540,640,1 536,720,3 530,780,4 513,867,3.5 499,927,0"
LOCK_C = "628,550,16 632,600,40 640,660,42 646,727,26 647,790,16 645,850,8 643,907,0"
LOCK_C_SH = vgrad([(610, "#dfcb97"), (700, "#c9ac7c"), (800, "#b0975c")])
LOCK_C_LINE = "658,640,2 657,727,4 650,813,3 643,907,0"
LOCK_D = path("652,600 660,647 670,727 683,807 697,873 707,913 720,950 750,960 775,945 786,900 790,800 "
              "790,750 787,707! 760,660 735,620 712,580 690,555")
LOCK_D_SH = vgrad([(620, "#ae8b5b"), (740, "#a27a4a"), (850, "#ad8657"), (945, "#ad865700")])
LOCK_D_LINE = "655,610,2 662,660,4 672,735,5 684,810,4 697,873,3 707,913,0"
LOCK_D_CORE = "673,660,16 690,740,36 705,820,40 720,887,24 728,925,0"
DIAG_DARK = "813,793,18 835,860,30 860,940,44 880,1000,52 900,1085,56"
DIAG_DARK_SH = vgrad([(820, "#d3be95"), (935, "#ba9d72"), (1060, "#a38258")])


def draw_hair_c(c):
    # far-left lone strand, the pale tan bed of the top and the tan fringe where the hair begins
    taper(c, STRAND_FAR, color="#57471c", a=0.85, blur=1.6)
    fill(c, HAIR_BED, "#d9c392", a=0.95, blur=10)
    taper(c, FRINGE, color="#d4bb87", a=0.9, blur=5)
    taper(c, FRINGE_LINE, color="#a08850", a=0.6, blur=1.5)
    fill(c, HAIR_TOP, "#866944", blur=12)
    taper(c, P0, color="#f1e6c3", a=0.9, blur=10)
    fill(c, GOLD_WASH, "#a7844f", a=0.5, blur=20)
    fill(c, LOCK_L, shader=LOCK_L_SH, blur=3)
    # the dark bands, then the pale strands between them
    taper(c, D1, shader=D1_SH, blur=9)
    taper(c, D2, shader=D2_SH, blur=9)
    taper(c, D3, shader=D3_SH, blur=8)
    taper(c, S1, color="#5a4630", blur=3.0)
    taper(c, S1B, color="#6a543e", a=0.8, blur=2.8)
    taper(c, P1_MID, color="#b3955a", a=0.85, blur=8)
    taper(c, P1, color="#ddc695", blur=8)
    taper(c, P1_LOW, color="#d9c692", a=0.9, blur=7)
    # locks of the lower half (crisper: they end in points)
    taper(c, LOCK_L_LINE, color="#a08854", a=0.7, blur=1.6)
    taper(c, D1_LOW, shader=vgrad([(545, "#ae8b58"), (720, "#a38149")]), blur=3.5)
    taper(c, T1A, shader=T1A_SH, blur=2.6)
    taper(c, WISP, color="#c6b582", a=0.8, blur=2.2)
    taper(c, LOCK_C, shader=LOCK_C_SH, blur=2.6)
    taper(c, LOCK_C_LINE, color="#9a8050", a=0.7, blur=1.8)
    fill(c, LOCK_D, shader=LOCK_D_SH, blur=8)
    with clip(c, LOCK_D):
        fill(c, ellipse(772, 840, 36, 110), "#c9ae7e", a=0.5, blur=24)        # lighter down its right side
    taper(c, LOCK_D_CORE, color="#8e6a3a", a=0.15, blur=9)
    taper(c, LOCK_D_LINE, color="#8a6c3e", a=0.6, blur=1.8)
    taper(c, DIAG_DARK, shader=DIAG_DARK_SH, a=0.9, blur=11)
    # the long pale strands: lit hair sweeping down and across
    taper(c, P2_EDGE, color="#ebd3a5", a=0.9, blur=7)
    taper(c, P2, shader=P2_SH, blur=7)


# ---------------------------------------------------------------------------------------- hair: dark fringe
MASS = path("792,-30! 800,30 815,90 835,140 858,178 900,170 960,168 1000,140 1015,105 1040,88 1080,82 "
            "1110,70 1140,45 1152,-30!")
MASS_SH = hgrad([(800, "#392f24"), (850, "#2d2515"), (1000, "#4c4230"), (1150, "#5a4b3d")])
S2 = "785,135,6 805,170,20 822,205,18 845,240,13 870,272,7 892,295,0"
S2B = "815,150,6 832,185,18 852,218,14 880,255,10 905,282,6 927,302,0"
FRINGE_BASE = path("745,150 770,215 810,235 850,225 880,200 858,170 800,140")
S3_TIP = "880,200,40 896,240,40 925,285,26 955,322,12 981,351,0"
S3 = "840,-20,76 842,60,64 856,120,54 872,180,46 896,240,40 925,285,26 955,322,12 981,351,0"
S4 = "920,110,40 935,150,34 950,200,28 968,240,30 995,285,20 1018,315,10 1036,338,0"
S5 = "960,110,36 975,150,30 992,190,22 1014,220,16 1032,240,8 1046,252,0"
S6 = "985,90,30 1008,135,30 1028,160,22 1042,180,15 1056,194,8 1069,207,0"
S7 = "1070,30,40 1095,65,50 1120,100,50 1155,140,40 1195,180,24 1220,200,12 1242,217,0"


def draw_fringe_c(c):
    fill(c, FRINGE_BASE, "#7a6146", a=0.85, blur=10)
    fill(c, MASS, shader=MASS_SH, blur=16)
    fill(c, ellipse(1045, 100, 44, 30, 20), "#6b5846", a=0.75, blur=13)
    taper(c, S7, color="#5a493a", a=0.92, blur=7)
    taper(c, S6, color="#786250", a=0.9, blur=4.5)
    taper(c, S5, color="#6a5544", a=0.92, blur=4.5)
    taper(c, S4, shader=vgrad([(110, "#4c4230"), (338, "#7a6248")]), blur=4)
    taper(c, S2, color="#6e563c", a=0.9, blur=3.5)
    taper(c, S2B, color="#7a6248", a=0.8, blur=3.5)
    # the big dark blade: soft where it leaves the mass, crisp at its point
    taper(c, S3, color="#2d2515", blur=7)
    taper(c, S3_TIP, color="#2d2515", blur=2.2)
    taper(c, "950,-20,60 968,60,54 990,120,40", color="#3a3024", a=0.7, blur=10)
    # grey-brown light inside the mass
    taper(c, "885,20,20 900,80,26 915,140,20 925,180,6", color="#5a4c3c", a=0.6, blur=10)


# ---------------------------------------------------------------------------------------- golden glints
# (x, y, rx, ry, rot, colour, alpha): out-of-focus specks of light
GLINTS = [
    (310, 229, 11, 5, 10, "#e2c468", 0.75), (350, 240, 8, 5, 0, "#d2b458", 0.5),
    (465, 268, 18, 6, 12, "#d2b27a", 0.6), (496, 275, 8, 7, 0, "#d0a060", 0.6),
    (270, 310, 6, 6, 0, "#e88048", 0.7), (664, 412, 9, 4, 0, "#e8d09a", 0.5),
    (1002, 322, 11, 17, -20, "#e8cf94", 0.85), (1035, 357, 18, 9, 35, "#e6cc92", 0.85),
    (1098, 400, 22, 9, 35, "#eedab0", 0.9), (1122, 398, 14, 12, 0, "#dcc084", 0.45),
    (1142, 492, 15, 9, 0, "#e2d08c", 0.55),
]


def draw_glints_c(c):
    taper(c, "985,300,10 1035,352,26 1095,398,26 1130,425,8", color="#e6cf9a", a=0.3, blur=10)
    for (x, y, rx, ry, rot, col_, a) in GLINTS:
        fill(c, ellipse(x, y, rx * 2.2, ry * 2.2, rot), col_, a=a * 0.45, blur=11)
        fill(c, ellipse(x, y, rx, ry, rot), col_, a=a, blur=4)


def draw_sepia(c):
    """the whole held picture, in the screen coordinates of frame 2445"""
    draw_bg_c(c)
    draw_skin_c(c)
    draw_face_c(c)
    draw_hair_c(c)
    draw_fringe_c(c)
    draw_apple_c(c)
    draw_hand_c(c)
    draw_glints_c(c)
