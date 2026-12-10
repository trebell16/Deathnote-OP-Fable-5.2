import math

from dn import *
import skia

from .s24_eyes_iris import ring, epath, bands, fibres

EO = (1120.0, 575.0, 740.0, 900.0, -10.0)
EP = (1182.0, 508.0, 170.0, 384.0, -12.0)
IRIS = epath(EO)
BANDS = [(1.0, "#2a0a10"), (0.92, "#4e000c"), (0.85, "#840012"), (0.59, "#4e000c"), (0.37, "#940014"),
         (0.145, "#4e000c"), (0.09, "#940014"), (0.0, "#131011")]
HL = Track([(2977, (815.0, 364.0)), (2978, (814.0, 376.0)), (2979, (848.0, 392.0)), (2980, (897.0, 403.0)),
            (2981, (913.0, 390.0)), (2982, (950.0, 348.0)), (2983, (968.0, 326.0)), (2984, (968.0, 326.0))])
SHADOW = path("200,-60! 1080,-60! 985,30 879,121 788,227 712,348 697,432! 200,432!")

LASH_MASS = path("-10,-10! 273,-10 240,100 182,227 150,340 114,455 85,570 61,682 35,800 15,909 0,1060! -10,1090!")
LASHES = [
    "0,40,1 60,60,5 120,80,7", "0,180,1 40,190,4 80,200,6", "0,330,1 30,350,4 62,370,6",
    "0,520,1 20,540,3 40,560,5",
    "130,0,2 150,150,5 160,300,6 150,500,5 120,700,3",
]
LIGHT_STRANDS = ["200,0,3 180,150,6 150,300,5 120,450,3", "240,0,2 225,100,5 205,220,4"]
CRESCENT = path("350,420 315,500 292,600 282,700 280,850 285,1000 295,1090! 560,1090! 500,1000 450,850 420,700 "
                "395,560 380,460!")


def draw_bg(c):
    c.drawPaint(paint("#7c787c"))
    fill(c, path("-10,-10! 90,-10! 75,150 60,300 -10,350!"), "#7e7a7e")
    # lid rim between the lashes and the iris: dark at the top, lighter down its length (three chosen tones)
    fill(c, path("170,-10! 400,-10! 380,300 360,450 330,700 300,1090! 160,1090!"),
         shader=lin((0, 0), (0, 1080), ["#3a3335", "#6a5c60", "#8a8689"]), blur=2)
    fill(c, CRESCENT, shader=lin((300, 500), (330, 1050), ["#c8c5c9", "#cfccd0", "#9a979b"]), blur=4)
    # sclera at the right edge only at the top (cells below y ~400 are iris rim / dark)
    fill(c, path("1820,-20! 1960,-20! 1960,380! 1880,260!"), shader=lin((1820, 0), (1960, 0), ["#a49aa0", "#c0b8bc"]),
         blur=4)
    fill(c, LASH_MASS, "#1c1a1c", blur=2)
    for s in LIGHT_STRANDS:
        taper(c, s, color="#5a575a", a=0.8, blur=1.5)
    for s in LASHES:
        taper(c, s, color="#222022", blur=1.0)


def draw_iris(c):
    with clip(c, IRIS):
        bands(c, EO, EP, BANDS, blur=3.0)
        fibres(c, EO, EP, 0.40, 0.70, 520, "#f0849a", 4.0, a=0.9, seed="p3a", lmin=0.35, lmax=0.8,
               dx=-45.0, clump=70, spread=1.6)
        # inner ring of short fibres round the pupil
        fibres(c, EO, EP, 0.06, 0.30, 260, "#e87a92", 3.4, a=0.8, seed="p3b", lmin=0.25, lmax=0.6, clump=50,
               spread=1.8)
        with clip(c, diff(SHADOW, epath(ring(EO, EP, 0.42)))):
            fill(c, SHADOW, "#3a0510", a=0.75, blur=3)
            fibres(c, EO, EP, 0.6, 0.95, 220, "#e47890", 4.0, a=0.85, seed="p3sh", lmin=0.2, lmax=0.45,
                   ang0=140, ang1=300)
    stroke(c, IRIS, "#1e0a0e", 10, a=0.9)


def draw_static(c):
    draw_bg(c)
    draw_iris(c)


def draw_highlight(c, f):
    hx, hy = HL(f)
    with glow_layer(c, 45, 1.0):
        fill(c, ellipse(hx, hy, 115, 215, -6), "#ff4070")
    # spiky fringe: short pale spikes radiating from the core's edge
    rg = rng_for("p3spike")
    for k in range(70):
        ang = math.radians(k * 360.0 / 70 + rg.uniform(-2, 2))
        r0x, r0y = 78.0, 158.0
        L = rg.uniform(15, 55)
        x0, y0 = hx + r0x * math.cos(ang), hy + r0y * math.sin(ang)
        x1, y1 = hx + (r0x + L) * math.cos(ang), hy + (r0y + L * 1.4) * math.sin(ang)
        taper(c, "%.1f,%.1f,3 %.1f,%.1f,0.3" % (x0, y0, x1, y1), color="#ffb4c4", a=0.55)
    fill(c, ellipse(hx, hy, 80, 160, -6), "#fdf5f8", blur=18)


def draw(c, f):
    draw_static(c)
    draw_highlight(c, f)
