"""A square stern face: flat-topped short dark hair with a small tuft over the forehead, a thick brow slanting down into a dark knot over the nose, narrow dark eyes, the nose's side plane in half shadow, a down-turned mouth; the front of the face is lit, the temple, ear and jaw side are in the shadow tone, the back of the hair is near-black. Far out of coordinates; nothing is taken from s20_taskforce_h6.py except the camera constants K_S / K_TX / K_TY (a draw_h6 moves the drawing into the head's key-frame (2606) coordinates with the inverse of that camera; the shot's CAM_H6 is untouched. Check in the typed coordinates with"""
from dn import *
import skia

K_S, K_TX, K_TY = 0.9989, 7.2, 0.6


# ---------------------------------------------------------------------------------------------- hair
HAIR = path("1440,640! 1440,300 1470,290 1499,288 1520,283 1540,281 1568,284 1595,288 1641,299 1680,314 1718,337 "
            "1749,364 1772,395 1788,430 1790,461 1784,469! 1777,466 1770,467! 1764,488! 1752,472! 1700,474 1650,476 "
            "1607,477! 1603,520 1597,557! 1557,569 1535,600 1528,640!")
HAIR_DARK = path("1480,430 1500,400 1530,380 1565,372 1599,376 1607,415 1611,468 1607,477 1603,520 1597,557 1557,569 "
                 "1535,600 1528,640 1480,640")

# ---------------------------------------------------------------------------------------------- skin
# shadow tone: temple, ear region, the side of the cheek and jaw, the neck
SHADOW = path("1607,477! 1760,474! 1756,700! 1700,850! 1689,858 1623,823 1506,767! 1500,700 1528,640 "
              "1535,600 1557,569 1597,557 1603,520")
# the lit front of the face: forehead (with the notch of the tuft), brow ridge, nose, lips, chin; its back edge
# steps left at the cheekbone and runs down to the chin
LIT = path("1643,481! 1700,478 1752,476! 1764,490! 1770,470! 1778,468 1782,470! 1784,508 1788,540 1791,554! 1780,563 "
           "1766,570 1763,590 1764,615 1770,640 1777,658 1778,666! 1770,680 1761,688 1757,711 1757,735 1747,747 "
           "1742,764 1733,778 1723,792 1718.6,806.7 1714,825.7 1704,845 1695,854! 1690,852 1675.7,835 1661,811 "
           "1652,783 1648,735 1642,687.6 1630,650 1620,625 1620,595! 1632,574 1643,562!")
BROW = path("1650,572! 1664,567 1680,565 1694,567! 1708,571 1722,578 1732,588! 1728,604! 1712,607 1700,602! 1694,592 "
            "1688,583! 1672,582 1656,581!")
BROW_KNOT = path("1695,578 1705,577 1715,583 1720,592 1718,602 1709,605 1699,601 1694,591")
BROW_F = "1716,594,7 1726,588,8 1738,580,8 1750,572,8 1762,565,7 1774,560,5 1784,556,2"
EYE_N = path("1656,603! 1666,601 1678,604 1690,610 1697,617! 1688,619 1676,617 1664,612")
EYE_SLIT = "1653,600,2 1664,598.5,4.5 1677,601,5 1689,606.5,4.5 1698,613,2"          # the lid line
EYE_LOW = "1650,622,2 1660,628,5 1672,630,5 1684,626,2"                               # crease under the eye
SOCKET = path("1646,586 1668,584 1690,586 1702,600 1700,620 1690,634 1668,640 1648,636 1638,620 1640,600")   # mid tone
EAR_CREASE = "1552,640,4 1564,652,8 1578,668,9 1590,682,5"                            # under the ear lobe
EYE_SPOT = ellipse(1702, 606, 4, 5)
EYE_F = path("1746,590 1758,588 1768,592 1770,603 1762,611 1750,609 1744,599")
EYE_F_SLIT = "1747,597,3 1756,596,7 1765,599,3"
NOSE_SIDE = path("1727,606 1738,614 1745,632 1749,655 1749,678 1739,688 1724,688 1712,683 1715,660 1720,634")
NOSE_BASE = "1708,688,3 1722,692,6 1738,692,6 1752,688,3"
FOLD = "1704,694,2 1698,712,4 1690,730,4.5 1680,748,3"
MOUTH = "1671,768,5 1680,765,8 1692,758,7.5 1706,752,6.5 1722,747,5.5 1736,745.5,4.5 1746,745,2"
MOUTH_CORNER = ellipse(1679, 766, 7, 5)
LIP_SH = "1697,778,3 1704,784,7 1712,791,7 1719,797,3"
JAW_BAND = "1506,767,10 1560,792,13 1623,823,13 1660,842,11 1689,858,6"

