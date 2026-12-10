"""Shot 8, part: the paper and sky (pale cloud, lilac shadows upper left), the parallel light beams that cross the whole painting, and the painterly finish (marbling, canvas grain)."""
import math

from dn import *
import numpy as np
import skia

from .s08_adam_base import *

BEAM_DEG = 32.5                   # all light beams run at this slope (down to the right)


def _cloud_strokes(c, seed, n, box, ang, length, width, colors, alpha, blur):
    """Soft cloud folds: wide, short, blurred strokes with a common drift direction."""
    rg = rng_for("s08cloud", seed)
    x0, y0, x1, y1 = box
    for i in range(n):
        x, y = rg.uniform(x0, x1), rg.uniform(y0, y1)
        a = math.radians(ang + rg.uniform(-16, 16))
        ll = rg.uniform(*length)
        bend = rg.uniform(-0.25, 0.25) * ll
        dx, dy = math.cos(a), math.sin(a)
        p0 = (x - dx * ll * 0.5, y - dy * ll * 0.5)
        p1 = (x - dy * bend, y + dx * bend)
        p2 = (x + dx * ll * 0.5, y + dy * ll * 0.5)
        w = rg.uniform(*width)
        c.drawPath(stroke_path(np.array([p0, p1, p2]), w, 0.1, 0.1, rg.uniform(0.3, 0.7)),
                   paint(colors[rg.randint(len(colors))], rg.uniform(*alpha), None, None, blur))


def paper(c):
    """Paper, cloud masses and their folds (everything behind the fans and the figures)."""
    c.drawPaint(paint(PAPER))
    F4 = dict(F=454)
    # big soft masses: dark blue-grey corner, lilac band along the top, lilac shadows down the left side
    wash(c, "-60,-60 380,-60 330,30 240,90 150,130 80,190 20,270 -60,330", "#6f6d8c", a=0.72, blur=55, **F4)
    wash(c, "-60,-60 200,-60 150,40 60,110 -60,170", "#4d4b66", a=0.8, blur=40, **F4)
    wash(c, "330,-60 860,-60 800,20 700,60 560,90 440,100 360,70", "#b3aecb", a=0.75, blur=40, **F4)
    wash(c, "-60,300 60,320 150,400 170,480 120,560 30,610 -60,620", "#b6bbd6", a=0.75, blur=38, **F4)
    wash(c, "140,330 260,350 330,430 300,500 200,520 130,450", "#d3d0e2", a=0.5, blur=35, **F4)
    wash(c, "520,150 700,170 780,230 700,270 560,240", "#cfcadd", a=0.45, blur=30, **F4)
    wash(c, "640,340 800,330 880,400 820,470 700,470 620,410", "#d6cfe0", a=0.45, blur=30, **F4)
    wash(c, "-60,-60 90,-60 60,20 20,70 -60,100", "#2c2c3a", a=0.6, blur=22, **F4)
    wash(c, "-60,360 60,380 140,440 150,520 60,560 -60,560", "#9a9cb8", a=0.28, blur=30, **F4)
    wash(c, "190,390 280,400 310,450 260,480 200,460", "#c2bfdc", a=0.5, blur=22, **F4)
    # the bright heart of the cloud, the warm pinkish paper round the hands and under the lower fan
    wash(c, "170,140 420,110 600,200 640,330 520,460 320,480 190,380 140,250", "#f6f3f5", a=0.8, blur=55, **F4)
    wash(c, "560,430 800,470 930,560 900,700 760,760 600,700 520,560", "#ecdde2", a=0.6, blur=50, **F4)
    wash(c, "820,740 1000,720 1120,900 1100,1090 860,1090 800,900", "#ead9d4", a=0.6, blur=45, **F4)
    wash(c, "250,480 420,470 520,560 460,640 300,620", "#f3e9ee", a=0.6, blur=40, **F4)
    # folds: lilac-grey shadows and white lights drifting down to the right, denser towards the corner
    _cloud_strokes(c, "a", 60, (-40, -40, 760, 330), 34, (90, 260), (18, 46), ["#aaa7c2", "#bdb9d0", "#9c9ab8"],
                   (0.10, 0.26), 9)
    _cloud_strokes(c, "b", 70, (-40, 150, 780, 640), 40, (80, 240), (16, 40), ["#c6c2d6", "#d2cedd", "#bfc2da"],
                   (0.10, 0.24), 8)
    _cloud_strokes(c, "c", 70, (-40, -40, 900, 640), 36, (70, 220), (10, 30), ["#ffffff", "#f6f2f6"], (0.14, 0.34), 7)
    _cloud_strokes(c, "d", 36, (560, 420, 1150, 1100), 44, (80, 220), (14, 34), ["#d9cbd3", "#cfc3cf", "#e0cfcf"],
                   (0.08, 0.2), 8)
    _cloud_strokes(c, "e", 30, (560, 420, 1150, 1100), 40, (70, 200), (10, 26), ["#ffffff"], (0.12, 0.3), 7)
    # a few darker creases of the cloud at the far left (frame 454) and under the first planks (frame 330)
    for s_, w_, a_ in (("95,380 120,420 150,470 165,520", 9, 0.25), ("150,395 185,440 215,500", 7, 0.2),
                       ("40,470 70,520 110,560", 8, 0.22), ("255,385 290,430 300,470", 6, 0.18),
                       ("470,470 500,500 540,520", 5, 0.2), ("640,250 700,300 760,330", 6, 0.16)):
        L(c, s_, w_, "#8d8aa6", a=a_, F=454, blur=3.0)
    veins(c)
    for s_, w_ in (("100,340 150,370 190,420 205,455", 2.2), ("140,345 180,385 200,420", 1.8), ("370,430 385,455 380,490", 2.0),
                   ("345,480 360,455 395,425 405,445", 1.6), ("60,100 85,115 100,140", 2.0)):
        L(c, s_, w_ * 2.4, "#77728a", a=0.3, F=330, blur=2.6)


