"""Shot 31 (frames 3270..3327): close-up of Light's face, dark (3270..3279), a pale smoke wipe into the lit yellow-olive face (3280..3287), held glare with camera jitter (3288..3313), hair whip (3314..3317) into a sweep of hair strands (3318..3327). drawing), 3319 and 3324 (hair sweep)."""
import math

from dn import *
import numpy as np
import skia

from .s31_evil_dark import draw_dark
from .s31_evil_face import draw_lit
from .s31_evil_sweep import draw_sweep


CAM_D = {3270: (0.9941, -0.052, 26.4, 57.9), 3271: (0.9939, -0.013, 21.7, 47.5), 3272: (0.9935, -0.086, 15.7, 39.1),
         3273: (0.9944, -0.108, 3.8, 18.2), 3274: (0.9960, -0.098, 2.4, 13.0), 3275: (1.0, 0.0, 0.0, 0.0),
         3276: (1.0030, 0.048, -5.8, 1.1), 3277: (1.0033, 0.064, -10.2, 8.9), 3278: (1.0039, 0.096, -18.8, 25.4),
         3279: (1.0045, 0.110, -24.0, 33.0)}
CAM_L = {
    3280: (1.0098, -0.396, -48.0, -1.6), 3281: (1.0098, -0.396, -48.0, -1.6), 3282: (1.0098, -0.396, -48.0, -1.6),
    3283: (1.0098, -0.396, -48.0, -1.6), 3284: (1.0098, -0.396, -48.0, -1.6), 3285: (1.0098, -0.396, -27.0, -14.6),
    3286: (1.0098, -0.396, -16.0, -17.6), 3287: (1.0098, -0.396, 4.0, -19.6),
    3288: (1.0098, -0.396, 48.0, -39.6), 3289: (1.0094, -0.384, 48.4, -39.3), 3290: (1.0058, -0.406, 51.4, -35.7),
    3291: (1.0039, -0.375, 42.8, -28.0), 3292: (1.0047, -0.353, 31.2, -21.7), 3293: (1.0040, -0.206, 11.1, -9.6),
    3294: (1.0040, -0.206, 11.1, -9.5), 3295: (1.0039, -0.204, 11.2, -9.5), 3296: (1.0035, -0.181, 7.4, -7.1),
    3297: (1.0023, -0.096, 5.3, -5.0), 3298: (1.0, 0.0, 0.0, 0.0), 3299: (1.0, 0.0, 0.0, 0.0),
    3300: (1.0, 0.0, 0.0, 0.0), 3301: (1.0007, -0.054, -8.7, -11.2), 3302: (1.0016, -0.127, -17.8, -22.4),
    3303: (1.0036, -0.284, -35.7, -44.6), 3304: (1.0036, -0.284, -35.7, -44.6), 3305: (1.0036, -0.284, -35.7, -44.6),
    3306: (1.0029, -0.381, -31.5, -39.0), 3307: (1.0030, -0.463, -27.7, -34.4), 3308: (1.0036, -0.613, -20.6, -25.7),
    3309: (1.0036, -0.613, -20.6, -25.7), 3310: (1.0035, -0.613, -20.5, -25.6), 3311: (1.0034, -0.607, -29.8, -39.3),
    3312: (1.0042, -0.646, -40.5, -53.1), 3313: (1.0050, -0.674, -60.8, -80.6), 3314: (1.0020, -0.373, -56.3, -79.2),
}
CAM_H1 = {3318: (1.0, 0.0, -7.9, -6.2), 3319: (1.0, 0.0, 0.0, 0.0), 3320: (1.0, 0.0, 16.3, 12.2),
          3321: (1.003, -0.056, 23.6, 18.3)}
CAM_H2 = {3322: (0.998, 0.0, -8.2, -0.7), 3323: (1.0, 0.0, -1.2, -0.9), 3324: (1.0, 0.0, 0.0, 0.0),
          3325: (1.0, 0.0, 2.5, 2.2), 3326: (1.0, 0.0, 4.0, 3.1), 3327: (1.0, 0.0, 4.0, 3.0)}


