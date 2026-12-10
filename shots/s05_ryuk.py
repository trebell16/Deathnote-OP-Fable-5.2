"""Shot 5 (frames 167..231): Ryuk's dark head and shoulders with glowing red eyes, in front of yellow-green cloud, broken dark pillars at left; slow drift with parallax."""
import math

from dn import *
import skia

from .s05_ryuk_head2 import draw_ryuk, draw_eyes
from .s05_ryuk_bg import draw_sky, draw_pole, draw_pillars, CLOUD_KEYS, FG_POLE, FG_EDGE
from .s05_ryuk_clouds import draw_clouds


# ---------------------------------------------------------------------------------------- cameras


def _key(f, s, rot, dx, dy, pivot=(960.0, 540.0)):
    """camera key from 'scale s and roll rot about pivot, then shift (dx, dy)'"""
    r = math.radians(rot)
    cs, sn = math.cos(r) * s, math.sin(r) * s
    px, py = pivot
    return (f, s, rot, px + dx - (cs * px - sn * py), py + dy - (sn * px + cs * py))


CAM_R = Cam([
    (167, 1.1128, -0.19, -221.3, -118.1),
    (176, 1.0782, -0.14, -155.6, -83.7),
    (184, 1.0514, -0.09, -103.2, -55.4),
    (192, 1.0254, -0.12, -52.5, -24.0),
    (200, 1.0000, 0.000, 0.0, 0.0),
    (208, 0.9770, -0.04, 46.7, 29.6),
    (216, 0.9479, -0.06, 100.3, 57.7),
    (224, 0.9311, -0.06, 137.1, 77.7),
    (231, 0.9088, -0.10, 173.8, 103.7),
])
CAM_P = Cam([_key(167, 1.012, -0.6, -24, -7, (700, 600)), _key(200, 1.0, 0.0, 0, 0, (700, 600)),
             _key(231, 0.992, 1.37, 21, 7, (700, 600))], smooth=False)
CAM_B = Cam([_key(167, 1.01, -0.5, -26, -5, (700, 600)), _key(200, 1.0, 0.0, 0, 0, (700, 600)),
             _key(231, 0.994, 0.45, 25, 5, (700, 600))], smooth=False)

# ---------------------------------------------------------------------------------------- layers
BGX, BGY, BGW, BGH = -260, -220, 2440, 1520


def _sky(c):
    c.translate(-BGX, -BGY)
    draw_sky(c)


def _pole(c):
    c.translate(-BGX, -BGY)
    draw_pole(c)


def _pillars(c):
    c.translate(-BGX, -BGY)
    draw_pillars(c)


def _ryuk(c):
    c.translate(-BGX, -BGY)
    draw_ryuk(c)


TOWER = path("1150,770! 1200,748! 1255,738! 1300,750! 1318,1100! 1150,1100!")
TOWER_A = Track([(167, 0.15), (200, 0.3), (220, 0.75), (231, 0.8)], smooth=True)


def _img(ctx, key, fn, res):
    return ctx.cache(key, BGW, BGH, fn, res=res)[0]


def _put(c, img, m):
    with xf(c, m=m):
        draw_image(c, img, BGX, BGY, BGW, BGH, cubic=False)


TOP_DIM = Track([(167, 0.25), (171, 0.05), (175, 0.0), (223, 0.0), (227, 0.2), (231, 0.5)], smooth=True)
_TK = [167, 171, 175, 179, 183, 187, 191, 195, 199, 203, 207, 211, 215, 219, 223, 227, 231]
RT_A = Track(list(zip(_TK, [-61, 46, 16, 52, 52, 51, 38, 44, 9, 9, 1, -29, -76, 31, 22, -30, -14])), smooth=True)
RT_B = Track(list(zip(_TK, [44, 52, 75, 31, 40, 4, -68, -21, -21, -17, -57, -64, 2, -42, -56, -47, -84])), smooth=True)
RT_C = Track(list(zip(_TK, [81, 100, 62, 101, 52, 2, 19, 22, 16, -19, 3, 8, 43, 27, 27, -2, 86])), smooth=True)
RT_SHAPES = [(RT_A, path("1440,-60 1700,-60 1720,120 1660,260 1520,280 1440,180")),
             (RT_B, path("1720,-120 2100,-120 2100,120 1900,130 1740,110")),
             (RT_C, path("1720,140 1960,130 2100,150 2100,330 1900,320 1760,280"))]


def _tone(c, shape, d, blur=50):
    """lift (d > 0) or darken (d < 0) a sky region by roughly d luma levels"""
    if d > 0:
        fill(c, shape, "#fff48a", a=clamp(d / 150.0), blur=blur)
    elif d < 0:
        fill(c, shape, "#2e2c12", a=clamp(-d / 150.0), blur=blur)


LATE_CLOUD = path("1540,220 1620,200 1720,230 1820,250 1920,240 2050,260 2050,700 1900,680 1800,650 1700,600 "
                  "1640,500 1580,380")
LATE_A = Track([(167, 0.0), (211, 0.0), (219, 0.35), (225, 0.5), (231, 0.85)], smooth=True)


# light shafts fanning down from far above the upper right (screen space of f200, moved with CAM_B):
# (x at y=1080, half-width at y=1080, alpha); they converge on SHAFT_SRC
SHAFT_SRC = (1300.0, -900.0)
SHAFT_K = 1.5
SHAFTS = [(-120, 70, 0.10), (130, 45, 0.09), (300, 30, 0.07), (520, 55, 0.08), (780, 40, 0.07), (930, 60, 0.10),
          (1050, 35, 0.07)]


