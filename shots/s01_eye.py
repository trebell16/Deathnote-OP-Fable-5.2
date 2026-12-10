"""Shot 1 (frames 0..113): black, fade in on a monochrome close-up of Light's eye under dark hair; the eye snaps open (red iris) and holds. Locked-off framing. 104 (open, pose D) and 110 (final pose E)."""
import math

from dn import *
import numpy as np
import skia

from .s01_eye_hair import draw_hair, draw_lid, draw_front
from .s01_eye_lid import draw_eye, pose
from .s01_eye_under import draw_under


SKIN = "#a6a4a5"
INK = "#231f20"

FADE = {54: 0.008, 55: 0.016, 56: 0.019, 57: 0.029, 58: 0.059, 59: 0.086, 60: 0.113, 61: 0.143, 62: 0.160,
        63: 0.220, 64: 0.270, 65: 0.303, 66: 0.393, 67: 0.438, 68: 0.510, 69: 0.548, 70: 0.571, 71: 0.587,
        72: 0.598, 73: 0.621, 74: 0.668, 75: 0.686, 76: 0.735, 77: 0.766, 78: 0.814, 79: 0.848, 80: 0.879,
        81: 0.890, 82: 0.908, 83: 0.939, 84: 0.977, 85: 0.999}


def fade_k(f):
    if f < 54:
        return 0.0
    if f >= 85:
        return 1.0
    i = int(math.floor(f))
    t = f - i
    return FADE[i] + (FADE.get(i + 1, 1.0) - FADE[i]) * t


# ---------------------------------------------------------------------------------------- face (static)
# dark band across the top left (brow shadow); its lower edge is the top of the lit skin
BAND = path("0,0! 837,0! 814,18 787,34 751,54.5 714,72.5 678,88.5 642,102 605,113.5 569,122 533,129.5 "
            "496,138.5 471,148 451,161 438,182 427,204 421,223 418,238! 440,392! 445,640! 0,640!")
# when the eye opens this edge of the lit skin moves about 8 px to the right
CORNER_PATCH = path("451,161 438,182 427,204 421,223 418,238! 424,240! 428,223 435,204 444,182 455,161!")
# shaded side of the nose
NOSE_DARK = path("1129,488! 1169,451 1216,398 1258,359 1300,322 1337,298 1374,281 1406,274 1448,275 1490,285 "
                 "1537,301 1585,317 1627,333 1658,346 1672,356 1677,370 1678,388 1675,430 1673,467 1673,514 "
                 "1675,546 1682,577 1689,604 1690,630 1687,651 1680,683 1664,714 1643,740 1627,754! "
                 "1616,738 1600,719 1580,693 1561,676! 1543,673 1511,669.5 1458,661.5 1406,652.5 1353,646 "
                 "1311,640.5 1290,639.5 1269,641.5 1237,645 1219,651 1213,662 1216,675 1227,688 1240,698 1250,702! "
                 "1190,720! 1120,640!")
STRIP = path("1213,662 1219,651 1237,645 1269,641.5 1290,639.5 1311,640.5 1353,646 1406,652.5 1458,661.5 "
             "1511,669.5 1543,673 1561,676! 1580,693 1600,719 1616,738 1627,754! 1595,743 1564,732.5 1511,722 "
             "1458,714 1406,709 1353,704.5 1311,702 1264,701 1240,698 1227,688 1216,675")
NOSTRIL = path("1535,340! 1529,362 1527,388 1530,414 1543,451 1564,493 1585,530! 1572,488 1553,451 1545,425 "
               "1550,393 1543,362")
SPINDLE = path("1699,396! 1690,408 1684,421 1682,457 1684,503 1688,539 1691,555! 1698,521 1703,484 1705,448 1703,421")
BLACK_R = path("1920,238! 1912,246 1903,280 1896,303 1884,330 1866,343.5 1844,352 1821,371 1803,389 1784,407 "
               "1766,421 1748,437 1730,452.5 1714,466 1709,478 1705,494 1700,521 1694,548 1689,571 1691,603 "
               "1690,630 1687,648 1680,675 1669,703 1653,730 1637,748 1627,756! 1595,745 1564,734.5 1511,724 "
               "1458,716 1406,711 1353,706.5 1311,704 1264,703 1240,701! 1200,725! 1200,1080! 1920,1080!")
