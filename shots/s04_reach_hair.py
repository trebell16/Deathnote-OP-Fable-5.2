"""Shot 4, Light's hair (seen upside down at the lower right): a dark mass with pale green rim-lit blades. Used by s04_reach_fig.py. Groups: UL = blades sticking up at the upper left, TOP = the bundle that runs along the top of the head, MID = the locks and bands of the left middle and the blades that leave the crown (about 1646,620), RIGHT = blades near the face, LOW = the long arcs of the lower half. An entry (spec, dim) is a half-lit strand, sunk towards the mass by dim. Order of drawing: DARK (unlit blades behind the lit ones at the upper left), UL_DARK (dark at the roots), BASE (the dark mass), SHEET (pale where the roots run together), the blades, CHEV, GAPS (dark slivers on top). right; mass #282d23 .. #0f120d; ink #141a11."""
from dn import *
import skia

# dark mass (only where the strands lie close together; the blades at the upper left stand free on the background)
BASE = path("1310,650 1322,575 1365,530 1440,512 1560,500 1700,505! 1760,640 1800,740 1925,760! 1925,1085! 1640,1090! "
            "1560,1072 1500,1050 1440,1024 1395,996 1358,962 1335,925 1322,880 1318,830 1320,770 1312,710")

# blades sticking up at the upper left (tip first)
UL = [
    # far left: two blades side by side (the small spike is the tip of the left one)
    "1281,458,1 1286,470,5 1291,482,7 1294,496,8 1294,520,9 1293,545,10 1291,575,10 1290,605,10 1290,635,9 1291,660,4",
    "1311,434,1 1310,455,5 1307,478,8 1305,500,10 1305,530,10 1304,560,10 1302,590,10 1300,620,9 1299,650,6 1299,668,2",
    "1348,408,1 1350,440,7 1352,475,9 1351,510,10 1346,545,11 1339,578,11 1332,608,9 1327,632,3",          # tall thin one
    "1346,490,1 1340,512,7 1332,540,12 1324,572,15 1317,605,15 1312,638,13 1310,665,5",                 # between the two
    "1399,407,1 1391,424,5 1381,440,7 1371,452,6 1364,460,2",                                # short, leaning left
    "1377,452,2 1373,470,8 1370,500,11 1366,530,12 1359,558,12 1350,585,10 1342,608,7 1336,628,2",         # under it
    "1444,420,1 1441,445,6 1435,470,10 1427,490,12 1417,506,10 1406,515,3",
    # the fan that points up to the right
    "1414,508,3 1432,488,13 1452,465,17 1474,440,18 1494,418,15 1512,400,9 1524,390,2",
    "1450,482,3 1468,465,12 1488,448,17 1510,430,18 1530,415,13 1545,405,3",
    "1559,451,1 1548,460,10 1536,470,16 1524,479,14 1514,484,4",                              # short broad one
    "1569,424,1 1567,430,3 1564,437,1",                                                      # tick above it
    # two long blades lying flat above the top bundle
    "1500,452,4 1530,446,10 1565,443,11 1600,448,11 1633,460,10 1660,472,7 1683,483,2",
    "1516,484,2 1545,478,9 1580,474,11 1615,474,10 1645,480,8 1667,487,3",
]
# the bundle along the top of the head
TOP = [
    "1407,508,3 1440,503,10 1480,499,13 1520,497,13 1560,498,12 1600,501,11 1650,498,10 1700,501,10 1750,503,9 "
    "1790,497,7 1815,490,3",
    "1318,655,4 1330,625,16 1345,598,19 1362,572,19 1382,548,19 1403,532,18 1432,521,17 1470,516,16 1510,515,13 "
    "1540,516,7 1552,517,2",
    "1340,650,4 1352,628,15 1370,602,18 1391,577,18 1413,558,18 1441,544,17 1476,536,16 1510,532,13 1535,532,7 "
    "1548,534,2",
    "1603,513,3 1585,520,12 1562,529,16 1545,536,11 1531,542,3",
    "1610,512,5 1640,510,9 1675,513,9 1710,518,9 1740,522,6 1755,524,2",
]
# broad blades and long bands of the left middle (tip at the right)
MID = [
    # a narrow blade, then the broad lock under it (a dark wedge between them, see GAPS)
    "1433,575,1 1418,582,6 1403,591,10 1385,603,13 1368,620,15 1353,642,15 1340,668,13 1325,698,10 1314,720,4",
    "1538,554,2 1520,559,13 1497,571,26 1465,592,38 1432,622,44 1400,654,42 1374,682,32 1355,706,18 1340,724,5",
    # the long band under the second broad lock, and the thin strand that runs along its upper edge
    "1567,578,1 1561,594,4 1550,612,7 1532,633,10 1498,663,13 1452,693,15 1408,710,16 1365,721,16 1330,724,13 1306,720,5",
    # two bands under its left end, between the dark crescent and the lower bands (they lie in the glare)
    "1300,766,5 1320,763,11 1340,759,13 1370,750,11 1400,738,9 1425,725,6 1445,712,2",
    "1296,790,6 1320,788,16 1350,782,18 1380,772,14 1405,760,8 1425,750,2",
    "1496,652,1 1474,668,3 1446,686,4 1416,700,4 1392,709,3 1376,713,1",
    # the long blade that comes down from the top right, broad at the crown and thinning to a bright tail
    "1712,519,3 1690,527,9 1665,538,13 1642,551,16 1624,564,18 1609,580,19 1595,598,19 1582,615,17 1570,631,14 "
    "1560,646,10 1552,658,8 1538,680,7 1522,703,7 1509,721,7 1494,738,6 1479,753,4 1466,766,1",
    # two bands that leave the crown side by side towards the lower left
    "1645,619,2 1632,627,6 1620,635,8 1600,650,9 1580,668,6 1562,690,4 1548,705,2",
    "1640,630,3 1625,645,7 1610,660,9 1595,676,10 1580,695,11 1568,715,11 1555,740,12 1535,757,16 1515,770,20 "
    "1490,787,20 1462,802,19 1432,813,17 1395,822,12 1365,826,7 1340,828,3",
    # thin half-lit strand that crosses the dark between the broad lock and the long blade
    ("1555,530,1 1550,550,2.5 1543,567,3 1535,587,3 1525,607,3 1508,628,3 1490,647,2.5 1478,660,1", 0.45),
    # the band under it, tip at the right
    "1518,824,2 1500,830,8 1475,836,13 1440,841,17 1400,842,18 1365,841,17 1330,838,14 1300,832,6",
]
RIGHT = [
    "1760,563,2 1735,572,12 1705,585,17 1678,600,17 1655,615,13 1640,627,5",
    "1768,572,2 1750,587,6 1730,606,7 1710,627,7 1695,646,5 1685,660,1",
    "1763,694,1 1757,702,3 1749,711,3.8 1741,719,4.4 1730,727.5,5 1715,736,5.4 1700,743,5.6 1685,749.5,5.8 "
    "1672,754,5.8 1664,756.5,5.6 1660.5,757.5,3",
    ("1656,757,2 1651,758,4.5 1646,759,2", 0.45),
    "1762,773,1 1750,787,6 1733,802,9 1712,815,10 1688,826,10 1662,833,8 1640,838,3",
    "1756,784,1 1746,797,4 1732,810,5 1715,821,5 1700,828,2",                              # thin one under it
    ("1741,615,1 1733,630,3 1724,647,1", 0.4),
    ("1735,677,2 1729,698,7 1722,720,2", 0.6),
]
LOW = [
    # the thin strand that falls from the crown and turns into an arc at the lower left
    "1650,600,2 1640,640,4 1628,668,5 1617,690,5 1603,716,5 1590,740,5 1570,780,5 1547,817,6 1523,847,6 1503,867,6 "
    "1483,880,7 1457,897,10 1430,910,14 1405,917,17 1378,911,18 1350,896,17 1326,876,13 1308,858,6 1300,848,2",
    # the second one, under it
    "1644,794,2 1630,815,5 1615,836,6 1598,856,8 1578,878,10 1553,900,12 1525,918,14 1492,931,16 1455,937,17 "
    "1420,934,16 1395,925,12 1378,916,5 1370,910,1",
    # blades of the lower right, root at the upper right, tip at the lower left
    "1850,752,2 1836,775,5 1818,798,7 1800,820,8 1780,840,11 1756,858,14 1730,873,16 1702,888,16 1675,901,13 "
    "1652,911,9 1638,917,3",
    "1824,800,2 1806,822,5 1788,842,6 1772,857,3",
    "1795,852,1 1786,858,3 1770,870,5.5 1750,884,8 1730,898,10.5 1710,910,11.5 1690,920,11.5 1670,929,11 1650,936,10.5 "
    "1630,941,10 1610,946,8.5 1590,949,7 1570,952,6 1550,954,5.5 1534,954,4.5 1526,955,2",
    # arc A: from the upper right corner round to the bottom
    "1900,812,3 1890,836,6 1874,860,9 1855,883,11 1832,906,12 1808,928,13 1782,946,14 1752,963,15 1720,979,15 "
    "1685,994,14 1650,1007,13 1615,1019,12 1570,1030,10 1520,1036,9 1475,1034,7 1450,1030,3",
    ("1885,850,1 1872,874,3 1856,896,4 1838,916,4 1820,931,1", 0.2),                          # thin strand beside it
    "1707,967,1 1697,978,5 1684,990,7 1668,1000,7 1650,1010,5",                              # sliver under arc A
    # the two arcs that come in from the right edge
    "1924,960,6 1895,966,10 1861,974,13 1830,984,15 1798,995,16 1765,1006,16 1736,1015,16 1700,1026,15 1660,1036,14 "
    "1620,1044,13 1570,1047,12 1525,1045,9 1500,1042,3",
    "1924,977,6 1890,985,11 1850,996,14 1810,1010,16 1770,1024,18 1730,1037,18 1690,1049,18 1650,1058,17 "
    "1610,1064,16 1570,1064,14 1530,1058,11 1495,1050,6 1480,1046,2",
    "1765,1068,2 1740,1070,4 1715,1071,4 1695,1072,2",                                       # hairline at the bottom
    # the kinked strand that hangs in from the right edge
    "1924,840,16 1908,856,13 1894,876,9 1884,898,6 1876,918,5 1866,936,5 1850,950,5 1830,962,5 1812,972,4 1802,977,2",
    # the broad outer band along the lower left edge of the hair
    "1296,850,3 1298,880,10 1305,905,14 1318,935,15 1335,960,16 1355,978,18 1380,1002,20 1405,1018,23 1440,1032,27 "
    "1475,1041,26 1505,1046,14 "
    "1520,1048,3",
]
# small chevron-shaped tip left of the far eye
CHEV = path("1690,568! 1706,547! 1722,566! 1716,566! 1706,555! 1696,568!")
# the left middle is one pale mass where the broad blades run together
SHEET = path("1290,650 1298,618 1320,606 1350,612 1380,630 1395,655 1390,690 1368,716 1335,734 1300,740 1290,722")
UL_DARK = path("1298,650! 1300,600 1308,565 1322,540 1342,524 1362,516 1384,516 1404,510! 1396,545 1378,585 "
               "1352,625 1330,655!")
