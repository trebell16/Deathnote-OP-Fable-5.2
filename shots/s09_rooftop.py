"""Shot 9, first half (frames 455-559 of 455-697): Light's eye pulls back to his face, his bust, his full figure on a rooftop block at dusk; L's hair and back enter the foreground. Frames 560-697 are drawn by shots/s09_rooftop_b.py (draw_b / mblur_b / post_b), called from here."""
import importlib
import math

from dn import *
import numpy as np
import skia


SMOOTH = False


def pose_time(f):
    f = float(f)
    if f <= 480.0:
        return f
    if f < 482.5:
        return 480.0 + (f - 480.0) * 1.6
    if SMOOTH:
        return f + 1.5
    k = math.floor((f - 482.5) / 5.0)
    ph = f - (482.5 + 5.0 * k)                 # 0 .. 5 inside the cycle
    if ph <= 3.0:
        u = 0.0
    elif ph <= 3.5:
        u = (ph - 3.0) / 0.5 * 0.22
    elif ph <= 4.5:
        u = 0.22 + (ph - 3.5) * 0.58
    else:
        u = 0.80 + (ph - 4.5) / 0.5 * 0.20
    return 484.0 + 5.0 * (k + u)


from .s09_rooftop_rig import *          # noqa: E402,F401,F403
from .s09_rooftop_cam import *          # noqa: E402,F401,F403
from .s09_rooftop_city import *         # noqa: E402,F401,F403
from .s09_rooftop_util import *         # noqa: E402,F401,F403
from .s09_rooftop_eye import draw_eye, EYE_BOUNDS   # noqa: E402
from .s09_rooftop_face import draw_face, FACE_BOUNDS   # noqa: E402
from .s09_rooftop_head import draw_bust, BUST_LM, set_k499_matrix, set_k475_matrix   # noqa: E402
from .s09_rooftop_fig import draw_figure   # noqa: E402
from .s09_rooftop_fig509 import draw_figure509, FIG509_BOUNDS   # noqa: E402
from .s09_rooftop_bg import city_h2, city_hb, fig_m, fig_h, FIG_H, el_m, sweep_m, hang_m, draw_block, draw_far   # noqa: E402
from .s09_rooftop_el import draw_el, draw_sweep, draw_hang   # noqa: E402
from .s09_rooftop_zoom import draw_light, head_h   # noqa: E402
from .s09_rooftop_light import draw_light_fig, fig_silhouette, FIG_KEYS, SECOND_VIEW   # noqa: E402

CAM460 = Cam([(455, 1.4562, -3.636, -482.3, -171.2), (456, 1.2976, -0.552, -283.3, -161.3),
              (457, 1.1077, -1.364, -115.7, -38.4), (458, 1.0897, -0.845, -96.1, -38.7),
              (459, 1.0375, -0.451, -41.3, -14.2), (460, 1.0, 0.0, 0.0, 0.0), (461, 0.9939, -0.253, -0.2, 5.1),
              (462, 0.9317, -0.595, 21.7, 52.1), (463, 0.8939, -1.102, 51.2, 83.1), (464, 0.8489, -0.514, 103.1, 98.0),
              (465, 0.8372, 0.019, 108.2, 99.4), (466, 0.8299, 0.001, 114.0, 103.1), (467, 0.80, 0.0, 150.0, 120.0)],
             smooth=False)


# =====================================================================================
# FRAME
# =====================================================================================
LAST_A = 557
_PART_B = []


def _part_b():
    """The second half of the shot (another file); None while it does not exist."""
    if not _PART_B:
        try:
            _PART_B.append(importlib.import_module("shots.s09_rooftop_b"))
        except ModuleNotFoundError as e:
            if "s09_rooftop_b" not in str(e):
                raise
            _PART_B.append(None)
    return _PART_B[0]


_NC, _HL = (500, 690), (1008, 517)
CAM470 = Cam([(463,) + seg_sim(_NC, _HL, (160, 740), (1064, 480)), (465,) + seg_sim(_NC, _HL, (210, 710), (1050, 490)),
              (468,) + seg_sim(_NC, _HL, (430, 680), (1024, 504)), (469, 1.0770, 0.222, -66.1, -45.8), (470, 1.0, 0.0, 0.0, 0.0),
              (471, 0.9962, 0.063, -3.8, 3.6), (472, 1.0, -0.045, -38.3, 2.5), (473, 1.0294, -3.272, -140.7, 24.1)],
             smooth=False)
CAM484B = Cam([(467, 1.1023, 3.793, 49.4, -144.2), (474, 1.1023, 3.793, 49.4, -144.2), (479, 1.0669, 1.941, 35.3, -74.1),
               (484, 1.0, 0.0, 0.0, 0.0)], smooth=False)


