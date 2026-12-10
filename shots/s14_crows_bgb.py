"""pixels of frame 2066. The wall is static art; each crow is a separate soft silhouette (see s14_crows.py)."""
from dn import *
import skia

# soft tone blobs: (point string, colour, blur sigma, alpha)
WALL_B = [
    # pale wall on the left: darker left edge, bottom haze, two pale teal stains
    ("-40,300 120,330 190,480 180,700 100,860 -40,900", "#778074", 45, 0.95),
    ("-40,900 300,880 700,930 760,1120 -40,1120", "#8a8e92", 45, 0.8),
    ("400,200 500,190 530,330 510,480 430,500 390,360", "#a8bcae", 30, 0.5),
    ("660,60 780,50 810,110 740,145 670,125", "#9db0a6", 22, 0.5),
    # grey-teal cloud above the hood with a darker blotch in it
    ("1000,-40 1420,-40 1400,120 1330,230 1220,260 1080,220 1000,120", "#87927c", 40, 0.8),
    ("1005,30 1060,20 1100,70 1125,140 1120,195 1080,200 1050,150 1010,100", "#465c54", 18, 0.8),
    # the storm on the right: dark teal ground, big navy cloud, a second navy cloud below, dark corners
    ("1420,-40 1960,-40 1960,1120 1620,1120 1520,900 1400,700 1340,480 1360,260", "#27343c", 55, 0.9),
    ("1340,200 1420,140 1560,110 1700,150 1790,250 1800,380 1760,500 1680,560 1580,540 1480,470 1400,400 1345,300",
     "#141a36", 30, 0.95),
    ("1480,620 1560,590 1650,640 1670,760 1620,850 1540,830 1490,740", "#161d38", 26, 0.9),
    ("1420,-40 1960,-40 1960,200 1860,150 1700,110 1560,90 1460,60", "#151c1c", 35, 0.9),
    ("1700,800 1800,780 1960,800 1960,1120 1720,1120", "#161c2a", 35, 0.9),
    ("1780,180 1960,160 1960,460 1880,440 1820,340", "#42504f", 35, 0.7),
    # pale wisps of cloud: between the navy clouds, across the lower right, by the shoulder
    ("1500,598 1510,596 1516,620 1512,648 1503,650 1498,625", "#a9b2b0", 6, 0.22),
    ("1540,500 1640,520 1740,500 1800,540 1760,600 1660,590 1560,570", "#8a9694", 18, 0.3),
    ("1320,600 1380,590 1420,680 1440,800 1450,950 1400,1000 1340,900 1320,740", "#8a9296", 30, 0.6),
    ("150,180 420,150 520,260 500,420 330,470 170,400", "#a6a99b", 45, 0.7),
    ("760,-40 1000,-40 1010,120 940,200 820,190 750,90", "#a4aa94", 40, 0.7),
    ("560,900 800,890 860,960 840,1120 540,1120", "#898f7e", 40, 0.6),
    ("1400,700 1500,680 1560,760 1540,860 1440,880 1390,800", "#7c837d", 30, 0.7),
    ("-40,600 160,590 230,660 200,760 60,790 -40,770", "#596966", 35, 0.75),
    ("230,850 420,840 600,900 640,980 420,990 240,950", "#81867d", 30, 0.75),
    ("520,480 800,460 900,620 860,780 620,800 500,660", "#a4af9f", 50, 0.6),
    # grey stains on the pale wall
    ("433,280 455,272 468,295 462,322 440,326 432,302", "#8f968a", 6, 0.6),
    ("458,436 480,432 492,446 482,458 462,456", "#8f968a", 6, 0.55),
    ("200,452 218,448 226,466 218,484 202,480", "#8f968a", 6, 0.5),
]


