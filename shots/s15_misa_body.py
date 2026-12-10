"""Shot 15, body and metal: shoulders and chest with their soft shading and shadow shapes, the straps, the black top and the lace, the dark fur collar, the silver chain typed bar by bar, the cross pendant. 7 for the chain), in that frame's screen coordinates."""
import math

from dn import *
import skia

# ------------------------------------------------------------------------------------------- body
# far shoulder (screen left), the top edge of the chest, up under the collar, then the near shoulder at right
BODY = path("226,1131! 226,1031 239,954 264,876 297,812 329,767 361,734 400,712 445,701 490,699 535,707 580,716 "
            "619,715 652,720 697,731 780,715 845,705 897,699 930,690 950,655! 1000,690 1100,740 1200,770 1300,762 1335,800! "
            "1359,921 1400,912 1444,907 1494,912 1537,927 1575,952 1606,990 1625,1034 1634,1080 1640,1131!")
BODY_SH = lin((400, 0), (1600, 0), ["#c4c2d0", "#d6d4e1", "#c0becb", "#6e6d71", "#373739"], [0, 0.4, 0.583, 0.8, 1.0])
EDGE_L = "226,1090,70 232,1000,80 246,940,90 270,870,96 300,810,96 332,766,84 364,736,60 402,714,34 446,702,0"
EDGE_L_WIDE = "226,1090,260 232,1000,300 246,940,320 270,870,320 300,810,300 332,766,240 364,736,160 402,714,80 446,702,0"
# leaf-shaped shadow beside the strap, the shadow in the clavicle hollow, clavicle line and the leaf under it,
# the thin blade at the bottom
LEAF = path("517,878! 536,909 548,947 553,980 540,995 500,1040 455,1040 458,1005 474,960 497,915")
CLAV_1 = path("642,721! 670,722 697,733 735,753 774,770! 740,763 705,751 670,739")
CLAV_2 = "787,773,0 815,779,2.5 845,789,3.5 871,800,4 897,815,4.5 915,828,5 929,841,5 943,853,4 955,864,0"
CLAV_3 = "787,798,0 816,810,7 845,822,9 871,836,8 893,851,5 910,861,0"
BLADE = "855,980,0 862,1005,10 873,1035,14 888,1062,16 898,1085,16"
# shadow of chin, collar and chain on the chest; the thin J-shaped line left of it
CHEST_SH = path("1022,790! 1016,834 1022,862 1030,884! 1062,877 1106,874 1150,876 1200,881 1250,890 1300,904 "
                "1337,915 1359,921! 1345,800! 1100,740! 1022,740!")
HOOK_J = "980,789,0 975,820,6 972,850,8 980,875,9 996,888,7 1025,888,0"
# straps (soft grey bands), the black top and the lace
STRAP_L = "562,715,22 579,773,22 585,834,26 576,896,24 565,950,20 562,981,16"
STRAP_R = "1359,921,14 1331,952,16 1306,990,16 1281,1034,16 1262,1085,16"
CUP = path("516,1018! 522,1012 548,986 587,974.5 639,980 690,999 729,1025 761,1057 780,1131! 500,1131!")
LACE_L = path("219,1040! 226,1021 258,1012 297,1021 329,1050 342,1131! 215,1131!")

# ------------------------------------------------------------------------------------------- collar
# dark fur collar: fuzzy upper edge on the neck, lower edge on the chest; it runs into the dark hair at right
COLLAR = path("950,604! 955,601 967,606 980,615 1000,621 1011,639 1030,643 1041,652 1059,651 1070,667 1092,671 1110,683 "
              "1140,690 1160,683 1181,682 1200,696 1215,700 1233,693 1252,690 1270,682 1290,672 1310,668! 1345,800! "
              "1330,800 1307,819 1289,834 1272,845 1252,853 1225,858 1196,856 1170,858 1141,853 1125,845 1107,827 "
              "1090,815 1067,801 1045,795 1022,797 1004,786 996,771 978,767 959,745 941,734 938,680 942,630")
# pale tag under the chain, pale strip along the collar's lower edge
TAG = path("1159,827! 1185,803 1196,801 1220,815! 1207,829!")
RIM = "1195,856,0 1230,858,5 1262,856,5 1285,850,0"