def _sim_h3(cam, t):
    m = cam.matrix(t)
    return np.array([[m.getScaleX(), m.getSkewX(), m.getTranslateX()], [m.getSkewY(), m.getScaleY(), m.getTranslateY()],
                     [0, 0, 1.0]])


def bg_h(t):
    """3x3 transform city master space -> screen at drawing time t."""
    if t < 484.0:
        return _sim_h3(CAM484B, t) @ KEY_H[484]
    return city_h2(min(t, 539.0))


def _bg_vector(c, t):
    if t >= 484.0:
        draw_far(c, t)
    else:
        draw_far(c, 484.0, H=bg_h(t))


_BG = {}


def draw_bg(c, t, ctx=None):
    """Sky and far city.  The picture is soft, so at 1080p it is drawn at half size and enlarged; the last one is
    kept because every drawing is held for three frames."""
    if ctx is None:
        _bg_vector(c, t)
        return
    key = (round(float(t), 3), ctx.w, ctx.h)
    if _BG.get("key") != key:
        k = min(1.0, 960.0 / ctx.w)
        w, h = int(round(ctx.w * k)), int(round(ctx.h * k))
        surf = new_surface(w, h)
        cv = surf.getCanvas()
        cv.scale(w / 1920.0, h / 1080.0)
        _bg_vector(cv, t)
        _BG["key"], _BG["img"] = key, surf.makeImageSnapshot()
    draw_image(c, _BG["img"], 0, 0, 1920, 1080)


def _k460(c, f, ctx):
    with xf(c, m=CAM460.matrix(f)):
        cached(c, ctx, "s09_k460", EYE_BOUNDS, draw_eye, res=1.5)


def close_grade(w):
    if w <= 0.0:
        return None
    g, a, b = 1.0 - 0.14 * w, 0.30 * w, 0.06 * w
    return skia.ColorFilters.Matrix([g * (1.0 + a), -g * a, 0, 0, 0,
                                     0, g, 0, 0, 0,
                                     g * b, -g * b, g, 0, 0,
                                     0, 0, 0, 1, 0])


def _k470(c, f, ctx):
    draw_bg(c, pose_time(f), ctx)
    refl = ramp(f, 465.5, 469.0, 1.0, 0.0)
    with layer(c, cf=close_grade(ramp(f, 464.0, 470.0, 1.0, 0.0))):
        with xf(c, m=CAM470.matrix(min(f, 473.0))):
            if refl > 0.0:
                draw_face(c, refl=refl)
            else:
                cached(c, ctx, "s09_k470", FACE_BOUNDS, draw_face, res=1.25)


BUST_OBS = {489: [(533, 466), (793, 447), None],
            494: [(517, 447), (741, 418), (641, 743)],
            499: [(460, 418), (663, 386), (597, 643)]}


def _bust_fit(obs):
    ok = [i for i, v in enumerate(obs) if v is not None]
    return tuple(fit_sim([BUST_LM[i] for i in ok], [obs[i] for i in ok]))


# 504: head centre and hair width read on the 480p strip (head centre 504,216; the hair 0.8 of its width on 499)
_s499, _r499 = _bust_fit(BUST_OBS[499])[:2]
_s504, _r504 = _s499 * 0.8, _r499
_cs, _sn = math.cos(math.radians(_r504)) * _s504, math.sin(math.radians(_r504)) * _s504
_BUST_504 = (504, _s504, _r504, 504.0 - (_cs * 690.0 - _sn * 420.0), 216.0 - (_sn * 690.0 + _cs * 420.0))
CAM484F = Cam([(470, 2.5182, 3.518, -1061.8, -768.5), (473, 1.9143, 3.174, -571.8, -432.7),
               (475, 1.6861, 2.536, -435.8, -324.8), (478, 1.4500, 1.298, -295.4, -199.9),
               (480, 1.2308, 1.479, -142.7, -113.9), (484, 1.0, 0.0, 0.0, 0.0)]
              + [(k,) + _bust_fit(v) for k, v in sorted(BUST_OBS.items())]
              + [_BUST_504], smooth=False)


_BODY_M = skia.Matrix()
CAM484F.matrix(499).invert(_BODY_M)          # frame-499 pixels -> the bust's own space
set_k499_matrix(np.array([[_BODY_M.getScaleX(), _BODY_M.getSkewX(), _BODY_M.getTranslateX()],
                          [_BODY_M.getSkewY(), _BODY_M.getScaleY(), _BODY_M.getTranslateY()], [0, 0, 1.0]]))


