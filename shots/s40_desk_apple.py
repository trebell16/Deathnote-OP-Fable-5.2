from dn import *
import skia

# silhouette, clockwise from the top of the bite
APPLE = path("791,396 796,386 803,377 815,363 827,350 847,338 867,332 883,329 897,330 910,334! 922,330 937,327 957,325 "
             "983,327 1003,330 1012,335 1023,335 1040,332 1060,332 1077,335 1090,338 1100,345 1110,357 1123,370 1137,390 "
             "1147,410 1157,430 1163,450 1167,470 1168,490 1167,510 1163,527 1158,550 1152,577 1143,603 1133,630 1123,653 "
             "1113,673 1100,697 1087,717 1073,733 1057,743 1040,747 1003,748 977,747 950,748 923,747 897,745 877,740 857,727 "
             "837,710 820,690 805,667 793,643 782,620 773,593 768,560 765,530 765,512 767,498 772,486 780,476 787,462 "
             "790,443 792,420")
# the bite: exposed flesh with a jagged skin edge along its top
BITE = path("791,396! 797,393 803,395 808,392 815,397 822,397 828,401 834,405 840,411 846,418 851,426 855,436 857,450 "
            "857,465 856,480 855,492 852,505 849,516 843,526 834,533 826,537 818,536 812,533 806,527 799,527 791,531 "
            "783,531 775,526 768,516 765,505 768,492 774,483 781,475 787,462 790,443 792,420")
BITE_DARK = path("826,404 836,410 845,420 850,435 852,455 852,475 850,495 846,510 838,522 826,528 832,510 836,490 "
                 "838,468 837,446 833,428")
STEM = path("950,286 954,281 959,282 961,290 962,310 964,330 966,345 968,356 964,360 960,358 958,345 956,325 953,305")
CREASE = "905,350 920,354 937,358 963,361 990,364 1003,365 1012,358 1030,353"
# shadow of the apple inside the ring of light
SHADOW = path("385,728 410,700 470,678 560,660 680,654 800,656 900,668 980,692 1040,722 1062,744 1000,760 900,768 "
              "800,776 700,784 600,792 500,792 430,775 395,752")


def apple_shadow(c):
    with layer(c, blur=14):
        fill(c, SHADOW, shader=lin((400, 0), (1000, 0), ["#3a5052", "#2e4144", "#283a3e"]))
    # brighter light where the pool meets the apple's foot (bottom right)
    with layer(c, blur=14, blend='screen'):
        fill(c, ellipse(960, 788, 140, 20, rot=-8), "#6a8c7c", a=0.8)
        fill(c, ellipse(1060, 752, 60, 18, rot=-25), "#7aa490", a=0.9)
        fill(c, ellipse(1095, 728, 30, 18, rot=-50), "#7aa490", a=0.8)


