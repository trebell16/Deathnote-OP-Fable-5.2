"""Shot 6, the face (frame 243 coordinates): head bowed and turned, lit from the upper left. The ear and the near cheek catch the light (one pale grey shape, cut by the jaw line), everything right of the shadow edge is dark grey: the one visible eye with its red crescent, nose plane, mouth; the far side falls to black. Every point typed"""
from dn import *
import skia

SHADE = path("1280,380! 1940,380! 1940,1100! 1357,1100! 1350,1040 1340,980 1330,920 1322,860 1317,817! 1298,865! "
             "1290,853 1283,820 1281,760 1280,687!")
# the lit side: back edge of the ear, the notch where the collar pokes up (1298..1360, 842..868), the jaw line down to
# the chin, then back up along the shadow edge of nose and brow
LIT = path("1278,560! 1280,687 1281,760 1283,820 1290,853 1298,865! 1307,856 1315,847 1325,842 1337,843 1346,849 "
           "1353,859 1360,867! 1380,900 1400,933 1420,963 1443,993 1467,1023 1490,1050 1506,1073! 1503,1040 1502,1002 "
           "1499,960 1502,918 1509,876 1523,834 1533,792 1538,755 1536,718 1523,681 1506,662 1496,650! 1486,560!")
# neck under the jaw line, between the thin collar line (left) and the jaw
NECK = path("1320,817! 1322,860 1330,920 1340,980 1350,1040 1357,1100! 1530,1100! 1506,1073 1490,1050 1467,1023 "
            "1443,993 1420,963 1400,933 1380,900 1360,867 1353,859 1346,849 1337,843 1325,842!")
NECK_LINE = "1317,817,1 1322,860,2.5 1330,920,3 1340,980,3 1350,1040,3 1357,1090,2"
JAW_LINE = "1360,867,1 1380,900,3 1400,933,3.5 1420,963,3.5 1443,993,3.5 1467,1023,3 1490,1050,3 1506,1073,2"
# far side of the face beyond the bridge of the nose, and the dark under nose and mouth at the lower right
FAR_SIDE = path("1745,700! 1740,780 1738,876 1736,928 1728,965 1740,1000 1760,1050 1775,1100! 1940,1100! 1940,540! "
                "1790,540! 1760,640")
DARK_LOW = path("1728,966! 1700,995 1680,1018 1662,1040 1649,1057 1630,1100! 1940,1100! 1940,960!")
# forehead in the shadow of the fringe: dark with the teal of the hair in it
FOREHEAD = path("1290,380! 1940,380! 1940,640! 1800,650 1700,640 1640,620 1560,600 1500,596 1440,600 1290,600!")

SOCKET = path("1500,600 1560,598 1640,620 1700,660 1720,700 1700,730 1640,725 1580,705 1530,670")
EYE_WHITE = path("1533,639! 1541,643 1550,648 1558,651 1564,654 1567,659 1568,667 1568,674! 1564,675 1559,671 1554,667 "
                 "1549,661 1544,656 1537,646")
EYE_GREY = path("1568,659! 1580,667 1592,678 1597,688! 1590,689 1578,682 1568,675!")
EYE_DARK = path("1598,658 1612,660 1630,664 1648,670 1660,679 1663,690 1657,692 1648,690 1638,691 1628,690 1620,687 "
                "1614,686 1604,684 1597,676")
HIGHLIGHT = path("1597,671 1604,669 1612,673 1620,672 1624,677 1620,682 1610,687 1602,685 1597,680")
IRIS = path("1614,686 1620,694 1630,698 1642,699 1652,696 1657,690 1655,686! 1648,689 1638,691 1628,690 1620,687")
LID_UP = "1528,632,1 1540,637,4 1556,643,5 1580,652,6 1602,660,7 1630,666,7.5 1650,672,7 1664,682,5 1670,694,1"
LID_SKIN = "1524,622,2 1556,633,6 1594,646,7 1626,656,6 1648,664,2"
CREASE = "1510,610,1 1530,614,5 1550,620,7 1570,626,8 1590,633,8 1618,644,8 1642,654,5 1655,662,1"
LID_LOW = "1568,676,1 1586,686,2.5 1602,694,3 1618,701,3 1638,704,3 1656,702,2.5 1666,696,1"
LOW_SKIN = "1575,690,1 1596,700,5 1618,708,6 1640,711,5 1660,708,1"
UNDER_EYE = path("1600,705 1700,690 1752,715 1748,800 1722,812 1680,785 1625,752")
FAR_EYE = path("1880,766 1890,763 1899,769 1892,776 1884,773")