_M475 = skia.Matrix()
CAM484F.matrix(475).invert(_M475)            # frame-475 pixels -> the bust's own space (third key, typed from 475)
set_k475_matrix(np.array([[_M475.getScaleX(), _M475.getSkewX(), _M475.getTranslateX()],
                          [_M475.getSkewY(), _M475.getScaleY(), _M475.getTranslateY()], [0, 0, 1.0]]))


def bust_u(t):
    """How far the head has turned from drawing 484 (0) to drawing 499 (1) at drawing time t."""
    return clamp((t - 484.0) / 15.0)


def bust_v(t):
    """Weight of the closer key 475 before drawing 484: 1 up to 475, 0 from 484 on."""
    return clamp((484.0 - t) / 9.0)


def _k484(c, f, ctx):
    t = pose_time(f)
    draw_bg(c, t, ctx)
    u = bust_u(t)
    m = CAM484F.matrix(t)
    soft = 1.5 / max(0.4, math.hypot(m.getScaleX(), m.getSkewY()))     # about 1.5 screen px: the source is soft
    v = bust_v(t)
    if True:        # (no colour grade any more: key 475 has its own palette, tweened toward 484's)
        with xf(c, m=m):
            if v >= 1.0:                       # up to 475: the closer key, enlarged up to 2.5x: a cache at twice the size
                cached(c, ctx, "s09_bust475", (-250, -150, 1700, 1750), lambda cv: draw_bust(cv, soft=0.7, v=1.0), res=2.0)
            elif v > 0.0:                      # 475 .. 484: in-betweens of the keys 475 and 484, drawn directly
                draw_bust(c, 0.0, soft=soft, v=v)
            elif t < 486.5:
                if u <= 0.0:
                    cached(c, ctx, "s09_bust", (-250, -150, 1700, 1750), lambda cv: draw_bust(cv, soft=1.5), res=1.0)
                else:                          # an in-between frame: drawn directly
                    draw_bust(c, u, soft=soft)
            elif abs(u * 3.0 - round(u * 3.0)) < 1e-6:      # a held drawing (489, 494, 499, 504): cached
                cached(c, ctx, "s09_bust_b%d_%d" % (int(round(u * 3.0)), int(round(soft * 10))), (-300, -150, 2400, 2500),
                       lambda cv: draw_bust(cv, u, body_m=_BODY_M, soft=soft), res=1.0)
            else:
                draw_bust(c, u, body_m=_BODY_M, soft=soft)


def _haze_cf(w):
    sa = 1.0 - 0.35 * w
    gr, gg, gb = 1.0 - 0.185 * w, 1.0 - 0.23 * w, 1.0 - 0.155 * w
    lr, lg, lb = 0.213 * (1 - sa), 0.715 * (1 - sa), 0.072 * (1 - sa)
    return skia.ColorFilters.Matrix([gr * (lr + sa), gr * lg, gr * lb, 0, w * 0.165,
                                     gg * lr, gg * (lg + sa), gg * lb, 0, w * 0.185,
                                     gb * lr, gb * lg, gb * (lb + sa), 0, w * 0.145,
                                     0, 0, 0, 1, 0])


_FIG509_INV = np.linalg.inv(FIG_H[509])       # frame-509 pixels -> the figure space of 519
_PEEK = path("680,-20! 794,-20! 795,106! 741,66! 680,20!")
_EL544_INV = skia.Matrix()
el_m(544.0).invert(_EL544_INV)


def _k519(c, f, ctx):
    """Drawings 504..559: city, Light's block, his standing figure."""
    t = pose_time(f)
    draw_bg(c, t, ctx)
    draw_block(c, t)
    tl = 544.0 if 544.0 < t < 546.5 else t
    if SECOND_VIEW < t < 546.5:                # 542 .. 546: only what shows above L's spikes; the window travels with L
        pk = skia.Path(_PEEK)
        pk.transform(skia.Matrix.Concat(el_m(tl), _EL544_INV))
        with clip(c, pk):
            draw_light_fig(c, tl)
    else:
        draw_light_fig(c, tl)
    if t > 529.0:
        if t < 536.5:                          # drawing 534: only the hanging locks at the right edge
            with xf(c, m=hang_m(t)):
                cached(c, ctx, "s09_el534", (1380, -70, 2710, 1040), draw_hang, res=1.0)
        elif t < 541.5:                        # drawing 539: close behind him, the hair streams off to the right
            with xf(c, m=sweep_m(t)):
                cached(c, ctx, "s09_el539", (700, -420, 2640, 1110), draw_sweep, res=1.0)
        else:                                  # drawing 549 (544..559)
            w = ramp(t, 549.0, 559.0, 0.0, 1.0)
            with layer(c, cf=_haze_cf(w) if w > 0 else None):
                with xf(c, m=el_m(544.0 if 544.0 < t < 546.5 else t)):
                    cached(c, ctx, "s09_el", (-330, -140, 1130, 1720), draw_el, res=1.4)


