"""frame 3275. Coordinates are frame-3275 screen coordinates. straight-cut fringe with stray light tick marks"). (listed at the shapes). What the frame holds, back to front: 1. the lit lower face (#34362f at the cheeks, #3c3e35..#44463f at the bottom edge) and the background: a dark wall top left (#1b1d1a..#262a22) over a bright patch (#41463c), a mottled wall top right (#242921..#303627) over a dark grey mass (#171717); 2. grey outer locks below the hair at both sides (R1 / R2, the dark triangle, G1..G3: #1f1f1c..#373932); 3. the shadow the fringe throws round the eyes (MASK_L / MASK_R #1a1c19 / #181a17: lower edge = the lit cheeks' top), the nose shadow as an upright band (#1e201d), a narrow lit wedge up the right side of the nose; 4. the eyes: dim whites (the wedge beside each iris brighter), dark red irises, lash bands; 5. the hair: BODY (the mass down to the fringe: its lower edge is typed lock by lock: the spike beside the left eye, the V lock between the eyes with its tip at 742,868, the wedge, the cut over the right eye), the hanging locks L1 / L2 at the left and RLOCK at the right (black at the root, grey at the tips), broad slightly lighter lock bands (BANDS) and thin lighter strand lines along the locks (LINES), each typed root to tip; 6. slivers of dim forehead skin between the strands above the eyes (STRIPS: nine slanted slivers in two rows over the right eye, three over the left), and the loose strands in front of the face. Nothing here is procedural any more: the old random fringe / fan strands are gone."""
from dn import *

# ---- background and face --------------------------------------------------------------------------------------
WALL_L = poly("-240,-240 240,-240 240,400 90,432 -240,500")                 # dark wall, top left
WALL_R = poly("1690,-240 2160,-240 2160,440 1745,392")                      # mottled wall, top right
MASS_R = path("1690,378! 1745,385 1800,398 1860,413 2160,446! 2160,652! 1920,642 1850,650 1800,640 1760,612 "
              "1700,592 1650,600!")                                          # dark grey mass under it
# grey outer locks, left: R1 runs off the left edge, R2 down to the bottom edge (a lit wedge between them)
R1 = path("168,578! 110,612 50,650 -240,760! -240,1010! 50,835 105,778! 215,655!")
R2 = path("105,778! 215,655! 290,650! 288,790! 268,900 255,1000 250,1200! 40,1200! 75,950 95,850")
# grey outer locks, right
DTRI = poly("1445,935 1500,870 1505,1200 1380,1200")
MIDB = poly("1500,870 1560,800 1548,1200 1505,1200")
G1 = path("1575,790! 1650,690! 1662,800 1672,900 1690,1000 1712,1200! 1700,1100 1650,980 1610,880")
G2 = "1688,600,34 1712,700,26 1733,790,14 1746,852,1"
G3 = "1790,742,24 1822,835,38 1848,935,40 1866,1200,46"
# shadow of the fringe round the eyes (lower edges = top of the lit cheeks), nose shadow, lit wedge beside the nose
MASK_L = path("430,540! 440,700! 470,768! 540,774 600,788 660,803 700,822 742,868! 800,848 860,828 905,808 945,794 "
              "960,793! 1056,797! 1066,792! 1085,770 1110,735 1150,700 1215,650! 1215,540!")
MASK_R = path("1215,540! 1215,660! 1180,685 1150,705 1120,740 1095,775 1076,801! 1120,803 1200,814 "
              "1280,821 1350,815 1410,795 1450,766 1490,735! 1520,700! 1520,540!")
NOSE = path("958,790! 1057,794! 1059,950 1061,1200! 955,1200! 957,950")
WEDGE = path("1060,802! 1062,790 1085,730 1120,690 1170,668 1215,653! 1215,668 1180,685 1150,705 1120,740 1095,775 "
             "1078,802!")