# dark slivers painted over the pale mass: the gaps between blades that lie edge to edge
GAPS = [
    "1309,622,1 1305,642,3 1302,665,1",                              # between the two far-left blades and the next
    "1337,595,1 1325,622,4 1316,642,4 1315,658,1",
    "1352,602,1 1340,630,3 1336,652,1",
    "1390,575,3 1375,597,4 1357,610,1",
    "1414,620,1 1408,635,4 1402,650,4 1397,662,1",                   # short sliver inside the broad lock
    "1423,587,2 1403,603,6 1383,627,7 1367,650,6 1357,670,5 1353,690,4",   # wedge between the narrow blade and the lock
    "1362,663,1 1355,685,5 1352,705,6 1356,722,5 1364,722,3 1368,710,1",   # hooked notch at the roots
    "1297,724,3 1302,744,8 1322,752,8 1348,748,6 1376,738,4 1396,730,3 1412,722,1",   # crescent under the long band
    "1340,767,1 1365,759,2 1385,750,2 1400,742,1",
    "1378,828,1 1405,831,3 1440,830,4 1475,825,3 1497,821,1",       # between the two lower bands
]
# dark blades that stand free beside the pale ones at the upper left (the unlit hair behind each lit blade)
DARK = [
    "1320,395,1 1326,417,5 1334,437,7 1340,455,7 1345,475,5 1347,490,2",      # left of the tall thin blade
    "1365,455,3 1375,440,6 1385,425,7 1395,412,6 1405,400,4 1420,385,1",      # above the short leaning blade
    "1379,452,2 1395,430,5 1415,410,1",                                       # under it
    "1379,452,2 1378,480,5 1376,510,5 1372,540,2",                            # right of the blade under it
    "1440,395,1 1439,430,4 1430,462,6 1417,487,6 1407,505,3",                 # left of the blade at x 1440
    "1312,455,2 1315,490,7 1314,530,9 1310,570,7 1306,610,2",                 # wedge right of the far-left pair
    "1348,516,1 1343,540,3 1336,565,3 1328,590,3 1322,610,1",
    "1362,450,1 1363,475,8 1362,500,9 1359,525,8 1353,548,4 1348,562,1",      # between the two tall blades
]