# far eyebrow, top right (out of focus)
BROW_BAND = path("1599,0! 1611,25 1623,47 1646,82 1664,112 1682,138 1699,165 1723,188 1746,209 1776,229 1805,247 "
                 "1829,265 1852,282 1867,294! 1858,270 1846,246 1836,218! 1858,226 1876,238 1890,252 1898,265! "
                 "1890,238 1876,214 1858,196 1835,178 1811,160 1788,140 1764,118 1741,95 1717,68 1694,42 1670,14 1660,0!")
BROW_L1 = "1645,0,9 1670,32,9 1693,59,9 1717,85,8.5 1741,112,8.5 1764,135,8 1788,156,8 1811,176,8 1835,194,7.5 1858,212,7 1876,229,6 1890,250,4.5 1898,265,1"
BROW_L2 = "1746,207,1 1760,216,4 1776,226.5,5 1805,244,5 1829,259,5 1852,276.5,4.5 1868,292.5,1"
BROW_LEAF = path("1749,265! 1776,267.5 1805,276.5 1826,287 1833,295.5! 1818,288 1793,281 1770,273.5")
BROW_WEDGE = path("1790,262! 1820,272 1850,284 1868,296! 1888,312 1896,303! 1884,330 1866,343.5 1850,349! 1838,322 1818,292")
BROW_HAIR = "1778,389,0.5 1798,375.5,4 1821,365.5,5 1841,359.5,4 1858,355,0.5"
CORNER_TR = path("1829,0! 1852,17.5 1882,50 1905,82.5 1920,100! 1920,0!")


def face(c):
    c.drawPaint(paint(SKIN))
    c.drawPaint(paint(shader=rad((800, 450), 460, ["#cecacc", "#cac7c8", "#b9b6b7", "#a8a6a7", "#a6a4a500"],
                                 [0, 0.17, 0.38, 0.7, 1.0])))
    c.drawPaint(paint(shader=lin((430, 0), (700, 0), ["#00000008", "#00000000"])))
    c.drawPaint(paint(shader=rad((852, 548), 115, ["#d3ced2aa", "#d3ced255", "#d3ced200"], [0, 0.55, 1.0])))
    c.drawPaint(paint(shader=lin((1500, 300), (1920, 0), ["#b6b4b500", "#b6b4b5"])))
    fill(c, BAND, shader=lin((420, 200), (840, 0), ["#5c5756", "#615c5b", "#6b6665"]))
    fill(c, NOSE_DARK, shader=lin((1200, 600), (1650, 420), ["#5d5655", "#554e4d", "#514c4b"]))
    fill(c, STRIP, shader=lin((1215, 670), (1620, 740), ["#a3a1a2", "#989396", "#918e90"]))
    fill(c, NOSTRIL, "#2c2728", blur=2.2)
    fill(c, CORNER_TR, "#757071", blur=3)
    fill(c, BROW_BAND, "#6a6566", blur=2.5)
    fill(c, BROW_WEDGE, "#757172", blur=2.5)
    fill(c, BROW_LEAF, "#77737a", blur=2)
    taper(c, BROW_L1, color="#2d2829", blur=2.2)
    taper(c, BROW_L2, color="#35302f", blur=1.8)
    fill(c, BLACK_R, "#020202", blur=1.6)
    fill(c, SPINDLE, "#565455", blur=1.2)
    taper(c, BROW_HAIR, color="#1d1a1b", blur=1.0)


# ---------------------------------------------------------------------------------------- frame
_STATIC = {}


def _static(ctx):
    """face + hair never change: draw them once per output size (pixel for pixel, no resampling)"""
    key = (ctx.w, ctx.h)
    if key not in _STATIC:
        surf = new_surface(ctx.w, ctx.h)
        cv = surf.getCanvas()
        cv.scale(ctx.w / 1920.0, ctx.h / 1080.0)
        face(cv)
        draw_hair(cv)
        _STATIC[key] = surf.makeImageSnapshot()
    return _STATIC[key]


def draw(c, f, ctx):
    k = fade_k(f)
    if k <= 0.0:
        c.drawPaint(paint("#000"))
        return
    c.drawImageRect(_static(ctx), skia.Rect.MakeWH(ctx.w, ctx.h), skia.Rect.MakeWH(1920, 1080),
                    skia.SamplingOptions(skia.FilterMode.kNearest), skia.Paint())
    opn = ramp(f, 92.5, 95.0)
    if opn > 0.0:
        fill(c, CORNER_PATCH, "#5c5756", a=opn)
    draw_under(c, float(pose(f)["UE"]))
    draw_lid(c)
    draw_eye(c, f)
    draw_front(c)
    if k < 1.0:
        c.drawPaint(paint("#000", a=1.0 - k))