def _cam(tab, f):
    ks = sorted(tab)
    f = min(max(f, ks[0]), ks[-1])
    i = int(math.floor(f))
    j = min(i + 1, ks[-1])
    t = f - i
    a, b = tab[i], tab[j]
    return sim_matrix(*[a[k] + (b[k] - a[k]) * t for k in range(4)])


GAIN = Track([(3280, 0.28), (3281, 0.30), (3282, 0.34), (3283, 0.38), (3284, 0.42), (3285, 0.50), (3286, 0.62),
              (3287, 0.69), (3288, 0.82), (3289, 0.87), (3290, 0.97), (3291, 1.0)])
GRAY = Track([(3280, 0.7), (3282, 0.45), (3283, 0.25), (3285, 0.0)])
# drawing D over it: gone by 3284
D_A = Track([(3280, 1.0), (3281, 0.85), (3282, 0.5), (3283, 0.1), (3284, 0.0)])
# the smoke puff: centre, radii, peak opacity per frame (set from the quadrant lumas: it comes in at the lower left,
# covers the frame by 3282, lifts to the top half by 3283 and thins out at the upper right until 3288)
SMOKE = Track([(3279, (420, 780, 300, 260, 0.0)), (3280, (460, 740, 480, 380, 0.17)), (3281, (620, 640, 820, 500, 0.24)),
               (3282, (850, 560, 1100, 560, 0.24)), (3283, (960, 290, 1300, 360, 0.36)), (3284, (1000, 230, 1300, 320, 0.32)),
               (3285, (1200, 190, 1100, 250, 0.22)), (3286, (1450, 170, 800, 210, 0.16)), (3287, (1500, 150, 700, 190, 0.11)),
               (3288, (1500, 140, 700, 190, 0.0))])
# no extra light after 3300: the frame mean rises (140 -> 148 at 3303 -> 156 at 3313) only because the camera tilts
# down onto the lit cheeks (quadrant lumas match with the lift at 0)
LIFT = Track([(3301, 0.0), (3313, 0.0)])
# the whip 3314..3317: drop of the face (px) and opacity of the hair close-up H1 coming in over it
WHIP_Y = Track([(3313, 0.0), (3314, 48.0), (3315, 100.0), (3316, 190.0), (3317, 250.0), (3318, 290.0)])
WHIP_A = Track([(3314, 0.0), (3315, 0.22), (3316, 0.5), (3317, 0.8), (3318, 1.0)])
# fall of the fringe (0 = drawing L, 1 = drawing L2 of 3309): held drawings 3298..3300, 3303..3305, 3308..3310, 3313
FALL = Track([(3300, 0.0), (3303, 0.55), (3305, 0.55), (3308, 1.0), (3310, 1.0), (3313, 1.15)])


def _cf(gray, gain, lift=0.0):
    """Colour filter: desaturate by `gray`, multiply by `gain`, add `lift` (0..255)."""
    rows = []
    for i in range(3):
        w = [gray * 0.3, gray * 0.59, gray * 0.11]
        w[i] += 1 - gray
        rows += [gain * w[0], gain * w[1], gain * w[2], 0, lift / 255.0]
    return skia.ColorFilters.Matrix(rows + [0, 0, 0, 1, 0])


def _lit(c, f, m, a=1.0, cf=None):
    """Drawing L under matrix m as one group (so opacity and the light ramp act on the finished picture)."""
    with layer(c, a=a, cf=cf):
        c.drawPaint(paint("#3a3622"))
        with xf(c, m=m):
            draw_lit(c, ramp(f, 3301.5, 3303.5), float(FALL(f)))