ZOOM_END = 509.0         # drawing time before which the one-drawing pull-back (s09_rooftop_zoom.py) takes part


def _zoom(c, f, ctx):
    t = pose_time(f)
    if t >= 464.0:
        draw_bg(c, t, ctx)
    else:
        c.drawColor(col("#3a0612"))
    a = ramp(f, 505.0, 508.0, 0.0, 1.0)
    if a <= 0.0:
        draw_light(c, t, ctx, refl=ramp(f, 462.0, 469.0, 1.0, 0.0))
        return
    draw_block(c, t)
    draw_light_fig(c, t)
    H = head_h(t)
    hc = H[:2, :2] @ np.array([690.0, 390.0]) + H[:2, 2]            # the head's middle (head space) on the screen
    zone = union(fig_silhouette(t), circle(float(hc[0]), float(hc[1]), 610.0 * math.hypot(H[0, 0], H[1, 0])))
    with clip(c, zone):
        with layer(c, a=1.0 - a):
            draw_light(c, t, ctx, body=1.0 if a < 0.5 else 0.0)


PULL_JUD = True


def draw_a(c, f, ctx):
    if PULL_JUD:
        f = judder(f, 0, 455.0, 482.0)
    if pose_time(f) < ZOOM_END:
        _zoom(c, f, ctx)
    else:
        _k519(c, f, ctx)


SMEAR_FROM, SMEAR_TO = 536, 627
SMEAR_N, SMEAR_SHUTTER = 16, 1.6


def draw(c, f, ctx):
    _draw1(c, f, ctx)


def _draw1(c, f, ctx):
    if f >= LAST_A + 0.5:
        b = _part_b()
        if b is not None and hasattr(b, "draw_b"):
            b.draw_b(c, f, ctx)
            return
        f = float(LAST_A)                      # part B not written yet: hold the last picture
    draw_a(c, f, ctx)


def mblur(f):
    if SMEAR_FROM <= f <= SMEAR_TO and f == int(f) and (int(f) % 5) in (1, 2):
        return SMEAR_N, SMEAR_SHUTTER        # an in-between frame: the move itself, smeared over the frame
    if f > LAST_A:
        b = _part_b()
        return b.mblur_b(f) if b is not None and hasattr(b, "mblur_b") else None
    return None


BLOOM_1, BLOOM_2 = (30.0, 20.0), (70.0, 20.0)
BLOOM_COL = (1.0, 0.82, 0.38)


def _sky_bloom(rgb, ctx):
    import numpy as _np
    import scipy.ndimage as _ndi
    a = rgb.astype(_np.float32)
    sky = ((a[..., 0] - a[..., 2] > 50.0) & (a[..., 0] > 200.0) & (a[..., 1] > 160.0)).astype(_np.float32)
    if sky.mean() < 0.003:
        return rgb
    g = _np.zeros_like(sky)
    for sig, amp in (BLOOM_1, BLOOM_2):
        g += amp * _ndi.gaussian_filter(sky, sig * ctx.scale)
    g *= (1.0 - sky)                     # the sky itself is not lifted
    out = a + g[..., None] * _np.array(BLOOM_COL, _np.float32)
    return _np.clip(out, 0, 255).astype(_np.uint8)


def post(rgb, f, ctx):
    out = _post1(rgb, f, ctx)
    return _sky_bloom(rgb if out is None else out, ctx)


def _post1(rgb, f, ctx):
    if f > LAST_A:
        b = _part_b()
        return b.post_b(rgb, f, ctx) if b is not None and hasattr(b, "post_b") else None
    if f < 457.5:                        # the fast pull-back out of the eye: a short zoom blur about the iris
        return fx.zoom_blur(rgb, ctx, (980, 500), ramp(f, 455.0, 457.5, 0.07, 0.02))
    zb = PULL_ZB.get(int(round(f)), 0.0)
    if zb > 0.0:
        return fx.zoom_blur(rgb, ctx, (980, 500), zb)
    return None


PULL_ZB = {458: 0.011, 459: 0.017, 461: 0.015, 462: 0.033, 463: 0.012, 464: 0.012, 466: 0.012, 467: 0.012,
           469: 0.021, 471: 0.016, 472: 0.019, 474: 0.012, 476: 0.007, 477: 0.009, 479: 0.012, 481: 0.022,
           482: 0.025}


def tsmear(f):
    """the three-frame blend (dn.render.render_shot) is not used in this shot any more (see THE FRAMES BETWEEN HELD
    DRAWINGS above)"""
    return False