def apple(c):
    fill(c, APPLE, shader=lin((0, 325), (0, 748), ["#e9091f", "#890016", "#64000f", "#330004", "#160607"],
                              [0.13, 0.25, 0.34, 0.56, 0.96]))       # the bright top tone holds above 0.13
    with clip(c, APPLE):
        # darker towards the left, brighter red towards the right
        fill(c, rect(760, 400, 420, 360), shader=lin((770, 0), (1170, 0), ["#00000060", "#00000000", "#ff102000", "#ff102030"], [0, 0.35, 0.75, 1]))
        # the lit top band and lobes
        with layer(c, blur=10):
            fill(c, path("795,390 830,350 900,335 960,333 1030,338 1100,350 1130,385 1100,405 1000,405 900,402 820,410"), "#f21222", a=0.6)
        # rim of the stem hollow: lighter above the crease, darker below it
        with layer(c, blur=5):
            fill(c, path("900,348 940,352 990,356 1020,350 1030,355 1000,368 960,366 920,360"), "#a00010", a=0.5)
        taper(c, CREASE, 4.5, "#5a000c", a=0.75, w0=0.3, w1=0.3, blur=1.2)
        taper(c, "872,342 900,346 930,350", 5, "#ff6a68", a=0.35, w0=0.2, w1=0.2, blur=3)
        # bright red band down the right side
        with layer(c, blur=12):
            fill(c, path("1120,440 1150,470 1158,520 1150,580 1132,630 1110,670 1100,660 1112,610 1118,560 1115,500 1105,460"), "#f0101e")
        # pale pink top rim highlights
        with layer(c, blur=4):
            fill(c, path("845,343 870,336 895,336 905,341 880,346 855,348"), "#f06a6a", a=0.6)
        # highlights on the body: a long pinkish streak and a small blob
        with layer(c, blur=2.2):
            fill(c, path("992,437 1004,430 1030,429 1058,429 1080,427 1094,436 1092,450 1064,448 1034,447 1004,446"), "#f6b0aa", a=0.9)
            fill(c, path("905,433 912,425 920,426 922,436 916,444 908,444"), "#d86070", a=0.8)
            fill(c, path("1089,416 1094,414 1097,430 1095,446 1091,447 1089,432"), "#fff0ea", a=0.95)
        # the big white-pink specular glow on the right shoulder
        with layer(c, blur=7):
            fill(c, path("1098,352 1120,362 1140,386 1156,420 1166,460 1168,490 1150,488 1140,455 1126,430 1104,418 1092,396 1092,370"),
                 shader=rad((1128, 405), 80, ["#fffcf6", "#fff2e4", "#fcd2a8", "#f8805a", "#f0302c"], [0, 0.35, 0.6, 0.8, 1]))
            fill(c, ellipse(1124, 404, 30, 40, rot=-25), "#fffcf4", a=0.9)
        # soft reflected light from the pool along the bottom
        with layer(c, blur=10):
            fill(c, path("960,742 1040,738 1080,724 1100,700 1090,690 1060,720 1000,734"), "#7a3a40", a=0.7)
        # faint lighter red rim down the left side below the bite
        taper(c, "768,540 772,590 782,622 798,656 820,690", 10, "#4a0612", a=0.6, w0=0.4, w1=0.2, blur=4)
    # bite flesh: cream, paler at the lower left, olive near the skin, with a darker core line
    fill(c, BITE, shader=lin((775, 520), (850, 410), ["#b4b694", "#9a9466", "#7e7440", "#625628"], [0, 0.35, 0.7, 1]))
    with clip(c, BITE):
        fill(c, BITE_DARK, "#4e4220", a=0.55, blur=3)
        taper(c, "830,412 842,440 846,470 842,500 834,520", 3, "#5a4a20", a=0.6, blur=1.5)
        fill(c, path("772,505 788,486 805,492 810,512 798,524 781,524"), "#c4c6a8", a=0.6, blur=6)
    # jagged skin edge round the bite, with a red notch at its top
    taper(c, "791,396 797,393 803,395 808,392 815,397 822,397 828,401 834,405 840,411 846,418 851,426 855,436 857,450 857,465 "
             "856,480 855,492 852,505 849,516 843,526 834,533 826,537 818,536 812,533 806,527 799,527 791,531 783,531 775,526 "
             "768,516", 3.2, "#5a0010", a=0.85, w0=0.5, w1=0.4)
    # dark skin lip under the bite
    taper(c, "772,532 790,537 806,533 820,541 836,539 848,528", 5, "#3a0008", a=0.7, w0=0.3, w1=0.3, blur=1.5)
    fill(c, path("833,404 837,405 838,409 834,409"), "#c8404a", a=0.7, blur=0.8)
    # thin dark outline round the apple
    stroke(c, APPLE, "#2a0408", 2.4, a=0.7)
    # stem: pale grey with a dark edge, sitting in the hollow
    fill(c, STEM, shader=lin((950, 0), (968, 0), ["#9a9e98", "#e0e4dc", "#c4c8c0", "#8a8e88"]))
    stroke(c, STEM, "#3a3c38", 1.6, a=0.8)
    # the whole silhouette glows softly against the dark (strongest at the top and on the lit right side)
    with layer(c, blur=7, blend='screen'):
        with clip(c, APPLE, diff_=True):
            stroke(c, APPLE, "#9aa49a", 7, a=0.55)
            taper(c, "1003,327 1060,330 1100,345 1137,390 1160,440 1168,490 1160,540 1145,600 1120,655 1090,710 1060,742", 14, "#c8d0c4", a=0.6)
    # halo of the glow spilling past the silhouette
    with layer(c, blur=18, blend='screen'):
        fill(c, ellipse(1135, 410, 45, 70, rot=-20), "#c0b8a8", a=0.55)