# ---------------------------------------------------------------------------------------------- body
BODY = path("1440,750! 1506,767 1623,823 1689,858! 1697,862 1689,923 1697,1100! 1440,1100!")
BODY_FOLD = "1567,858,6 1552,880,10 1537,906,8"


def draw_h6_native(c):
    fill(c, BODY, shader=lin((0, 800), (0, 1000), ["#792e21", "#5a1a12", "#65241a"], [0.3, 0.6, 1.0]))    # (1560,860) (1620,900)/(1660,960) (1640,1020)
    taper(c, BODY_FOLD, color="#4e0c07", a=0.7, blur=5)
    fill(c, HAIR, shader=lin((0, 285), (0, 440), ["#761109", "#73130d", "#6b130c", "#63150c"], [0, 0.29, 0.61, 1.0]))
    #                                                  (1560,300) (1650,330) (1720,380) (1700,440)
    with clip(c, HAIR):
        fill(c, HAIR_DARK, shader=lin((0, 470), (0, 540), ["#390402", "#360606"]), blur=9)               # (1560,470) (1580,540)
    fill(c, SHADOW, shader=lin((0, 520), (0, 780), ["#9a422e", "#8f3527", "#8d3128", "#963c2e"], [0, 0.27, 0.77, 1.0]), blur=3)
    #                                                  (1622,520) (1585,590) (1580,720) (1620,780)
    taper(c, JAW_BAND, color="#70261a", a=0.8, blur=4)
    taper(c, EAR_CREASE, color="#732118", a=0.8, blur=3)
    fill(c, LIT, shader=lin((1625, 0), (1770, 0), ["#cc8b6f", "#d49f85", "#ddad95"]), blur=1.5)          # (1640,640) (1700,520) (1760,540)
    fill(c, NOSE_SIDE, shader=lin((1712, 0), (1750, 0), ["#a75845", "#bb705c"]), a=0.85, blur=3.5)       # (1730,650) (1745,620)
    taper(c, NOSE_BASE, color="#94483a", a=0.8, blur=2.5)
    fill(c, SOCKET, "#c08066", a=0.85, blur=3)                                                           # (1660,600) / (1664,628): the third tone
    taper(c, EYE_LOW, color="#b76c55", a=0.8, blur=2)                                                    # (1664,628)
    fill(c, EYE_N, "#7a362c", blur=1.5)
    taper(c, EYE_SLIT, color="#5e241d", blur=1.2)                                                          # the knot's tone (1710,588)
    fill(c, EYE_SPOT, "#c17f6c", blur=2)                                                                 # (1695,607)
    fill(c, EYE_F, "#c4876f", blur=2.5)                                                                  # (1756,590)
    taper(c, EYE_F_SLIT, color="#743129", a=0.9, blur=2)
    fill(c, BROW, shader=lin((1652, 0), (1725, 0), ["#a05038", "#84392e", "#64241d"]), blur=1.5)
    fill(c, BROW_KNOT, "#521a15", blur=2.0)
    taper(c, BROW_F, color="#7e3a2e", a=0.9, blur=2.0)
    taper(c, FOLD, color="#c08468", a=0.6, blur=2.5)
    taper(c, MOUTH, color="#9a563e", blur=2)
    fill(c, MOUTH_CORNER, "#84402c", a=0.8, blur=3)
    taper(c, LIP_SH, color="#ac6a50", blur=2.5)


def draw_h6_art(c):
    """The head and body in the key frame's (2606) coordinates."""
    with xf(c, -K_TX / K_S, -K_TY / K_S, s=1.0 / K_S):
        draw_h6_native(c)


def draw_h6(c, blur=3.4):
    with layer(c, blur=blur):
        draw_h6_art(c)