def veins(c):
    """Faint grey-lilac veins of the marbled paper (procedural): thin wandering lines, denser round the centre."""
    rg = rng_for("s08veins")
    for i in range(46):
        x, y = rg.uniform(380, 1180), rg.uniform(380, 1090)
        a = rg.uniform(0, 2 * math.pi)
        pts_ = [(x, y)]
        for k in range(rg.randint(3, 7)):
            a += rg.uniform(-0.9, 0.9)
            st = rg.uniform(14, 44)
            x, y = x + math.cos(a) * st, y + math.sin(a) * st
            pts_.append((x, y))
        c.drawPath(stroke_path(np.array(pts_), rg.uniform(0.7, 1.8), 0.1, 0.1, rg.uniform(0.3, 0.7)),
                   paint(["#9a8e9c", "#b0a4b0", "#8a7e8c"][rg.randint(3)], rg.uniform(0.12, 0.34), None, None, 0.6))


def beams(c):
    """Parallel beams of light (screen blend) across the whole painting; typed start / end on frame 454."""
    t = math.tan(math.radians(BEAM_DEG))
    with layer(c, blend="screen"):
        for x0, y0, ll, w, a in ((330, -10, 240, 16, 0.30), (425, -10, 190, 12, 0.26), (470, 20, 230, 22, 0.16),
                                 (585, 105, 400, 15, 0.26), (640, 175, 300, 30, 0.12), (835, 300, 230, 12, 0.16),
                                 (240, 235, 260, 26, 0.14), (700, 640, 330, 34, 0.22), (760, 720, 260, 14, 0.25),
                                 (40, 770, 200, 20, 0.16), (290, 590, 200, 18, 0.14), (1060, 300, 300, 22, 0.14),
                                 (1150, 420, 230, 12, 0.16)):
            x1 = x0 + ll
            y1 = y0 + ll * t
            L(c, "%g,%g %g,%g" % (x0, y0, x1, y1), w, "#ffffff", a=a, F=454, w0=0.15, w1=0.15, blur=w * 0.3)
        L(c, "1300,477 1400,541 1556,641 1700,733 1840,823 1960,899", 30, "#a9a6a2", a=0.26, F=454, w0=0.05, w1=0.7,
          peak=0.7, blur=8.0)
        L(c, "1400,541 1556,641 1700,733 1840,823 1960,899", 6, "#d6d4ce", a=0.36, F=454, w0=0.05, w1=0.7, peak=0.6,
          blur=1.8)
        L(c, "1540,631 1640,695 1740,759", 2.5, "#ffffff", a=0.16, F=454, w0=0.05, w1=0.1, blur=1.0)


def finish(c):
    """Paint texture over everything: marbling of the washes, canvas grain."""
    r = rect(-MARG, -MARG, AW, AH)
    tex_fill(c, r, noise(0.0035, 0.0035, 4, 11.0, gain=1.5), a=0.30, blend="soft")
    tex_fill(c, r, noise(0.012, 0.02, 3, 5.0, gain=1.6), a=0.22, blend="soft")
    tex_fill(c, r, noise(0.09, 0.09, 2, 23.0, gain=1.3), a=0.10, blend="soft")