def _shaft_path(xb, hw):
    sx, sy = SHAFT_SRC
    k = (1300 - sy) / (1080 - sy)
    x0, x1 = sx + (xb - hw - sx) * k, sx + (xb + hw - sx) * k
    tl = sx + (xb - hw * 0.35 - sx) * ((-300 - sy) / (1080 - sy))
    tr = sx + (xb + hw * 0.35 - sx) * ((-300 - sy) / (1080 - sy))
    return poly("%f,-300 %f,-300 %f,1300 %f,1300" % (tl, tr, x1, x0))


SHAFT_PATHS = [(_shaft_path(xb, hw), a) for (xb, hw, a) in SHAFTS]
FG_DX = Track([(167, -35), (199, 10), (231, 66)])
POLE_DX = Track([(167, 6), (183, 2), (200, -18), (207, -24), (223, -50), (231, -58)], smooth=True)
POLE_A = Track([(167, 1.0), (231, 1.0)])


SKY_L = poly("-400,-400 790,-400 790,1400 -400,1400")
CLOUD_TEX = 0.3


def _clouds(c, f, ctx):
    """left sky: cross-dissolve of the key layouts around f, each moved from its own frame's camera to f's"""
    keys = CLOUD_KEYS
    i = 0
    while i < len(keys) - 2 and f >= keys[i + 1][0]:
        i += 1
    (k0, fn0), (k1, fn1) = keys[i], keys[i + 1]
    t = ease(clamp((f - k0) / float(k1 - k0)), "io")
    for k, fn, a in ((k0, fn0, 1.0), (k1, fn1, t)):
        if a <= 0.003:
            continue
        img = ctx.cache("s05_ck%d" % k, BGW, BGH, lambda cv, fn=fn: (cv.translate(-BGX, -BGY), fn(cv)), res=0.5)[0]
        inv = skia.Matrix()
        CAM_B.matrix(k).invert(inv)
        m = skia.Matrix.Concat(CAM_B.matrix(f), inv)
        dk = f - k
        m = skia.Matrix.Concat(m, skia.Matrix.Translate(0.45 * dk, -0.25 * dk))
        with xf(c, m=m):
            draw_image(c, img, BGX, BGY, BGW, BGH, a=a, cubic=False)
    # billow texture inside the cloud masses (the keys give the masses; this gives their small lumps), drifting
    # and slowly changing with the churn
    with xf(c, m=CAM_B.matrix(f)):
        with xf(c, tx=0.6 * (f - 167), ty=-0.4 * (f - 167)):
            tex_fill(c, SKY_L, noise(0.009, 0.007, 4, 3.0 + 0.0 * f, gain=1.5), a=CLOUD_TEX, blend="overlay")


JUD_PHASE = 1


CLOUD_FIELD = True
CLOUD_A = 0.9


def draw(c, f, ctx):
    f = min(f, 230.0)
    if JUD_PHASE is not None:
        f = judder(f, JUD_PHASE)
    sky = _img(ctx, "s05_sky2", _sky, 0.5)
    pil = _img(ctx, "s05_pil2", _pillars, 1.0)
    ry = _img(ctx, "s05_ryuk2", _ryuk, 1.15)
    mb = CAM_B.matrix(f)
    _put(c, sky, mb)
    if CLOUD_FIELD:
        draw_clouds(c, f, mb, a=CLOUD_A)
    else:
        _clouds(c, f, ctx)
    # distant fog-veiled tower behind Ryuk's neck: it comes out of the haze late in the shot
    with xf(c, m=CAM_P.matrix(f)):
        fill(c, TOWER, "#78743a", a=TOWER_A(f), blur=14)
    with xf(c, m=mb):
        with xf(c, tx=FG_DX(f)):
            fill(c, FG_POLE, shader=lin((150, -60), (-200, 500), ["#766c3a", "#5a4a2c", "#30261e"]), a=0.92, blur=10)
            taper(c, FG_EDGE, color="#7a6440", a=0.5, blur=6)
    # the top of the sky right of the tall pillar is brightest around f200 and dimmer at both ends
    with xf(c, m=mb):
        fill(c, poly("940,-300 1520,-300 1520,240 940,240"), "#6a6428", a=TOP_DIM(f), blur=40)
        if not CLOUD_FIELD:
            for tr, sh in RT_SHAPES:
                _tone(c, sh, tr(f))
            # a bright cloud bank drifts in behind the mane at the end of the shot (probe: 1640,280 / 1800,600 /
            # 1880,280 brighten from ~f219 to f231)
            if LATE_A(f) > 0.003:
                fill(c, LATE_CLOUD, "#e8e290", a=LATE_A(f), blur=35)
    with layer(c, a=POLE_A(f)):
        _put(c, _img(ctx, "s05_pole", _pole, 0.5),
             skia.Matrix.Concat(skia.Matrix.Translate(POLE_DX(f), 0), CAM_P.matrix(f)))
    # light shafts across the sky (behind the pillars; a faint veil of them in front, below)
    with xf(c, m=mb):
        for sh, a in SHAFT_PATHS:
            fill(c, sh, "#f4ec80", a=a * SHAFT_K, blur=30, blend="screen")
    _put(c, pil, CAM_P.matrix(f))
    with xf(c, m=mb):
        for sh, a in SHAFT_PATHS:
            fill(c, sh, "#f4ec80", a=a * 0.25, blur=30, blend="screen")
    mr = CAM_R.matrix(f)
    _put(c, ry, mr)
    with xf(c, m=mr):
        draw_eyes(c)
