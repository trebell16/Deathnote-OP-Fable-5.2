"""Shot 34 (frames 3692..3797): Misa in a black jacket and skirt walks slowly toward camera in a misty teal night street, lamp post at the left, iron bridge truss at the right; the picture comes up from black 3696..3719."""
from dn import *
import numpy as np
import skia

from .s34_misastreet_bg import draw_bg


FADE = {3698: 0.0, 3699: 0.053, 3700: 0.068, 3701: 0.12, 3702: 0.164, 3703: 0.188, 3704: 0.246, 3705: 0.28,
        3706: 0.357, 3707: 0.41, 3708: 0.435, 3709: 0.497, 3710: 0.527, 3711: 0.599, 3712: 0.652, 3713: 0.676,
        3714: 0.729, 3715: 0.754, 3716: 0.812, 3717: 0.913, 3718: 0.966, 3719: 1.0}


SOFT_IN = {3709: 3.7, 3710: 3.6, 3711: 3.5, 3712: 3.3, 3713: 2.5, 3714: 2.3, 3715: 1.6, 3716: 1.5, 3717: 1.0,
           3718: 0.9, 3719: 0.4, 3720: 0.2, 3721: 0.0}


def fade_k(f):
    if f < 3698.5 and f >= 3696:
        return 0.0
    if f >= 3719:
        return 1.0
    i = int(np.floor(f))
    t = f - i
    a = FADE.get(i, 0.0)
    b = FADE.get(i + 1, 1.0)
    return a + (b - a) * t


def _bg_img(ctx):
    return ctx.cache("s34_bg", 1920, 1080, draw_bg)


def draw_figure(c, f):
    try:
        from .s34_misastreet_fig2 import draw_misa
    except ImportError:
        return
    draw_misa(c, f)


def rain(c, f):
    # faint streaks, slightly slanted, falling fast; new positions each frame (deterministic)
    r = rng_for("s34rain", int(f))
    n = 90
    xs = r.uniform(-50, 1950, n)
    ys = r.uniform(-100, 1080, n)
    ls = r.uniform(30, 90, n)
    al = r.uniform(0.02, 0.06, n)
    for x, y, l, a in zip(xs, ys, ls, al):
        stroke(c, line(x, y, x - 0.08 * l, y + l), "#d8eef0", 1.2, a=a)


# ------------------------------------------------------------------------------------------------ 3692..3695
def previous_shot_tail(c, f, ctx):
    """Frames 3692..3695 are the tail of the previous shot (the corridor): an extreme close-up of L's eye that zooms
    in and darkens to black. The picture is drawn by the corridor shot's own module."""
    from .s33_corridor_tail import draw_tail
    draw_tail(c, f, ctx)


TAIL_MIX_3692 = 0.71


def draw(c, f, ctx):
    if f < 3696:
        if f == 3692 and TAIL_MIX_3692:
            previous_shot_tail(c, 3691.0, ctx)
            with layer(c, a=TAIL_MIX_3692):
                previous_shot_tail(c, 3693.0, ctx)
            return
        previous_shot_tail(c, f, ctx)
        return
    img, ppa = _bg_img(ctx)
    draw_image(c, img, 0, 0, 1920, 1080)
    draw_figure(c, f)
    rain(c, f)


def post(rgb, f, ctx):
    if f < 3696:
        return rgb
    rgb = fx.soften(rgb, ctx, 1.1)
    k = fade_k(f)
    sg = SOFT_IN.get(int(round(f)), 3.8 if f < 3713 else 0.0)
    if sg > 0.05:
        from dn import fx as _fx
        rgb = _fx.soften(rgb, ctx, sg)
    if k >= 1.0:
        return rgb
    a = rgb.astype(np.float32) * k - 3.0 * (1 - k)
    return np.clip(np.maximum(a, 2.5 * (1 - k)), 0, 255).astype(np.uint8)