def _col(x, y):
    """strand colour by position: lit pale green at the upper left, dimmer and greyer towards the lower right"""
    t = clamp(((x - 1300) * 0.55 + (y - 420) * 0.8) / 850.0)
    return mix(LIT, LOWC, t) if t > 0.45 else mix(LIT, MIDC, t / 0.45)


LIT, MIDC, LOWC = "#98a892", "#899c8f", "#66756c"
INK = "#141a11"                                       # the unlit hair and the line round each blade
SOFT = 1.0


def strand(c, spec, dim=0.0):
    """one lit blade; dim 0..1 sinks it towards the dark mass (the thin half-lit strands)"""
    P, C, E = pts(spec)
    # dark contour: the blades keep a dark edge where they overlap or leave the mass
    c.drawPath(taper_path((P, C, E)), paint(INK, 0.6 * (1.0 - dim), style="stroke", w=2.2, blur=SOFT))
    cs = [mix(_col(*q), "#2c302a", dim) for q in (P[0], P[len(P) // 2], P[-1])]
    c.drawPath(taper_path((P, C, E)), paint(shader=lin(tuple(P[0]), tuple(P[-1]), cs), blur=SOFT))


def hair(c):
    for spec in DARK:
        taper(c, spec, color=INK, a=0.85, blur=1.3)
    fill(c, UL_DARK, INK, a=0.9, blur=2.5)
    fill(c, BASE, shader=lin((1350, 500), (1800, 1000), ["#282d23", "#20241d", "#0f120d"]), blur=2.5)
    fill(c, SHEET, MIDC, blur=1.5)
    for grp in (UL, LOW, MID, TOP, RIGHT):
        for item in grp:
            if isinstance(item, str):
                strand(c, item)
            else:
                strand(c, item[0], item[1])
    fill(c, CHEV, MIDC, blur=SOFT)
    for spec in GAPS:
        taper(c, spec, color="#1d211b", a=0.9, blur=SOFT)
