"""Shot 23, I: the dark armoured head with the glowing red eye (between the white-furred one and the beast skull, A near-black mask of stacked angular plates (thin pale plate edges, two dim sheens, four dull olive rivets down its left edge), a soft pink-red glow in a squarish visor slot, a dark bar under it, a maroon mouth with eight leaf-shaped fangs, a pale spike hanging in from above, and a fan of dim grey fur to the right cut by thin dark spikes. -281.6, +315.8). The dark spikes in the fur are a seeded procedure inside typed zones (directions fan out from one typed point); everything else is typed. Placement: flat layer, PURE PAN SHIFT. The pass-3 drawing (s23_shinigami_g.py draw_I) was placed with the whole-frame zoom of s23_shinigami_cam.py, which put the eye 35 px too low at 2912 and 26 px at 2920 (early entry)."""
import math

from dn import *
import skia

KEY = 2956
BBOX = (390, -30, 630, 900)

BASE = path("395,-25 1015,-25 1015,865 395,865")
# pass 8: the low edge is ragged (it was a straight line at y 862 and showed as a grey bar at the top of 2894..2899)
FUR_ZONE = path("640,330 690,270 730,262 760,320 790,400 840,440 900,500 990,640 1000,760 975,812! 940,790 905,842! "
                "868,806 830,852! 792,812 752,856! 716,818 678,850! 646,806 600,770 660,700 700,668 722,612 713,515 "
                "709,470 712,440 700,400 660,360")
FUR_O = (650, 470)                     # the spikes fan out from here
FUR_BANDS = [   # broad soft strands, back to front
    "655,340,4 700,300,14 750,262,16 800,236,6", "668,372,4 720,345,14 775,325,14 825,318,5",
    "690,402,4 745,395,13 800,392,13 850,400,5", "700,432,4 760,440,14 820,456,14 870,480,5",
    "712,462,4 765,488,14 820,520,14 868,560,5", "714,500,4 760,540,14 808,585,14 850,640,5",
    "716,540,4 750,590,14 790,645,14 830,705,5", "720,580,4 742,640,13 770,700,13 800,765,5",
    "712,640,4 722,690,12 740,740,12 760,800,5", "690,690,4 692,730,11 700,775,11 712,830,4",
    "660,715,3 656,755,10 660,800,10 668,845,4", "850,470,4 890,520,12 930,590,12 960,670,4",
    "860,600,4 890,660,12 915,730,12 930,800,4",
    "676,356,3 716,348,9 752,352,9 790,366,3", "730,470,3 775,476,10 815,492,10 850,520,3",
    "690,600,3 705,650,10 725,700,10 745,750,3", "760,560,3 800,610,10 835,668,10 860,730,3",
]
UP_BANDS = ["470,150,3 500,190,12 520,230,12 530,262,3", "560,150,3 590,200,12 615,250,12 640,300,3",
            "610,150,3 650,190,10 690,222,10 720,236,3", "420,170,3 440,220,10 452,262,10 458,292,3"]
# the pale olive spike hanging in from above (outline read on the z0.92 side view of 2956; 700,60 / 640,60 / 660,110)
HORN = path("602,-20 748,-20 765,43 748,87 743,130 741,174 738,201! 710,185 678,163 629,120 607,65")

MASK = path("462,298 502,260 545,266 580,280 618,327 660,360 700,400 712,440 709,470 713,515 720,565 722,612 "
            "718,658 680,654 620,642 537,625 492,618 490,584 494,503 487,437 490,399 475,350")
TOP_QUAD = "501,262 537,280 523,308 466,298"
SLAT_LIT = "497,434 580,430 647,427 709,437 704,470 666,463 594,468 523,475 500,470"
EDGES = ["492,403 537,387 604,380 670,380 700,400", "497,434 580,430 647,427 709,437", "523,475 594,468 666,463 704,470",
         "542,513 594,506 675,501 709,513", "490,399 487,437 494,503 490,584 492,618", "544,418 575,394",
         "644,477 666,503", "463,296 501,262 537,280"]
SHEENS = [(585, 358, 21, 12, "#2f3034"), (611, 446, 26, 13, "#363e3f")]        # 585,358 / 610,446
RIVETS = [(482, 363), (508, 444), (516, 525), (513, 596)]
SIDE_PLATE = "685,537 713,541 718,565 690,560"
BAR = "537,622 618,641 715,656 722,668 700,668 620,655 537,634"
LEFT_BAR = "404,560 485,580 487,592 402,574"
LEFT_SLATS = ["413,646 409,693", "442,622 447,717", "466,613 470,693", "485,618 494,684"]
EYE = (601, 572)
GLOW_ZONE = "470,516 542,514 594,507 675,502 716,514 770,560 770,720 470,720"     # below the slat edge E4
MOUTH = path("523,645 560,640 620,650 680,662 700,672 695,690 668,702 640,690 613,692 580,688 555,676 541,672 "
             "525,680 518,665")
