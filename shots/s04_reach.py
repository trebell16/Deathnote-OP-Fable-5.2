"""Shot 4 (frames 142..166): four big white star-bursts on a black / olive-green field; a grey arm in a short white sleeve hangs down from the top with spread fingers; Light's head (dark hair with pale green rim-lit blades) is seen upside down at the lower right."""
from dn import *
import skia

from .s04_reach_light import background, bursts
from .s04_reach_fig import figure

KEY = 161
BG_SHAKE = Track([(142, (0.0, 0.0)), (143, (0.0, 0.0)), (144, (0.4, 0.1)), (145, (2.6, 0.9)), (146, (0.3, 2.6)),
                  (147, (-0.3, 3.2)), (148, (-2.2, 3.5)), (149, (-2.8, 3.7)), (150, (-4.0, 3.8)), (151, (-3.2, 3.4)),
                  (152, (-3.1, 3.3)), (153, (-2.2, 3.4)), (154, (-1.7, 3.8)), (155, (-0.5, 4.1)), (156, (-1.3, 3.7)),
                  (157, (-1.7, 3.4)), (158, (-1.7, 1.8)), (159, (-1.0, 0.5)), (160, (0.4, -2.7)), (161, (0.4, -2.7)),
                  (162, (0.4, -2.7)), (163, (0.3, -2.4)), (164, (-0.3, -1.5)), (165, (-1.0, 0.0)), (166, (-1.1, 0.1))])
FIG_SHAKE = Track([(142, (0.0, 0.0)), (143, (0.75, 0.25)), (144, (1.75, 0.9)), (145, (3.9, 2.1)), (146, (1.25, 3.5)),
                   (147, (0.05, 3.45)), (148, (-2.25, 4.0)), (149, (-3.1, 4.1)), (150, (-4.55, 4.25)),
                   (151, (-3.55, 4.3)), (152, (-2.95, 4.2)), (153, (-1.35, 4.15)), (154, (-0.45, 4.2)),
                   (155, (1.25, 5.5)), (156, (-0.3, 4.2)), (157, (-1.5, 4.3)), (158, (-1.25, 2.4)),
                   (159, (-0.55, 0.55)), (160, (1.3, -2.25)), (161, (1.15, -2.35)), (162, (1.2, -2.5)),
                   (163, (0.7, -1.7)), (164, (0.0, -0.85)), (165, (-0.85, 0.8)), (166, (-0.8, 0.85))])


def shake(track, f):
    a = track(f)
    k = track(KEY)
    return float(a[0] - k[0]), float(a[1] - k[1])


M = 24  # margin (art px) round the cached layers so the shake never shows an edge


def _layer(ctx, key, fn):
    def go(cv):
        cv.translate(M, M)
        fn(cv)
    return ctx.cache(("s04", key), 1920 + 2 * M, 1080 + 2 * M, go)


_LIN = skia.SamplingOptions(skia.FilterMode.kLinear)


def _blit(c, img, x, y):
    """cached layer at a sub-pixel offset; plain bilinear sampling (the cubic filter of draw_image costs ~1.2 s per
    layer at 1080p, this ~0.1 s)"""
    c.drawImageRect(img, skia.Rect.MakeWH(img.width(), img.height()),
                    skia.Rect.MakeXYWH(x - M, y - M, 1920 + 2 * M, 1080 + 2 * M), _LIN, skia.Paint())


def draw(c, f, ctx):
    bx, by = shake(BG_SHAKE, f)
    fx_, fy_ = shake(FIG_SHAKE, f)
    _blit(c, _layer(ctx, "bg", background)[0], bx, by)
    _blit(c, _layer(ctx, "fig", figure)[0], fx_, fy_)
    _blit(c, _layer(ctx, "light", bursts)[0], bx, by)
