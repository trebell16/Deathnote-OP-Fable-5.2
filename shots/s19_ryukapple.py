"""Shot 19 (frames 2397..2461): a red apple held in a grey hand in front of a dark grey face in profile that moves in to bite (2397..2420); fast push-in / morph (2421..2426) to a close-up of the pale face's lips beside the blurred apple (2427..2430), then one held soft golden-sepia close-up (2432..2461). (face), 2419 (apple, hand), 2429 (cool close-up) and 2445 (sepia close-up)."""
import math

from dn import *
import skia

from .s19_ryukapple_a import draw_apple, draw_hand, APPLE
from .s19_ryukapple_face import draw_bg, draw_face, draw_late, FACE_M
from .s19_ryukapple_b import draw_b_art
from .s19_ryukapple_bite import draw_burst, draw_crater, draw_notch
from .s19_ryukapple_c import draw_sepia


CAM_APPLE = Cam([
    (2397, 0.9965, -5.711, -37.8, 85.4), (2398, 0.9969, -5.668, -36.7, 83.5), (2399, 0.9977, -5.496, -32.8, 78.1),
    (2400, 0.9982, -5.419, -31.2, 75.3), (2401, 0.9979, -5.419, -31.1, 75.3), (2402, 0.9977, -5.410, -30.8, 75.2),
    (2403, 0.9981, -5.235, -27.6, 69.7), (2404, 0.9987, -4.973, -22.2, 60.1), (2405, 0.9998, -4.873, -20.2, 55.6),
    (2406, 0.9999, -4.877, -20.3, 55.4), (2407, 1.0000, -4.865, -20.2, 54.9), (2408, 1.0002, -4.034, -17.1, 44.9),
    (2409, 1.0000, -2.290, -9.6, 25.2), (2410, 1.0000, -1.482, -6.3, 15.8), (2411, 0.9999, -1.476, -6.2, 15.8),
    (2412, 1.0000, -1.484, -6.4, 15.8), (2413, 1.0000, -1.233, -4.9, 13.3), (2414, 1.0000, -0.858, -3.6, 9.8),
    (2415, 1.0000, -0.632, -2.5, 7.5), (2416, 1.0002, -0.630, -2.8, 7.2), (2417, 1.0002, -0.627, -2.8, 7.2),
    (2418, 1.0000, -0.410, -1.6, 4.7), (2419, 1.0000, 0.000, 0.0, 0.0), (2420, 1.0000, 0.185, 0.6, -1.9),
], smooth=False)


FACE_T = Track([(2397, 0.0), (2406, 0.0), (2407, 0.1), (2408, 0.3), (2409, 0.5), (2410, 0.6), (2412, 0.63),
                (2413, 0.7), (2414, 0.75), (2415, 0.88), (2417, 0.88), (2418, 1.0), (2420, 1.05)])


def face_matrix(f):
    t = FACE_T(f)
    a, b, tx, cc, d, ty = FACE_M
    return skia.Matrix.MakeAll(1 + (a - 1) * t, b * t, tx * t, cc * t, 1 + (d - 1) * t, ty * t, 0, 0, 1)


def draw_bg_a(c, f):
    draw_bg(c)


def draw_face_a(c, f):
    with xf(c, m=face_matrix(f)):
        draw_face(c, FACE_T(f))
    t = FACE_T(f)
    draw_late(c, ramp(t, 0.1, 0.6), ramp(t, 0.3, 0.75))


def draw_a(c, f):
    draw_bg_a(c, f)
    draw_face_a(c, f)
    with xf(c, m=CAM_APPLE.matrix(min(f, 2420))):
        draw_apple(c, WRAP(f))
        draw_hand(c)


CAM_B = Cam([(2427, 0.9766, -3.115, -34.8, 81.6), (2428, 0.9834, -2.010, -21.5, 53.4), (2429, 1.0, 0.0, 0.0, 0.0),
             (2430, 1.0076, 0.825, 9.1, -22.6), (2431, 1.0124, 2.379, 47.5, -58.2),
             (2432, 1.0391, 3.172, 50.6, -86.6), (2461, 1.0391, 3.172, 50.6, -86.6)], smooth=False)


def b_matrix(f):
    return CAM_B.matrix(max(2427, f))


def draw_b(c, f):
    c.drawPaint(paint("#f3f0e2"))
    with xf(c, m=b_matrix(f)):
        draw_b_art(c)


CAM_T = Cam([(2421, 0.83, -19.5, 107.8, 400.0), (2422, 0.857, -18.5, -38.7, 380.9), (2425, 0.763, -13.4, 85.5, 339.7),
             (2427, 0.9766, -3.115, -34.8, 81.6)], smooth=False)