FANGS = [   # (points, colour): leaf shapes, tips down-left; the first two are in the shade
    ("521,700 530,678 541,671 540,688 530,703 523,706!", "#50504b"),
    ("546,683 555,675 559,690 553,705 548,708!", "#50504b"),
    ("566,693 576,685 580,693 576,710 568,728 558,740 553,743! 555,725 560,708", "#a5a495"),
    ("581,696 589,693 590,703 586,714 581,713!", "#8f8e80"),
    ("595,700 613,691 618,696 613,713 603,730 594,741 591,743! 593,725 594,710", "#a5a495"),
    ("623,700 640,688 645,700 644,718 636,738 629,751 625,753! 623,735 621,715", "#a5a495"),
    ("651,710 666,700 669,708 665,725 655,743 648,753 645,754! 647,735 649,720", "#a5a495"),
    ("505,792 512,765 522,745 530,734! 531,748 526,772 518,795", "#a5a495"),      # lower fang, tip up (read at 2932)
]


def _spikes(c, seed, n, a0, a1, r0, r1, colr="#0b0a0b"):
    """thin dark spikes fanning out from FUR_O between two typed angles (degrees, 0 = right, 90 = down)"""
    rg = rng_for("s23", seed)
    ox, oy = FUR_O
    for _ in range(n):
        th = math.radians(a0 + (a1 - a0) * rg.random())
        r = r0 + (r1 - r0) * rg.random()
        L = 45 + 60 * rg.random()
        dv = th + math.radians((rg.random() - 0.5) * 14)
        x0, y0 = ox + math.cos(th) * r, oy + math.sin(th) * r
        x1, y1 = x0 + math.cos(dv) * L, y0 + math.sin(dv) * L
        w = 2.5 + 3.5 * rg.random()
        taper(c, "%.1f,%.1f,%.1f %.1f,%.1f,%.1f %.1f,%.1f,0.4" % (x0, y0, w * 0.5, (x0 + x1) / 2, (y0 + y1) / 2, w, x1, y1),
              color=colr, a=0.85, blur=0.8)


def draw_I(c):
    with layer(c, blur=1.3):
        fill(c, BASE, "#0b0b0c", blur=10)
        # ---- fur: dim grey fan (700,440 / 760,520 / 740,600), darker gaps (715,470)
        fill(c, FUR_ZONE, "#2b2a2c", blur=12)
        with clip(c, FUR_ZONE):
            fill(c, "740,520 880,560 960,700 940,850 760,850 700,700", "#3d3c3a", blur=22)     # lighter low fan (2950: 900,620)
            for b in FUR_BANDS:
                taper(c, b, color="#4a4947", a=0.8, blur=3)
            _spikes(c, "I7a", 34, -55, 8, 70, 300)
            _spikes(c, "I7b", 60, 8, 96, 80, 330)
        for b in UP_BANDS:                                     # faint fur above the mask (450,300 / 650,250)
            taper(c, b, color="#18171a", a=0.9, blur=5)
        fill(c, HORN, shader=lin((615, 60), (745, 60), ["#403f2b", "#484c30", "#747551", "#7c7d58"], [0, 0.4, 0.75, 1.0]),
             blur=1.5)
        with clip(c, HORN):
            fill(c, "700,150 745,120 745,205 720,200", "#2d2517", a=0.8, blur=10)      # the tip falls into shade (735,100)
        # ---- mask: near-black plates (560,400), dim edges and sheens
        fill(c, MASK, "#101116", blur=1.5)
        with clip(c, MASK):
            fill(c, SLAT_LIT, "#16181d", blur=2)
            fill(c, TOP_QUAD, "#1c1e24", blur=1.5)
            for x, y, rx, ry, colr in SHEENS:
                fill(c, ellipse(x, y, rx, ry, -4), colr, blur=5)
            fill(c, SIDE_PLATE, "#2a2c32", blur=1.2)
        for e in EDGES:
            stroke(c, path(e, closed=False), "#34363e", 2.0, a=0.75, blur=0.7)
        fill(c, LEFT_BAR, "#333237", blur=1.5)                 # 440,575
        for s in LEFT_SLATS:
            stroke(c, path(s, closed=False), "#26262b", 2.6, blur=0.8)
        for x, y in RIVETS:                                    # dull olive rings (489,363), dark centres (482,363)
            fill(c, circle(x, y, 11), "#2c2e12", blur=1.2)
            fill(c, circle(x, y, 6), "#181b09", blur=1.0)
        # ---- mouth (620,660 / 560,665) and the bar under the visor
        fill(c, MOUTH, shader=lin((525, 660), (690, 680), ["#221115", "#431c28", "#53202f", "#2b1e26"],
                                  [0, 0.4, 0.7, 1.0]), blur=2.5)
        fill(c, BAR, "#1e1f25", blur=1.2)
        for pts, colr in FANGS:
            fp = path(pts)
            fill(c, fp, colr, blur=0.8)
            with clip(c, fp):
                with xf(c, 5, -2):
                    fill(c, fp, "#6d6d66", a=0.55, blur=3)     # shaded right side of each fang (573,715)
    # ---- the glow: squarish slot, red body (640,590 / 600,625), hot core (601,572 / 570,560)
    # the slat above the slot (edge E4) hides the glow: without this the halo entered the frame 2 frames early
    ex, ey = EYE
    with clip(c, path(GLOW_ZONE)):
        fill(c, rect(542, 534, 112, 100, 28), "#a40a34", a=0.75, blur=11)
        fill(c, circle(ex - 4, ey + 6, 62), "#ba113c", a=0.25, blur=24)
        fill(c, circle(ex - 4, ey + 2, 33), "#e23860", blur=12)
        fill(c, ellipse(ex + 26, ey + 28, 30, 16, 12), "#c84a72", a=0.35, blur=10)
        fill(c, circle(ex, ey, 18), "#f87a9c", blur=8)
