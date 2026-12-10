"""Shot 28 (frames 3057..3089): Light, head bowed, on a teal/black checker floor, then jump-cut push-ins to his red eyes under the fringe. 3087 (D)."""
from dn import *
import skia

from .s28_checker_floor import draw_floor


from .s28_checker_a import draw_a

CAM_A = Cam([(3057, 0.9866, -0.32, 5.1, 0.5), (3059, 0.9955, -0.10, 1.7, 0.0), (3060, 1, 0, 0, 0),
             (3061, 1.0020, 0.13, 1.8, 1.5), (3063, 1.0023, 0.11, 1.7, 2.4), (3064, 1.0087, -0.05, -9.7, 9.7),
             (3065, 1.0128, -0.07, -15.4, 11.8), (3066, 1.0246, 0.0, -32.9, 24.9), (3068, 1.0850, 0.19, -84.6, 19.9),
             (3069, 1.12, 0.2, -110, 15)], smooth=False)


from .s28_checker_b2 import draw_b

CAM_B = Cam([(3070, 1.0, 0, 0, 0), (3073, 1.0, 0, 0, 0), (3074, 1.0274, -1.0, -38.9, -5.8),
             (3075, 1.0843, -1.5, -98.0, -45.5), (3076, 1.1087, -1.5, -115.1, -94.2)], smooth=False)


from .s28_checker_c2n2 import draw_c2
from .s28_checker_c12 import draw_c1_face, draw_c1_over, draw_c1_hair

CAM_C2 = Cam([(3077, 0.725, -0.4, 262, 292), (3078, 0.7401, -0.413, 252.5, 281.9), (3079, 0.755, -0.4, 244, 274),
              (3080, 0.994, 0.06, 5.9, 8.0), (3081, 1, 0, 0, 0),
              (3083, 1.0002, -0.006, -1.7, 0.2)], smooth=False)


from .s28_checker_d2 import draw_d

CAM_D = Cam([(3084, 0.945, -0.3, 50, 100), (3085, 0.9609, -0.251, 37.9, 76.7), (3086, 0.9781, -0.056, 23.7, 43.2),
             (3087, 1, 0, 0, 0), (3088, 1.0085, -0.041, -9.4, -17.8), (3089, 1.0085, -0.041, -9.4, -17.8)],
            smooth=False)


MIX28 = {1: (-1, 1, 0.64), 3: (-1, 2, 0.45), 4: (-2, 1, 0.68)}   # (frame - 3061) % 5 -> (picture before, after, share)
SOFT = {3059: 0.012, 3060: 0.012, 3064: 0.015, 3065: 0.02, 3067: 0.05, 3069: 0.10, 3070: 0.08, 3074: 0.03,
        3075: 0.05, 3077: 0.10, 3079: 0.10, 3080: 0.07, 3084: 0.10, 3085: 0.05, 3087: 0.02}


def _src(F):
    return 3057.0 if F <= 3058 else float(min(F, 3089))          # 3057 / 3058: the first picture rests


def draw(c, f, ctx):
    if MIX28 and f == int(f):
        F = int(f)
        if F <= 3058:
            _draw1(c, 3057.0, ctx)
            return
        m = MIX28.get((F - 3061) % 5)
        if m is not None:
            _draw1(c, _src(F + m[0]), ctx)
            with layer(c, a=m[2]):
                _draw1(c, _src(F + m[1]), ctx)
            return
    _draw1(c, f, ctx)


def post(rgb, f, ctx):
    k = SOFT.get(int(f)) if (MIX28 and f == int(f)) else None
    if k:
        return fx.zoom_blur(rgb, ctx, (960, 540), k)
    return rgb


def _draw1(c, f, ctx):
    draw_floor(c, f)
    if f < 3069.5:
        with xf(c, m=CAM_A.matrix(f)):
            draw_a(c)
    elif f < 3076.5:
        with xf(c, m=CAM_B.matrix(f)):
            draw_b(c)
    elif f < 3079.5:
        # C1: own face / eyes typed at 3078 (moved by CAM_C2 relative to 3078), C2 hair locks under CAM_C2
        m = CAM_C2.matrix(f)
        inv = skia.Matrix()
        CAM_C2.matrix(3078).invert(inv)
        with xf(c, m=skia.Matrix.Concat(m, inv)):
            draw_c1_face(c)
            draw_c1_hair(c)
            draw_c1_over(c)
    elif f < 3083.5:
        with xf(c, m=CAM_C2.matrix(f)):
            draw_c2(c)
    else:
        with xf(c, m=CAM_D.matrix(f)):
            draw_d(c)


def tsmear(f):
    """the three-frame blend (dn.render.render_shot): only when the mixtures of MIX28 are switched off"""
    return not MIX28