# ---- eyes -----------------------------------------------------------------------------------------------------
WHITE_L = path("575,740 600,718 640,708 700,705 760,718 790,745 760,762 700,770 640,768 600,758")
WHITE_R = path("1150,745 1190,722 1250,704 1340,696 1400,700 1425,715 1400,735 1330,755 1250,758 1195,754")
BRIGHT_L = path("583,724 640,729 657,742 640,749 598,747 580,737")          # the white beside the iris, lit
BRIGHT_R = path("1345,708 1398,702 1420,714 1398,730 1352,740 1340,726")
LASH_L = "563,722,2 610,700,9 655,690,12 738,705,11 797,748,2"
LASH_R = "1120,752,2 1180,716,9 1250,694,13 1340,684,13 1420,680,8 1462,668,2"
LOW_L = "572,752,1 620,768,4 680,777,5 735,772,4 780,765,1"
LOW_R = "1150,746,1 1250,759,4 1330,756,4 1400,736,3 1440,716,1"
# ---- hair -----------------------------------------------------------------------------------------------------
# the mass: left edge, then the lower edge from left to right (junction with the grey locks, the roots of L1 / L2,
# the spike beside the left eye, the cut along the left eye's lash, the V lock, the wedge, the cut over the right
# eye, the root of RLOCK), then the right edge
BODY = path("112,-300! 110,0 104,200 108,330 118,380 135,450 155,520 168,575! 215,655! 290,652! 455,592! 478,650 500,705 508,760 "
            "512,823! 532,775 552,735 575,712 600,702 680,694 760,712 800,745! 775,800 755,840 "
            "742,868! 800,848 860,828 905,808 945,794 1056,797! 1062,790! 1075,755 1100,715 1150,683 1215,655! "
            "1190,690! 1250,690 1350,680 1440,668 1480,650! 1672,600! 1690,540 1715,470 1735,400 1750,330 "
            "1772,240 1788,120 1792,0 1790,-300!")
# half-lit parts of the fringe (dark olive #10120d / #0d0d0a, not black): the V lock between the eyes under the
# black block over it, the lock that runs down to the spike beside the left eye
VREG = path("800,745! 800,702 848,714 900,702 960,692 1010,700 1075,740! 1062,790! 1056,797! 945,794 905,808 860,828 "
            "800,848 742,868! 755,840 775,800")
LEFTREG = path("455,592! 478,650 500,705 508,760 512,823! 532,775 552,735 575,712 598,640! 560,614 500,612")
F2 = "770,522,10 720,575,30 660,625,34 600,672,26 560,712,10"
V_EDGE = "760,858,4 820,836,14 880,812,16 940,792,12 1000,786,6"          # grey band along the V lock's lower edge
V_DARK = ["1150,640,20 1090,690,26 1040,725,18 1000,748,4",               # black locks crossing the V
          "900,700,3 850,755,7 800,800,6 762,845,1"]
# hanging locks (root to tip to root): L1 thin spike, L2 the long bundle with two tips, RLOCK the big right bundle
L1 = path("215,640! 232,720 250,810 262,893! 270,810 280,720 292,640!")
L2 = path("270,640! 278,740 288,792! 318,812 345,850 380,940 405,1012! 408,965! 440,1010 470,1055 500,1200! "
          "566,1200! 550,1085 540,960 526,870 512,790 490,705 458,596! 300,590!")
RLOCK = path("1480,640! 1490,700 1478,760 1450,830 1410,910 1372,987! 1402,946! 1398,973! 1430,922! 1440,933! "
             "1480,890 1540,830 1580,780 1620,720 1650,660 1672,600! 1700,520! 1480,520!")