# ------------------------------------------------------------------------------------------- chain
# every visible bar of the chain: (points, width, lit).  A face-on link shows as an angular loop or a U, an
# edge-on link as a single bar; shaded bars (lit = 0) are the far sides of links and are drawn first.
CHAIN = [
    # from the cross down to the ring on the shoulder
    ("650.5,449.5 667,467", 4.5, 0), ("671,460 690,473", 5.5, 1), ("657,470 690,495", 5.8, 1),
    ("714,533 694,487 690,482 740,490 743.5,501 741,505", 5.6, 1), ("724,497 749,535", 5.8, 1),
    ("721,521 759,558", 5.8, 1), ("750,524 781,555", 6.0, 1),
    ("745,556 741,592 756,597", 5.5, 1), ("764,560 762,587", 5.0, 0), ("770,562 778,600", 6.0, 1),
    ("756,591 768,627", 5.5, 1), ("748,613 752,628", 3.5, 0),
    # the ring: U link hanging from the top bar, right side, bottom run
    ("813,570 809,595", 4.0, 0), ("815,566 808,560 802,562 798,580 794,600 797,611 805,611 809,598", 5.5, 1),
    ("775,610 800,618", 6.0, 1), ("802,557 841,545 847,563", 6.0, 1), ("853,560 870,586", 4.5, 0),
    ("833,559 861,588", 6.5, 1), ("857,591 866,614", 3.5, 0), ("870,578 884,617", 6.0, 1),
    ("880,612 870,617 866,631 865,647 866,658", 5.5, 1), ("861,657 864,688", 5.5, 1),
    ("794,658 813,662", 5.0, 0), ("763,642 788,658", 6.0, 1), ("783,641 822,648", 5.5, 1),
    ("813,653 819,664 841,664 859,645", 5.8, 1), ("875,648 879,660", 5.0, 1),
    ("897,661 905,666", 5.0, 0), ("886,659 895,650 905,652", 5.5, 1),
    # along the collar to the hook at the right
    ("905,658 932,679", 6.0, 1), ("926,662 956,695", 6.0, 1), ("941,693 970,728", 6.0, 1),
    ("976,730 1007,745", 4.5, 0), ("968,717 1017,738", 6.0, 1), ("1002,745 1015,782", 6.0, 1),
    ("1019,740 1037,779", 5.5, 1), ("1033,766 1063,779", 3.5, 0), ("1022,779 1063,797", 6.0, 1),
    ("1056,780 1102,781 1104,790 1058,793 1056,780", 5.0, 1), ("1100,786 1118.5,815.5", 4.0, 0),
    ("1087,790 1113,827", 6.0, 1), ("1117,817 1156,842", 6.5, 1),
    ("1150,838 1192,831 1195,845 1157,855 1150,838", 5.5, 1),
    ("1217,842 1214,830 1228,822 1253,822 1262,836 1250,841 1217,842", 5.0, 1),
    ("1274,816 1300,808", 4.0, 0), ("1250,827 1289,801", 6.0, 1), ("1302,801 1315,786 1332,806", 4.5, 1),
]
SILVER = "#b9c1d6"
SILVER_HI = "#e2e7f3"
SILVER_LO = "#8c95a9"
OUTLINE = "#363b4a"


def _bar(spec):
    return poly(" ".join(t + "!" for t in spec.split()), closed=False)


CHAIN_PATHS = [(_bar(sp), w, lit) for sp, w, lit in CHAIN]


def chain(c):
    for want in (0, 1):
        for p, w, lit in CHAIN_PATHS:
            if lit != want:
                continue
            stroke(c, p, OUTLINE, w + 2.8, blur=0.8, cap="square", join="miter")
            if lit:
                stroke(c, p, SILVER, w + 1.2, blur=0.4, cap="square", join="miter")
                with xf(c, tx=-0.8, ty=-0.8):
                    stroke(c, p, SILVER_HI, w * 0.5, blur=0.9, cap="butt", join="miter")
            else:
                stroke(c, p, SILVER_LO, w + 1.0, blur=0.5, cap="square", join="miter")


# ------------------------------------------------------------------------------------------- cross
CROSS_V = path("586,348! 599,342! 658,443! 646,450!")
CROSS_H = path("593,411! 656,383! 663,395! 600,423!")
CROSS_RING = ellipse(646, 447, 7, 5, 40)


