"""Shot 19, the bite (2421..2426): the burst of torn flesh and juice on frame 2421 (typed in the screen"""
from dn import *
import skia

BURST_MIST = path("915,255 960,262 1010,300 1080,350 1150,405 1210,455 1240,500 1252,560 1250,640 1242,720 "
                  "1226,800 1206,880 1182,960 1160,1040 1050,1050 960,1040 890,1010 880,960 892,900 906,858 "
                  "926,818 946,760 954,690 960,600 956,510 944,420 930,340 916,290")
BURST_WEDGE = path("920,262! 936,262 962,300 984,345 1000,400 1010,450 1008,484! 960,514! 951,470 943,420 "
                   "932,360 922,300")
BURST_BAND = path("962,574 1000,567 1060,565 1120,565 1180,567 1197,577! 1192,598 1160,610 1100,616 1040,621 "
                  "1000,626 968,640! 960,606")
BURST_FAN = path("962,640! 1000,628 1008,700 1022,790 1045,880 1075,980 1100,1055! 884,1055! 884,960 896,900 "
                 "908,858 928,818 948,760 955,700")
BURST_FAN_EDGE = "930,818,5 911,858,11 899,900,12 889,950,10 884,1000,4"
BURST_PINK = "962,502,8 1000,500,15 1060,499,14 1120,500,12 1170,503,8 1195,506,2"
BURST_RED1 = path("985,446 1040,442 1100,440 1160,444 1200,455 1218,470! 1205,484 1160,482 1100,478 1040,478 "
                  "990,476")
BURST_RED2 = path("960,516 1000,512 1100,510 1180,508 1215,490! 1232,500 1228,520 1200,540 1150,555 1060,562 "
                  "1000,566 962,572!")
BURST_HOLLOW = path("1000,630 1060,624 1130,618 1190,606 1225,596 1245,612! 1250,650 1244,700 1225,750 "
                    "1180,772 1120,775 1060,760 1010,730 992,690 990,650")
BURST_RIM = "1228,598,4 1244,620,10 1248,660,10 1242,710,8 1232,760,7 1220,820,7 1205,880,6 1188,940,6 1170,1000,5 1156,1045,2"
BURST_WISP = "1208,450,2 1226,446,8 1244,447,6 1260,453,1"
BURST_DASHES = [("968,452,2 1000,449,5 1040,450,4 1066,453,1", "#5a0c1c"),
                ("976,469,2 1010,466,4 1050,468,3 1076,470,1", "#6a1626"),
                ("966,529,2 1010,525,4 1080,524,3 1150,522,3 1196,516,1", "#6a1a2a"),
                ("1004,612,1 1040,634,4 1090,640,3 1130,636,1", "#5a2a34")]


def draw_burst(c, a=1.0):
    """the white-and-red burst where the mouth meets the apple; a = strength (frame 2421 only)"""
    if a <= 0.003:
        return
    with layer(c, a=a, blur=3.0):
        fill(c, BURST_MIST, shader=lin((0, 262), (0, 1040), ["#6d2c3e", "#481f30", "#3a2630", "#362b31"],
                                       [0, 0.3, 0.6, 1.0]), a=0.94, blur=9)
        with clip(c, BURST_MIST):
            fill(c, ellipse(1100, 380, 120, 50, 32), "#7c5058", a=0.45, blur=24)
        fill(c, BURST_HOLLOW, shader=rad((1125, 722), 150, ["#1c0e15", "#2c161d", "#3a2630"]), blur=5)
        fill(c, BURST_RED2, "#2b0207", blur=3)
        fill(c, BURST_RED1, shader=lin((990, 0), (1215, 0), ["#3e1f2b", "#4a1422", "#7a0c22"]), blur=3)
        fill(c, ellipse(1219, 503, 13, 17, 10), "#7a0a1e", a=0.9, blur=4)
        taper(c, BURST_RIM, color="#7a0a1c", a=0.9, blur=2.5)
        # the pale strips
        fill(c, BURST_FAN, shader=lin((900, 0), (1090, 0), ["#95807e", "#817172", "#645256"]), blur=5)
        with clip(c, BURST_MIST):
            fill(c, ellipse(1085, 930, 60, 150, -12), "#362b31", a=0.75, blur=30)
        taper(c, BURST_FAN_EDGE, color="#e9d4d2", a=0.9, blur=3)
        fill(c, BURST_BAND, shader=lin((960, 0), (1195, 0), ["#786972", "#6c595e", "#6b585d"]), blur=3)
        fill(c, BURST_WEDGE, shader=lin((0, 262), (0, 510), ["#8a6a72", "#928187", "#9e9497"]), blur=3)
        taper(c, BURST_PINK, color="#5b3137", a=0.95, blur=2.5)
        taper(c, BURST_WISP, color="#6c7682", a=0.9, blur=2)
        # ragged ends: thin red dashes at the left of the upper streak, a lighter thread through the dark one
        for spec, col_ in BURST_DASHES:
            taper(c, spec, color=col_, a=0.9, blur=1.2)


BITE_HAZE = path("722,420 765,345 830,318 892,345 928,440 938,560 930,650 915,730 893,800 850,835 800,805 "
                 "765,740 748,650 742,560 728,490")