APPLE_CAM = Cam([(2420, 1.0, 0.185, 0.6, -1.9), (2422, 1.0, -3.0, -360.0, -150.0),
                 (2423.25, 1.0, -3.0, -368.0, -150.0), (2423.75, 1.0, -3.0, -734.0, -172.0),
                 (2424, 1.0, -3.0, -737.0, -173.0), (2425, 1.0, -3.0, -750.0, -170.0),
                 (2425.25, 1.0, -3.0, -753.0, -170.0), (2425.75, 1.0, -3.0, -898.0, -161.0),
                 (2426, 1.0, -3.0, -905.0, -160.0), (2427, 1.0, -3.0, -940.0, -150.0)], smooth=False)
DARK_T = Track([(2421, 1.0), (2422, 1.0), (2425, 0.3), (2427, 0.0)])
APPLE_ALPHA = Track([(2426.3, 1.0), (2427, 0.0)])     # opaque on every frame it is seen (2426 included)
APPLE_BLUR = Track([(2423, 0.0), (2425, 4.0), (2426.5, 9.0)])
APPLE_DIM = Track([(2422, 1.0), (2425, 0.72)])
BURST_T = Track([(2420.5, 0.0), (2420.75, 1.0), (2421.25, 1.0), (2421.75, 0.0)])
BITE_T = Track([(2422.3, 0.0), (2422.75, 1.0), (2423.25, 1.0), (2423.75, 0.42), (2425, 0.32), (2426.5, 0.22)])
BITE_SOFT = Track([(2423.25, 0.0), (2423.75, 16.0), (2425, 22.0)])
BITE_PIN = skia.Matrix()
APPLE_CAM.matrix(2423).invert(BITE_PIN)
SPARK_T = Track([(2423.5, 0.0), (2424, 0.3), (2425, 1.0)])


def draw_trans(c, f):
    """the push-in to the mouth, 2420.5 < f < 2427: every frame is one complete picture"""
    c.drawPaint(paint("#f3f0e2"))
    with xf(c, m=CAM_T.matrix(f)):
        draw_b_art(c, dark=float(DARK_T(f)), sparks=float(SPARK_T(f)))
    a = float(APPLE_ALPHA(f))
    if a > 0.003:
        v = float(APPLE_DIM(f))
        cf = skia.ColorFilters.Matrix([v, 0, 0, 0, 0, 0, v, 0, 0, 0, 0, 0, v, 0, 0, 0, 0, 0, 1, 0]) if v < 0.999 else None
        with layer(c, a=a, blur=float(APPLE_BLUR(f)), cf=cf):
            with xf(c, m=APPLE_CAM.matrix(f)):
                draw_apple(c)
                b = float(BITE_T(f))
                if b > 0.003:
                    with clip(c, APPLE):
                        with xf(c, m=BITE_PIN):
                            draw_crater(c, b, float(BITE_SOFT(f)))
                    with xf(c, m=BITE_PIN):
                        draw_notch(c)       # the bite takes a slice off the apple's outline (stays off)
                draw_hand(c)
    draw_burst(c, float(BURST_T(f)))


def draw_c(c, ctx):
    """the held sepia picture (2432..2461), drawn once per process and output size"""
    img, _ = ctx.cache("s19_sepia", 1920, 1080, draw_sepia)
    draw_image(c, img, 0, 0, 1920, 1080)


def draw(c, f, ctx):
    if f < 2420.5:
        draw_a(c, f)
    elif f < 2427:
        draw_trans(c, f)
    elif f < 2431:
        draw_b(c, f)
    elif f < 2432:
        _mix(c, lambda cc: draw_b(cc, f), lambda cc: draw_c(cc, ctx), 0.52)
    else:
        draw_c(c, ctx)


def _mix(c, f0, f1, t):
    f0(c)
    if t > 0:
        with layer(c, a=t):
            f1(c)


def mblur(f):
    """the push-in 2421..2426 carries its speed (8 sub-frames over half a frame)"""
    return (8, 0.5) if 2421 <= f <= 2426 else None


WRAP = Track([(2397, 1.0), (2407, 0.85), (2408, 0.6), (2409, 0.3), (2410, 0.0)])


def post(rgb, f, ctx):
    if f < 2421:
        w = WRAP(f)
        if w > 0:
            import numpy as np
            from scipy import ndimage as ndi
            a = rgb.astype(np.float32)
            g = ndi.gaussian_filter(a, (14 * ctx.scale, 14 * ctx.scale, 0))
            lw = np.maximum(a, g * 0.97)
            a = a + (lw - a) * w
            return np.clip(a, 0, 255).astype(np.uint8)
    return rgb
