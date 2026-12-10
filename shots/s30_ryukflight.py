"""Shot 30 (frames 3154..3269): night, deep blue-violet. View 1: Ryuk crouched close to camera (3154..3193);
whip to view 2: Ryuk from below with ragged wings between towers (3196..3218, keys 3197 / 3205 / 3217), lifting
away (3221..3230, keys 3223 / 3227); tilt up to the yellow-green moon with black feathers tumbling (3231..3269,
moon from 3266)."""
from dn import *
import skia

from .s30_ryukflight_a import draw_a
from .s30_ryukflight_v1 import draw_v1
from .s30_ryukflight_v2 import draw_c
from .s30_ryukflight_up import draw_up


def _base(c, f, ctx):
    if f < (3162.5 if _b2.ON else 3161.5):
        draw_a(c, f, ctx)
        if _b2.ON and f > 3160.5:                # 3161 / 3162: the opening picture with the head smearing away
            _b2.smear_open(c, f, ctx, draw_a)
    elif f < 3194:
        draw_v1(c, f, ctx)
    elif f < 3220.5:
        draw_c(c, f, ctx)
    else:
        draw_up(c, f, ctx)


MIX = {3161: (3160, 3163, 0.4), 3194: (3193, 3196, 0.3), 3195: (3193, 3196, 0.7),
       3219: (3218, 3221, 0.35), 3220: (3218, 3221, 0.7)}
BLUR = {3161: (0, 30), 3194: (0, 60), 3195: (0, 50), 3219: (40, 30), 3220: (30, 20), 3224: (0, 30), 3225: (0, 16),
        3229: (0, 22), 3231: (0, 22)}
from . import s30_ryukflight_v1body2 as _b2
if _b2.ON:
    MIX.pop(3161)
    BLUR[3161] = (14, 6)         # the held picture goes slightly soft while the head smears (was (0, 30))
    BLUR[3162] = (16, 7)


def draw(c, f, ctx):
    c.clear(skia.Color(40, 40, 110))
    k = int(round(f))
    if k in MIX:
        a, b, t = MIX[k]
        _base(c, a, ctx)
        with layer(c, a=t):
            _base(c, b, ctx)
        return
    _base(c, f, ctx)


def post(rgb, f, ctx):
    k = int(round(f))
    if k in BLUR:
        dx, dy = BLUR[k]
        return fx.dir_blur(rgb, ctx, dx, dy)
    return rgb


def tsmear(f):
    return f in (3220, 3221, 3223, 3224, 3225, 3229, 3230)