# ------------------------------------------------------------------------------------------------ nose, mouth
NOSE_PLANE = path("1733,807! 1737,840 1738,876 1736,928 1728,965! 1710,960 1691,949 1678,923 1675,897 1686,868 1702,844 "
                  "1723,818")
NOSE_UNDER = "1680,935,0.5 1692,950,2.5 1708,960,3 1722,966,2.5 1730,962,1"
BRIDGE = "1736,800,1 1739,850,2 1738,900,2 1733,945,2 1728,965,1"
MOUTH = "1523,1000,1 1545,1008,2.5 1565,1013,3 1590,1017,3 1607,1018,3 1630,1017,3 1649,1014,2.5 1670,1007,1"
LIP_LIGHT = path("1544,1034 1565,1040 1586,1047 1605,1052 1617,1055! 1600,1046 1580,1039 1560,1034")


def draw_face(c):
    # shade side: #30393c by the shadow edge, #2a3034 mid cheek, #23272b towards the chin
    fill(c, SHADE, shader=lin((1540, 700), (1700, 1040), ["#30393c", "#2a3034", "#25292d", "#202428"], [0, 0.35, 0.7, 1.0]))
    fill(c, FOREHEAD, shader=lin((0, 400), (0, 640), ["#2a4950", "#1e3c47", "#1c2a30"], [0, 0.6, 1.0]), blur=10)
    fill(c, FAR_SIDE, shader=lin((1740, 0), (1900, 0), ["#171b1d", "#0e1315"]), blur=16)
    fill(c, DARK_LOW, "#0f1317", blur=6)
    fill(c, NECK, shader=lin((0, 840), (0, 1080), ["#454f54", "#3b4449", "#2b3437"], [0, 0.5, 1.0]), blur=1.2)
    # lit ear and cheek: #77848a at the ear, #61676b on the cheek, #484c50 at the chin
    lit = lin((1290, 680), (1500, 1040), ["#7a878d", "#666e73", "#575e62", "#484c50"], [0, 0.35, 0.65, 1.0])
    fill(c, LIT, shader=lit, a=0.55, blur=9)          # soft halo: the ear's back edge and the shadow edge are soft
    fill(c, LIT, shader=lit, blur=1.6)
    taper(c, JAW_LINE, color="#2a3236", blur=0.9)
    taper(c, NECK_LINE, color="#2a3338", blur=0.9)
    fill(c, UNDER_EYE, "#1d2627", a=0.8, blur=14)
    fill(c, NOSE_PLANE, "#2d3235", blur=3)
    taper(c, BRIDGE, color="#101416", a=0.5, blur=3)
    taper(c, NOSE_UNDER, color="#12161a", blur=0.9)
    # eye
    fill(c, SOCKET, "#1b2225", a=0.7, blur=8)
    taper(c, LID_SKIN, color="#363d40", a=0.6, blur=2.0)
    taper(c, CREASE, color="#141a1d", blur=2.0)
    taper(c, LOW_SKIN, color="#343b3e", a=0.5, blur=2.0)
    fill(c, EYE_GREY, "#434c4e", blur=1.0)
    fill(c, EYE_WHITE, shader=lin((1536, 640), (1568, 672), ["#7f898c", "#737d80"]), blur=0.9)
    fill(c, EYE_DARK, "#1a1317", blur=1.6)
    fill(c, IRIS, "#5a0616", blur=4.0)                 # the red's soft glow
    fill(c, IRIS, shader=lin((1614, 690), (1657, 692), ["#800020", "#7a001f", "#5e0419"]), blur=1.1)
    fill(c, HIGHLIGHT, shader=lin((1597, 0), (1624, 0), ["#665f68", "#744e5b"]), blur=1.3)
    taper(c, LID_UP, color="#0d1012", blur=0.9)
    taper(c, LID_LOW, color="#121618", blur=0.9)
    # mouth
    taper(c, MOUTH, color="#0f1315", blur=0.9)
    fill(c, LIP_LIGHT, "#343a3d", blur=1.6)
    fill(c, FAR_EYE, "#2d2e35", blur=1.2)
