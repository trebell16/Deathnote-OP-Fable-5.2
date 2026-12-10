"""2607 (the arm with its curl and flick, the right stem's flag, both stems' upper halves), 2655 (the two spurs on the left and the bay between them, the right stem's swept end) and 2709 (the foot with its flick, the small third spur). Six closed outlines of my own choosing, a point wherever the contour bends and one every 20..60 px on the the pan offsets (camera in s21_watari.py: a pure vertical pan): 2607 -> dx +0.9, dy -423.5; 2709 -> dx +1.9, dy +470.0. Watari travels with the letter, so the parts behind him are never seen; there the outlines are simply closed (straight edges marked "hidden")."""
from dn import *


def sh(spec, dx, dy):
    """shift a point string (written in another key frame's coordinates) into 2655 coordinates"""
    out = []
    for tok in spec.split():
        bang = tok.endswith("!")
        t = tok.rstrip("!")
        v = [float(a) for a in t.split(",")]
        v[0] += dx
        v[1] += dy
        s = "%.1f,%.1f" % (v[0], v[1]) + ("".join(",%g" % a for a in v[2:]))
        out.append(s + ("!" if bang else ""))
    return " ".join(out)


F07 = (0.9, -423.5)     # frame 2607 screen -> 2655 coordinates
F09 = (1.9, 470.0)      # frame 2709 screen -> 2655 coordinates

# ---- left stroke, upper part (read on 2607): from the curl's tip clockwise: over the arm's top to the flick,
# round the flick's blunt end, down the stroke's right side, straight across inside the stem at y 700 (hidden
# seam, A_MID overlaps it), up the left side to the sharp notch under the arm, back along the arm's underside.
A_ARM = path(sh(
    "97,297 104,278 118,255 140,220 160,197 200,155 240,120 300,91 340,75 380,65 420,59 460,57 500,58 540,62 "
    "580,70 620,77 660,87 700,99 740,110 780,121 820,130 860,138 900,143 940,143 980,141 1040,130 1100,119 "
    "1140,108 1180,95 1220,80 1250,69 1268,64 1282,68 1288,79 1281,92 1262,99 "
    "1240,110 1220,125 1200,140 1180,153 1160,170 1140,185 1120,200 1100,218 1080,243 1060,267 1040,297 1027,323 "
    "1017,347 1010,370 1000,400 992,430 985,460 981,490 979,520 979,563 981,630 984,700! "
    "656,700! 653,640 655,607 658,577 663,550 672,523 682,500 693,480 707,457 722,436 740,413 757,396 778,376 "
    "801,356 820,342 838,328 857,311 875,284! "
    "860,279 820,285 780,293 740,301 700,307 660,311 620,312 580,309 540,305 500,301 460,297 420,288 380,277 "
    "340,265 300,258 273,257 240,260 207,268 180,283 160,300 142,323 133,331 122,334 108,328 98,313", *F07))

# ---- left stroke, middle (read on 2655): the stem's left side with the two spurs and the round bay between
# them, down to where the lower spur's underside goes behind Watari's shoulder; hidden from there (closed straight
# across at y 900); then up the stem's right side, which is in view only down to the hat (y about 470).
A_MID = path(
    "657,270! 657,335 653,350 645,358 633,363 600,365 560,365 520,369 490,375 460,384 430,395 400,407 373,421 "
    "353,432 340,444 333,457 341,467 360,473 400,480 440,486 470,492 500,500 530,512 560,525 580,537 600,550 "
    "620,565 640,582 657,598 670,617 679,633 685,647 681,658 670,666 647,670 "
    "613,670 580,667 547,665 513,664 480,665 453,668 433,675 420,682 411,693 420,703 440,713 460,724 480,733 "
    "500,740 520,747 540,755 560,767 580,780 597,792 613,802 640,826 660,860 670,900! "
    "1006,900! 1005,600 1003,465 1001,440 999,407 996,367 990,317 984,270!")

# ---- the foot (read on 2709): a flat-topped slab coming out from behind Watari's right arm, its end flicked up
# to the right, the underside running back down-left on a slant and then level. Its left end is hidden.
A_FOOT = path(sh(
    "1300,514! 1377,513 1430,512 1497,511 1563,513 1620,514 1660,517 1700,519 1730,518 1750,513 1767,502 "
    "1783,490 1800,478 1813,470 1821,469 1824,476 1820,483 1807,495 1787,512 1767,528 1747,545 1727,558 1700,577 "
    "1680,593 1660,607 1640,618 1620,633 1597,652 1570,670 1543,685 1517,693 1480,698 1430,698 1360,697 "
    "1300,697!", *F09))

# ---- the small third spur at the lower left (read on 2709), a pale point showing beside Watari's left sleeve
A_SPUR3 = path(sh("372,672 385,664 430,663 480,664! 480,705! 420,692 400,685 380,679", *F09))

# ---- right stroke, upper part (read on 2607): up the left side, over the shoulder into the long flag, round its
# tip, back under the flag and down the right side; closed straight across at y 990 (hidden seam, B_LOW overlaps).
B_UP = path(sh(
    "1139,990! 1137,957 1133,890 1128,823 1125,757 1123,700 1121,663 1120,615 1121,563 1123,530 1125,497 1129,463 "
    "1135,433 1142,407 1150,383 1160,360 1168,340 1182,320 1200,297 1220,270 1240,245 1260,221 1280,200 1300,182 "
    "1320,168 1340,157 1360,147 1380,137 1400,128 1420,120 1440,113 1460,107 1480,103 1500,98 1520,94 1540,91 "
    "1560,87 1580,84 1600,83 1620,81 1640,80 1660,78 1700,76 1722,76 1738,82 1750,92 1743,102 1727,108 "
    "1700,115 1680,119 1660,121 1640,123 1620,126 1600,130 1580,136 1560,143 1540,152 1520,163 1500,177 1487,190 "
    "1473,207 1460,227 1450,247 1443,267 1438,290 1435,313 1433,337 1431,400 1428,480 1428,540 1432,620 1434,700 "
    "1436,790 1435,857 1432,897 1427,943 1420,990!", *F07))

# ---- right stroke, its end (read on 2655, checked on 2709): the right side sweeps round to the lower left and
# runs under Watari's collar; the left side goes under the hat brim at y about 590 and is kept under the hat from
# there (hidden), so nothing of it shows beside the brim.
B_LOW = path(
    "1137,480! 1138,520 1140,560 1143,587 1136,612 1119,650 1110,720 1130,790 1170,822 1215,828 1255,818 "
    "1285,800 1299,788 1312,775 1325,761 1338,746 1352,727 1366,706 1378,684 1392,650 1404,622 1416,592 1425,560 "
    "1430,520 1432,480!")

LETTER = union(union(union(A_ARM, A_MID), union(A_FOOT, A_SPUR3)), union(B_UP, B_LOW))