def _smoke(c, f):
    """The pale smoke of the transition (3280..3287): a lumpy cloud, soft inside, with a darker rim underneath."""
    cx, cy, rx, ry, sa = [float(v) for v in SMOKE(f)]
    if sa <= 0.005:
        return
    rg = rng_for("s31 smoke lumps")
    with layer(c, a=sa, blur=26):
        fill(c, ellipse(cx, cy, rx * 0.86, ry * 0.86), "#9c9e92")
        for i in range(13):                               # cauliflower lumps round the rim, turning slowly
            ang = 6.2832 * i / 13.0 + rg.uniform(-0.2, 0.2) + 0.05 * (f - 3280)
            r = rg.uniform(0.16, 0.3) * min(rx, ry)
            fill(c, circle(cx + math.cos(ang) * rx * 0.86, cy + math.sin(ang) * ry * 0.86, r), "#a4a69a")
    # darker underside of the cloud once it has lifted (3283..3287)
    da = sa * ramp(f, 3282, 3283.5)
    if da > 0.01:
        with layer(c, a=0.55 * da, blur=16):
            taper(c, [(cx - rx * 0.8, cy + ry * 0.62, 4), (cx - rx * 0.3, cy + ry * 0.86, 46), (cx + rx * 0.25, cy + ry * 0.8, 40),
                      (cx + rx * 0.8, cy + ry * 0.5, 4)], color="#34362c")


def _whip_time(f):
    return judder(f, 1, 3313.0, 3324.0)


MIX31 = {3321: (3320, 3323, 0.38), 3322: (3320, 3323, 0.56)}


def draw(c, f, ctx):
    m = MIX31.get(int(f)) if f == int(f) else None
    if m is None:
        _draw1(c, f, ctx)
        return
    _draw1(c, float(m[0]), ctx)
    with layer(c, a=m[2]):
        _draw1(c, float(m[1]), ctx)


def _draw1(c, f, ctx):
    c.drawPaint(paint("#000"))
    if f < 3280:
        with xf(c, m=_cam(CAM_D, f)):
            draw_dark(c)
        return
    if f < 3314:
        gray, gain, lift = GRAY(f), GAIN(f), LIFT(f)
        cf = _cf(gray, gain, lift) if (gray > 0 or gain < 1 or lift > 0) else None
        _lit(c, f, _cam(CAM_L, f), cf=cf)
        da = float(D_A(f)) if f < 3284 else 0.0
        if da > 0:
            with layer(c, a=da):
                with xf(c, m=_cam(CAM_D, 3279)):
                    draw_dark(c)
        _smoke(c, f)
        return
    if f < 3318:
        # hair whip: the camera whips up over the head (the face drops out of the frame: irises at y 648 on 3313,
        # 696 on 3314, about 1030 on 3316) into the close view of the hair H1; post() adds the directional blur
        fj = _whip_time(f)
        ty = float(WHIP_Y(fj))
        m = skia.Matrix.Concat(skia.Matrix.Translate(-0.12 * ty, ty), _cam(CAM_L, 3313))
        with layer(c):
            c.drawPaint(paint("#2c2a17"))
            with xf(c, m=m):
                draw_lit(c, 1.0, 1.15)
        ha = float(WHIP_A(fj))
        with layer(c, a=ha):
            with xf(c, m=sim_matrix(1.0, 0.0, -7.9, -6.2 - 160 * (1 - ha))):
                draw_sweep(c, 0.0)
        return
    fj = _whip_time(f)
    if f < 3322:
        with xf(c, m=_cam(CAM_H1, fj)):
            draw_sweep(c, 0.0)
        return
    k = ramp(fj, 3321.5, 3323, 0.0, 1.0)
    with xf(c, m=_cam(CAM_H2, fj)):
        draw_sweep(c, k)


def post(rgb, f, ctx):
    if 3314 <= f < 3318:
        k = pulse(f, 3313.5, 3315, 3316.5, 3318)
        rgb = fx.dir_blur(rgb, ctx, -10 * k, 80 * k)
    elif 3321.5 <= f < 3323 and int(f) not in MIX31:
        rgb = fx.dir_blur(rgb, ctx, -24, 0)
    return fx.soften(rgb, ctx, 1.2)