BITE_GREY = path("762,590 800,575 850,575 886,600 888,660 880,740 860,800 830,812 800,790 776,720 760,650")
BITE_FROST = "904,405,6 922,480,18 929,560,24 924,650,26 912,730,24 897,790,14"
BITE_CRATER = path("600,575 680,560 745,585 790,640 815,720 828,790 836,845 832,900 818,950 795,1000 762,1042 "
                   "725,1068 660,1074 590,1062 540,1040 508,1000 488,962 474,925 478,895 500,870 520,842 "
                   "536,800 546,765 552,720 560,660 575,610")
BITE_FLESH = path("558,700 568,722 572,762 580,788 610,790 640,798 648,835 646,880 642,915 660,945 700,960 "
                  "745,972 770,995 768,1026 742,1050 700,1062 645,1062 592,1054 552,1034 522,1002 500,968 "
                  "484,940 478,920 485,900 508,878 530,852 541,825 546,795 550,765 552,730")
# outer edge = the apple's outline after the bite; the crescent's inner edge lies ~60 px inside it
BITE_SKIN = path("886,812 868,845 858,885 844,922 824,962 796,1000 766,1040 738,1082! 690,1092 722,1050 "
                 "750,1010 774,965 790,920 800,875 808,835 826,806!")
BITE_NOTCH = path("925,680! 912,740 896,790 876,830 860,880 846,920 826,960 796,1000 766,1040 730,1095! 1010,1095! "
                  "1010,680!")
BITE_SPIKE = "556,702,2 558,740,8 561,775,13 570,798,20"
BITE_STREAK = "618,800,10 620,830,26 618,870,24 614,902,12 610,920,3"
BITE_LIGHT = noise(0.03, 0.022, 3, 7.0, color="#b9a79c")
BITE_DARK = noise(0.026, 0.034, 3, 3.0, color="#45302a")
HAZE_MOTTLE = noise(0.02, 0.016, 3, 11.0, color="#766a6a")


def draw_notch(c):
    """takes the bitten slice off the apple's outline: call it inside the apple's own layer"""
    fill(c, BITE_NOTCH, "#000000", blend="dstout", blur=1.5)


def draw_crater(c, a=1.0, blur=0.0):
    """the bitten flesh; a = strength, blur = extra softness once the apple has swung away"""
    if a <= 0.003:
        return
    with layer(c, a=a, blur=blur):
        # the veil over the apple's right side
        fill(c, BITE_HAZE, "#6a4046", a=0.8, blur=18)
        fill(c, ellipse(812, 515, 50, 55), "#3f2f2e", a=0.75, blur=14)
        fill(c, BITE_GREY, "#6a5f5f", a=0.75, blur=16)
        fill(c, BITE_GREY, shader=HAZE_MOTTLE, a=0.6, blur=12)
        taper(c, BITE_FROST, color="#b07c84", a=0.9, blur=7)
        fill(c, ellipse(880, 490, 24, 50, -8), "#6a5c5c", a=0.6, blur=10)
        # crater: dark brown wall, darker hollow at the right
        fill(c, BITE_CRATER, shader=lin((620, 570), (800, 1050), ["#32110b", "#2a0c0c", "#3d2b24"]), a=0.85, blur=12)
        fill(c, ellipse(655, 632, 52, 34, -15), "#4a2210", a=0.25, blur=20)
        fill(c, ellipse(718, 885, 58, 95, 6), "#3d2728", a=0.8, blur=16)
        # the pale flesh
        fill(c, BITE_FLESH, shader=lin((560, 790), (720, 1040), ["#b49e94", "#98857b", "#7b6c5f"]), blur=6)
        with clip(c, BITE_CRATER):
            fill(c, BITE_FLESH, shader=BITE_LIGHT, a=0.55, blur=3)
            fill(c, BITE_FLESH, shader=BITE_DARK, a=0.75, blur=3)
            fill(c, ellipse(505, 920, 36, 46, 25), "#5a4040", a=0.8, blur=8)
            fill(c, ellipse(498, 908, 10, 11), "#6e5356", a=0.8, blur=3)
            fill(c, ellipse(545, 850, 16, 26, 10), "#604c41", a=0.7, blur=6)
            fill(c, ellipse(565, 892, 26, 32, 10), "#452c28", a=0.85, blur=8)
            fill(c, ellipse(590, 810, 44, 18, 4), "#baa49a", a=0.85, blur=7)
            taper(c, BITE_SPIKE, color="#876465", blur=3)
            taper(c, BITE_STREAK, color="#a59386", blur=4)
            taper(c, "620,812,3 622,850,10 618,888,6 615,905,2", color="#baa69b", a=0.8, blur=3)
            fill(c, ellipse(545, 962, 22, 18), "#57433c", a=0.6, blur=7)
            fill(c, ellipse(662, 958, 22, 16), "#57433c", a=0.6, blur=7)
            fill(c, ellipse(602, 990, 46, 24, -6), "#9e8a7f", a=0.8, blur=9)
            fill(c, ellipse(700, 1012, 40, 22, -10), "#857568", a=0.6, blur=9)
            fill(c, ellipse(730, 856, 18, 15), "#30191a", a=0.9, blur=5)
        fill(c, BITE_SKIN, shader=lin((860, 860), (720, 1080), ["#92041e", "#84041b", "#7b0118"]), blur=7)