SPIKE = "84,376,11 90,470,9 97,556,1"                                        # thin strand outside the left edge
# loose strands in front of the face (root to tip)
LOOSE = [
    "1470,640,8 1440,720,11 1400,790,8 1352,857,1",       # across the outer corner of the right eye
    "1212,668,2 1178,688,4 1148,708,4 1118,744,4 1094,778,3 1077,802,1",   # down the right side of the wedge
    "1185,700,2 1150,728,3 1122,762,3 1100,792,1",
    "640,625,14 590,680,17 550,735,12 525,790,6 512,823,1",   # the spike beside the left eye
]
BANDS = [
    ("200,-60,70 192,200,96 186,400,88 200,590,60", "#12120f"),
    ("330,-60,34 380,120,62 420,300,56 440,480,30", "#0f0f0f"),
    ("760,-60,30 742,100,50 702,250,42 660,390,10", "#0a0a08"),
    ("1050,-60,30 1040,80,50 1012,200,36 990,310,8", "#0a0a08"),
    ("1232,-60,40 1220,120,70 1182,300,60 1120,445,20", "#090909"),
    ("1560,-60,40 1580,200,72 1590,400,62 1572,570,30", "#080805"),
    ("1690,-60,30 1702,200,46 1696,400,40 1672,545,15", "#0a0a08"),
]
SOFTS = [
    "379,364,6 455,576,16 500,712,6", "970,500,6 879,652,16 773,818,5", "1333,379,6 1273,530,16 1197,636,6",
    "1424,273,6 1409,455,15 1364,606,6", "1576,227,6 1591,455,16 1576,636,6", "1697,152,6 1712,379,14 1697,576,5",
    "303,152,6 288,379,16 303,576,6", "182,227,6 197,455,16 242,636,6", "500,90,6 561,273,14 606,394,5",
    "758,152,6 848,303,14 909,394,5", "1061,121,6 985,303,14 894,439,5", "788,500,5 712,600,12 660,640,4",
    "620,330,6 600,450,16 560,560,6", "730,300,6 700,420,14 650,520,5", "860,420,6 810,520,14 760,600,5",
    "1120,400,5 1070,480,12 1020,560,5", "1400,450,5 1360,540,12 1310,610,5", "1250,450,5 1220,540,12 1170,620,5",
]
# the same, fainter, in the blackest part of the crown
SOFTS_TOP = [
    "680,-40,6 700,120,18 690,300,8", "840,-40,6 820,140,18 770,300,8", "960,-40,6 980,120,16 1010,260,6",
    "1130,-40,6 1140,140,18 1110,330,8", "1300,-40,6 1290,150,18 1250,330,8", "1450,-40,6 1470,200,16 1470,380,6",
]
DARKS = [
    "165,0,4 160,250,10 178,480,8 200,600,3", "275,0,4 268,200,9 262,400,9 262,600,3",
    "330,300,3 330,450,8 345,600,3", "1460,300,3 1455,450,8 1450,600,3", "1560,350,3 1555,480,8 1540,600,3",
    "1690,250,3 1680,400,8 1660,560,3",
]
LINES = [
    ("215,40,2 213,150,5 210,262,2", 0.55),
    ("355,300,2 372,400,5 385,500,6 392,600,3", 0.9),
    ("300,290,2 308,420,4 318,560,2", 0.45),
    ("330,20,2 390,130,4 440,280,2", 0.4),
    ("745,548,2 690,592,6 640,630,7 590,680,6 558,718,2", 1.0),          # along the lock beside the left eye
    ("1100,330,2 1065,400,5 1035,470,5 1000,527,2", 0.85),
    ("1250,330,2 1215,400,5 1190,460,8 1178,490,14 1145,535,20 1095,598,22 1045,645,20 1000,678,6", 0.95),
    ("1090,480,5 1040,540,13 1000,590,5", 0.5),
    ("530,90,2 636,273,6 712,424,2", 0.4),                               # crossing strands of the crown
    ("848,348,2 924,409,5 985,455,2", 0.45),
    ("1060,455,2 985,576,5 909,651,2", 0.5),
    ("227,45,2 242,227,6 235,455,2", 0.5),
    ("1000,692,2 940,750,6 882,790,3", 0.6),                             # second band of the V lock
    ("1385,0,2 1398,70,4 1400,140,2", 0.4),
    ("1340,230,2 1295,330,5 1240,430,5 1195,500,5 1140,566,2", 0.7),
    ("1500,430,2 1485,520,5 1472,602,2", 0.6),
    ("1625,420,2 1612,520,5 1600,602,2", 0.55),
    ("1530,430,2 1525,560,5 1510,650,5 1480,742,2", 0.9),                # two along the big right lock
    ("1600,480,2 1575,600,5 1535,700,5 1490,790,5 1440,872,2", 0.9),
    ("372,520,2 392,640,5 420,740,4 452,832,2", 0.7),                    # down the long left bundle
    ("415,640,2 440,760,4 470,862,2", 0.6),
    ("420,-40,2 400,150,5 372,330,5 340,480,2", 0.4), ("520,-40,2 510,160,5 470,350,5 420,520,2", 0.35),
    ("640,0,2 620,180,5 560,360,5 500,500,2", 0.3), ("150,150,2 140,330,5 150,500,2", 0.45),
    ("900,60,2 850,220,5 780,380,6 720,500,2", 0.3), ("1000,200,2 950,330,5 880,450,6 800,560,2", 0.35),
    ("1180,120,2 1120,280,5 1040,420,2", 0.3), ("960,470,2 915,560,5 870,640,5 840,690,2", 0.4),
    ("1480,0,2 1500,160,5 1500,330,2", 0.35), ("1600,60,2 1630,230,5 1640,400,2", 0.35),
    ("1700,150,2 1715,300,4 1712,430,2", 0.4), ("1320,420,2 1290,500,5 1255,570,2", 0.4),
]
# dim skin showing between the strands above the eyes (slanted slivers)
STRIPS = [
    ("440,585 462,588 462,628 440,625", "#1d1d1a"),
    ("512,589 553,592 555,606 514,602", "#20201d"),
    ("668,636 762,656 762,672 670,650", "#232423"),
    ("805,668 852,692 848,712 800,690", "#232423"),
    ("1335,606 1372,596 1374,612 1337,620", "#252522"),
    ("1383,598 1500,580 1501,594 1386,612", "#252522"),
    ("1262,632 1300,618 1302,634 1265,648", "#252522"),
    ("1318,642 1370,634 1372,648 1320,656", "#252522"),
    ("1380,628 1495,611 1496,625 1382,644", "#252522"),
    ("1310,650 1360,645 1361,657 1312,662", "#1f1f1c"),
    ("1380,646 1440,640 1441,651 1382,657", "#1f1f1c"),
]