def wall(c):
    """the wall of setup B (static): pale grey-green on the left, a navy storm of cloud on the right"""
    c.drawPaint(paint(shader=rad((560, 500), 1350, ["#c6c9b9", "#a8ab9d", "#8f978a", "#4e5856", "#262e36"],
                                 [0, 0.24, 0.56, 0.8, 1.0])))
    for spec, colr, b, a in WALL_B:
        fill(c, spec, colr, a=a, blur=b)
    c.drawPaint(paint(shader=noise(0.0032, 0.0045, 5, 12.0, gain=1.0), blend="overlay", a=0.7))
    # the storm on the right is torn cloud: stronger, finer turbulence inside a soft-edged zone
    fill(c, "1280,-40 1960,-40 1960,1120 1500,1120 1380,800 1300,400", a=0.55, blend="overlay", blur=60,
         shader=noise(0.006, 0.008, 5, 7.0, gain=1.5))
    c.drawPaint(paint(shader=noise(0.011, 0.014, 3, 31.0, gain=0.9), blend="soft", a=0.45))
    c.drawPaint(paint(shader=noise(0.04, 0.0018, 2, 9.0, gain=0.9), blend="soft", a=0.08))
    c.drawPaint(paint(shader=noise(0.09, 0.09, 2, 41.0, gain=0.9), blend="soft", a=0.1))
    # a hanging crack near the left edge, speckles below it
    taper(c, "76,467,0.5 75,540,2 76.5,620,2.2 76,700,1.6 77,733,0.5", color="#6f776c", a=0.7, blur=1.2)
    for i in range(46):
        x = 160 + 150 * rnd("s14spb", i, 0)
        y = 550 + 240 * rnd("s14spb", i, 1)
        r = 1.2 + 3.0 * rnd("s14spb", i, 2) ** 2
        fill(c, ellipse(x, y, r * 1.3, r), "#7d8478", a=0.2 + 0.35 * rnd("s14spb", i, 3), blur=1.3)


# crows: same record layout as flock A (see s14_crows_bga.py)
CROWS_B = [
    dict(name="b2",   # wing blade entering from the left edge, a thinner one under it
         pts="-10,275 0,279 50,304 92,350 121,408 137.5,467! 117,442 83,392 42,358 0,350 -10,348",
         c=(60, 370), col="#1e2418", blur=10, a=0.95,
         tints=[("-10,380 0,383 30,400 55,440 70,490 50,470 25,440 0,425 -10,422", "#222820", 6, 0.9)]),
    dict(name="b1",   # tail of a crow leaving the top edge
         pts="233,-20! 256,44 267,72 300,61 328,50 300,22 289,-20!",
         c=(280, 20), col="#272d20", blur=8, a=0.95, tints=[]),
    dict(name="b3",   # crow at the top centre: beak to the left, olive head and breast, dark wing like a hat
         pts="568,354! 583,340 600,317 617,304 646,296 658,292 640,268 625,250! 667,246 704,233 708,208! 750,196 "
             "800,200 850,217 892,250 925,292 950,325 958,358 950,400! 900,400 833,392 767,383 708,375 667,358 "
             "617,350 590,358",
         c=(770, 310), grad=((600, 350), (900, 230), ["#727f30", "#414a25", "#232919", "#1e2418"]), blur=7, a=0.96,
         tints=[("826,300 870,296 908,318 900,342 860,336 830,322", "#8a9aa0", 9, 0.22)]),
    dict(name="b4",   # big dark crow at the lower left: beak left, domed wing, tail down to the right
         pts="171,662.5! 200,650 242,646 283,650 292,633 333,632 375,642 392,650 408,617 425,602 458,604 500,633 "
             "542,675 575,725 587.5,783 583,842 608,867 642,900 675,933 687.5,946! 642,933 583,908 550,900 533,942! "
             "515,900 500,883 450,858 400,850 350,867 308,883 267,875! 258,833 275,783 283,750 258,725 225,700 "
             "196,679",
         c=(430, 770), col="#1f251b", blur=5, a=0.97, zone=((420, 720), (440, 860)), zblur=8,
         tints=[("240,860 400,845 560,880 640,960 420,960 250,920", "#aab0b0", 26, 0.22)]),
    dict(name="b5g",  # yellow-green glow of the crow behind the hood
         pts="1160,360 1230,350 1290,400 1310,480 1300,560 1260,620 1210,640 1180,600 1170,500",
         c=(1235, 480), col="#596524", blur=24, a=0.8, tints=[]),
    dict(name="b5",   # that crow's dark spread wings (an M with a notch), coming out from behind the hood
         pts="1050,264 1105,250 1159,259 1214,282 1259,305 1300,318! 1341,300 1386,277 1409,273! 1395,309 1377,364 "
             "1359,418 1332,473 1300,450 1270,430 1230,410 1190,400 1150,405 1120,420 1090,440 1050,460",
         c=(1235, 350), grad=((1150, 270), (1280, 460), ["#22260f", "#2a2e16", "#444a1c"]), blur=9, a=0.93,
         tints=[("1209,340 1232,336 1255,348 1250,364 1225,366 1210,356", "#8fa0a0", 6, 0.2)]),
]
from .s14_crows_bga import prep_crows      # noqa: E402
prep_crows(CROWS_B)


def draw_bg_b(c):
    """the whole setup as a still (wall + every crow in its key place)"""
    from .s14_crows_bga import draw_crow
    wall(c)
    for cr in CROWS_B:
        draw_crow(c, cr)
