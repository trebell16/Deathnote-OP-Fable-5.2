"""Shot 29 (frames 3090..3153): red/black checker floor at a low angle; Light falls head-down into the top of the
frame and shatters like glass; pink-white shards and sparkles fly out toward the camera. Figure typed from 3097,
floor fitted at 3090, big shards from 3112 / 3117 / 3122 / 3127 / 3132 / 3137 / 3142 / 3147."""
import math

from dn import *
import skia

from .s29_shatter_floor import draw_floor
from .s29_shatter_fig import draw_fig
from .s29_shatter_shards import draw_shards


_BURST = (0.0, 2.0, 2.8, 3.7, 5.3, 6.4, 8.0, 8.9, 9.8, 10.0, 10.0)
_BURSTS = ((0.0, 1.87, 2.95, 3.65, 5.54, 6.82, 8.03, 8.60, 9.60, 9.87, 10.0),
           (0.0, 1.99, 2.78, 3.72, 5.33, 6.39, 7.98, 8.85, 9.77, 9.93, 10.0),
           (0.0, 2.69, 4.03, 5.24, 7.43, 8.81, 9.23, 9.39, 9.64, 9.71, 10.0),
           (0.0, 3.06, 4.22, 5.38, 6.17, 8.23, 9.05, 9.47, 9.92, 9.92, 10.0))
# the first burst: 3099 / 3100 / 3101 carry 30 / 22 / 37 % of the way from 3098 to 3103 (6.6 4.8 8.0 1.6 0.8)
_FIRST = (0.0, 1.51, 2.61, 4.45, 4.82, 5.0)


def burst_time(f):
    if f <= 3098.0:
        return f
    if f <= 3103.0:
        k = float(f) - 3098.0
        i = min(int(math.floor(k)), 4)
        return 3098.0 + _FIRST[i] + (_FIRST[i + 1] - _FIRST[i]) * (k - i)
    u = float(f) - 3103.0
    n = math.floor((u - 1e-9) / 10.0)
    k = u - 10.0 * n                      # 0 < k <= 10 inside the cycle
    i = min(int(math.floor(k)), 9)
    B = _BURSTS[min(int(n), len(_BURSTS) - 1)]
    return 3103.0 + 10.0 * n + B[i] + (B[i + 1] - B[i]) * (k - i)


def draw(c, f, ctx):
    f = burst_time(f)
    draw_floor(c, f, ctx)
    draw_fig(c, f)
    draw_shards(c, f)


SOFT_ALL, DIM_ALL = 2.2, 0.93          # (sigma 1.3 left the contrast at 29..30 against 22..25)
OUT = {3149: (6.0, 0.70), 3150: (6.5, 0.70), 3151: (10.5, 0.80), 3152: (8.0, 0.70), 3153: (2.2, 0.80), 3154: (2.2, 0.93)}


def post(rgb, f, ctx):
    sig, dim = OUT.get(int(round(f)), (SOFT_ALL, DIM_ALL))
    out = fx.soften(rgb, ctx, sig)
    if dim < 0.999:
        import numpy as _np
        out = _np.clip(out.astype(_np.float32) * dim + 0.5, 0, 255).astype(_np.uint8)
    return out