def draw_dark(c):
    with layer(c, blur=1.6):
        _draw_dark(c)


def _draw_dark(c):
    # 1. lit face (lighter towards the bottom edge) and the walls
    c.drawPaint(paint(shader=lin((0, 760), (0, 1080), ["#2f312b", "#34362f", "#3c3e35", "#44463f"], [0, 0.42, 0.78, 1])))
    fill(c, rect(-240, 380, 480, 340), "#41463c")                                    # bright patch, far left
    fill(c, WALL_L, shader=lin((0, 0), (0, 470), ["#1b1d1a", "#262a22"]), blur=2)
    fill(c, WALL_R, shader=lin((0, 0), (0, 400), ["#242921", "#2a2f25", "#303627"]), blur=2)
    fill(c, rect(1540, 590, 640, 250), "#2f2f2c", a=0.8, blur=42)                    # dimmer face under the mass
    fill(c, MASS_R, "#171717", blur=3)
    # 2. grey outer locks
    fill(c, R1, shader=lin((200, 640), (0, 820), ["#1f1f1c", "#2a2a27"]), blur=3)
    fill(c, R2, shader=lin((0, 680), (0, 920), ["#1f1f1c", "#2a2c29"]), blur=3)
    fill(c, DTRI, "#262926", blur=3)
    fill(c, MIDB, "#2b2d2a", blur=3)
    fill(c, G1, "#262926", blur=3)
    taper(c, G2, color="#242623", blur=2.5)
    taper(c, G3, color="#373932", blur=3)
    # 3. shadow round the eyes, nose shadow, the wedge
    # (darker close under the fringe: #10120f beside the eyes, #1a1c19 / #191b18 at the lower edge)
    fill(c, MASK_L, shader=lin((0, 730), (0, 800), ["#10120f", "#151714", "#1a1c19"]), blur=3)
    fill(c, MASK_R, shader=lin((0, 720), (0, 810), ["#0f110d", "#151714", "#191b18"]), blur=3)
    fill(c, NOSE, "#1e201d", blur=4)
    fill(c, WEDGE, shader=lin((1215, 655), (1064, 800), ["#232522", "#2a2c28", "#32342e"]), blur=2)
    # 4. eyes
    for white, bright, lash, low, ic, rx, ry, hl, bc in (
            (WHITE_L, BRIGHT_L, LASH_L, LOW_L, (684, 735), 35, 32, (707, 724, 8, 14, 18), "#2c2c28"),
            (WHITE_R, BRIGHT_R, LASH_R, LOW_R, (1293, 728), 46, 34, (1330, 722, 16, 8, -15), "#262622")):
        fill(c, white, "#1d1f1c", blur=2.5)
        with clip(c, white):
            fill(c, bright, bc, blur=2)
            fill(c, ellipse(ic[0], ic[1], rx, ry), shader=rad(ic, rx, ["#0d0807", "#110606", "#160c0c"], [0, 0.6, 1.0]),
                 blur=1.5)
            fill(c, ellipse(*hl), "#322c2b", blur=1.5)
            fill(c, ellipse(ic[0] - 1, ic[1] + 13, 6, 3), "#2c2c28", blur=1.2)
        taper(c, low, color="#0c0d0b", blur=1.5)
        taper(c, lash, color="#050505", blur=1.5)
    # 5. hair: hanging locks (black at the root, grey at the tips), the mass, its lock bands and strand lines
    fill(c, L1, shader=lin((0, 680), (0, 890), ["#101010", "#181818"]), blur=2.5)
    fill(c, L2, shader=lin((0, 640), (0, 1010), ["#0a0a08", "#0f110e", "#161813"], [0, 0.45, 1]), blur=2.5)
    fill(c, RLOCK, shader=lin((0, 660), (0, 980), ["#050505", "#0d0f0b", "#151812"], [0, 0.55, 1]), blur=2.5)
    fill(c, BODY, blur=3, shader=lin((110, 0), (1790, 0), ["#12120f", "#090906", "#040403", "#070906", "#080805"],
                                     [0, 0.2, 0.47, 0.83, 1]))
    with clip(c, BODY):
        for spec, colr in BANDS:
            taper(c, spec, color=colr, a=0.6, blur=9)
        for s in SOFTS:
            taper(c, s, color="#12120f", a=0.7, blur=5)
        for s in SOFTS_TOP:
            taper(c, s, color="#0f0f0f", a=0.5, blur=6)
        for s in DARKS:
            taper(c, s, color="#040403", a=0.8, blur=4)
        fill(c, VREG, "#0e100d", blur=7)
        fill(c, LEFTREG, "#0d0d0a", blur=3)
        taper(c, V_EDGE, color="#1a1c19", a=0.85, blur=3)
        for s in V_DARK:
            taper(c, s, color="#040403", blur=3)
        taper(c, F2, color="#0d0d0a", blur=3)
    for spec, a in LINES:
        taper(c, spec, color="#191916", a=a, blur=2.2)
    taper(c, SPIKE, color="#0a0a08", blur=2)
    # 6. skin slivers between the strands, loose strands over the face
    for spec, colr in STRIPS:
        fill(c, poly(spec), colr, blur=2.6)
    for s in LOOSE:
        taper(c, s, color="#070707", blur=2.2)