def cross(c):
    # dark olive rim, gold body, pale core line (the cross lies on the lit floor)
    for p in (CROSS_V, CROSS_H):
        stroke(c, p, "#4f5a36", 3.2, closed=True, blur=0.8)
    stroke(c, CROSS_RING, "#5a6440", 3.0, closed=True, blur=0.6)
    for p in (CROSS_V, CROSS_H):
        fill(c, p, "#cdd296", blur=0.7)
    stroke(c, line(593, 349, 651, 445), "#f1f4dc", 4.0, blur=1.0)
    stroke(c, line(598, 415, 658, 389), "#f1f4dc", 3.6, blur=1.0)


def body(c):
    fill(c, BODY, shader=BODY_SH, blur=1.2)
    with clip(c, BODY):
        # darker towards the bottom, the soft shadow along the far shoulder
        c.drawPaint(paint(shader=lin((0, 880), (0, 1100), ["#3c3c4600", "#3c3c4670"])))
        taper(c, EDGE_L_WIDE, color="#6f6e78", a=0.8, blur=60)
        taper(c, EDGE_L, color="#3c3d42", a=0.92, blur=26)
        fill(c, LEAF, "#4e4c58", blur=2.2)
        fill(c, CLAV_1, "#5e5c69", blur=1.8)
        taper(c, CLAV_2, color="#5a5866", blur=1.0)
        taper(c, CLAV_3, color="#968f9f", blur=1.6)
        taper(c, BLADE, color="#7e7b89", blur=2.0)
        fill(c, CHEST_SH, shader=lin((1030, 0), (1350, 0), ["#77738a", "#646272", "#53515d"]), blur=2.0)
        taper(c, HOOK_J, color="#6a6878", blur=1.6)
    taper(c, STRAP_L, color="#676472", blur=1.6)
    taper(c, "566,720,0 584,790,6 589,840,7 580,900,6 570,950,0", color="#56545f", a=0.8, blur=3)
    taper(c, STRAP_R, color="#3c3b41", blur=1.6)
    fill(c, CUP, "#1c1d23", blur=1.6)
    fill(c, LACE_L, "#25262b", blur=2.2)
    # faint lace arcs
    for i in range(4):
        x = 236 + i * 26
        stroke(c, path("%d,1050 %d,1034 %d,1050" % (x, x + 13, x + 26), closed=False), "#4a4b52", 2.0, a=0.7, blur=1.0)


def collar(c):
    fill(c, COLLAR, "#151a25", blur=2.6)
    with clip(c, COLLAR):
        fill(c, ellipse(985, 680, 55, 80, -20), "#4a5062", a=0.95, blur=20)
        fill(c, ellipse(1000, 705, 26, 34, -20), "#666d7f", a=0.8, blur=12)
        fill(c, ellipse(1050, 730, 40, 30, 20), "#333848", a=0.8, blur=14)
    # fur: soft round tufts along both edges (generated: places along the typed edges, size by rnd)
    top = sample_spline("955,601 967,606 980,615 1000,621 1011,639 1030,643 1041,652 1059,651 1070,667 1092,671 1110,683 "
                        "1140,690 1160,683 1181,682 1200,696 1215,700 1233,693 1252,690 1270,682 1290,672", False, 13.0)[0]
    for i, (x, y) in enumerate(top):
        r = 6.5 + 4.5 * rnd("s15fur", i)
        colr = "#333848" if x < 1040 else "#161b26"
        fill(c, ellipse(x - 1.5, y - 2.5, r * 1.15, r * 0.8, -25), colr, blur=2.4)
    low = sample_spline("941,734 959,745 978,767 996,771 1004,786 1022,797 1045,795 1067,801 1090,815 1107,827 1125,845 "
                        "1141,853", False, 14.0)[0]
    for i, (x, y) in enumerate(low):
        r = 6 + 4 * rnd("s15furb", i)
        fill(c, ellipse(x - 2, y + 2.5, r * 1.1, r * 0.8, 30), "#2a2f3e" if x < 1040 else "#161b26", blur=2.4)
    fill(c, TAG, "#b9b9c4", blur=1.2)
    taper(c, RIM, color="#a9a8b4", blur=1.4)
