"""Shot 33 (frames 3385-3691): the dark tunnel. L and Light walk toward and past each other; whip zoom into Light's eye (3518..3546), tilted views with L walking up (3546..3681), whip into L's eye (3681..3691, tail to 3695)."""
import math

from dn import *
import numpy as np
import skia

from . import s33_corridor_bg as BG
from . import s33_corridor_l as LL
from . import s33_corridor_lfig as LF
from . import s33_corridor_lstand as LS
from . import s33_corridor_tview as TV
from . import s33_corridor_lback as LK
from . import s33_corridor_zhead as ZH
from . import s33_corridor_zeyes as ZE
from . import s33_corridor_zeye as ZY
from . import s33_corridor_lend2 as LN
from . import s33_corridor_lhead as LH
from . import s33_corridor_leye as LY


def src(j):
    return 3386.0 + 2.5 * j


CAM_FRONT = [
    (3388, 1211.8, 376.0, 0.956, -412, 0.02), (3393, 1281.3, 334.5, 1.221, -400, 0.38),
    (3398, 1192.4, 359.5, 1.385, -269, -0.10), (3403, 1154.8, 383.5, 1.649, -356, 0.44),
    (3408, 1178.4, 373.3, 1.872, -324, -0.20), (3413, 1287.7, 332.0, 2.020, -370, -0.05),
    (3418, 1212.2, 414.5, 2.263, -288, -0.16), (3423, 1179.5, 383.6, 2.489, -322, -0.16),
    (3428, 1131.6, 351.9, 2.762, -267, -0.17), (3433, 1263.1, 443.2, 3.082, -410, -0.05),
    (3438, 1309.0, 379.7, 3.278, -270, -0.14), (3443, 1239.2, 426.8, 3.537, -224, -0.06),
    (3448, 1180.9, 476.8, 3.936, -303, 0.12), (3453, 1216.4, 488.0, 4.323, -223, -0.13),
    (3458, 1304.3, 496.1, 4.962, -398, -0.59), (3463, 1280.6, 561.4, 5.702, -268, -0.13),
    (3468, 1292.4, 536.0, 6.521, -249, -0.38), (3473, 1308.7, 540.4, 7.166, -325, -0.33),
    (3478, 1283.6, 564.3, 7.841, -323, -0.19), (3483, 1258.0, 586.3, 8.495, -302, -0.31),
    (3488, 1334.2, 483.5, 9.384, -254, -0.43), (3493, 1307.7, 571.6, 9.750, -232, -0.34),
    (3498, 1396.6, 539.8, 10.150, -314, -0.64), (3503, 1475.4, 505.9, 10.609, -355, -0.60),
    (3508, 1446.7, 567.1, 11.003, -269, -0.55), (3513, 1527.4, 479.9, 11.384, -142, -1.28),
    (3518, 1564.7, 494.7, 11.538, -114, -0.35), (3523, 1584.3, 522.1, 11.933, -120, -0.71),
]
_CAMF = Track([(k[0] + 0.5, k[1:]) for k in CAM_FRONT], smooth=True)
# floor-edge rays through V (screen angles in degrees): the dark gutter line on the left and the light kerb
# line on the right, found per sharp frame as the thin dark / light line in the mean brightness along rays.
_THL = Track([(3388, 147.2), (3398, 146.2), (3408, 146.0), (3418, 146.0), (3428, 145.5), (3438, 144.5), (3448, 144.2),
              (3458, 143.9), (3468, 143.7), (3478, 143.5), (3483, 143.0), (3488, 142.3), (3493, 142.3), (3498, 142.8),
              (3503, 142.8), (3508, 142.5), (3513, 141.5), (3523, 141.5)], smooth=True)
_THR = Track([(3388, 42.5), (3393, 42.6), (3398, 41.3), (3408, 41.2), (3418, 40.7), (3428, 40.3), (3438, 39.3),
              (3448, 39.2), (3458, 39.3), (3468, 39.0), (3478, 40.3), (3488, 40.0), (3498, 40.5), (3508, 40.3),
              (3513, 39.0), (3523, 39.0)], smooth=True)
_GAINF = Track([(3385, 0.86), (3418, 0.93), (3448, 0.97), (3478, 1.0), (3530, 1.0)])


def cam_front(f):
    """Frontal tunnel camera at frame f -> dict of tunnel() arguments."""
    vx, vy, ph, lx, rot = _CAMF(f)
    return dict(V=(vx, vy), d=ph % 1.0 + 2.0, thL=_THL(f), thR=_THR(f), lx=lx, rot=rot, gain=_GAINF(f), f=f,
                fogk=ramp(f, 3440, 3480, 1.0, 0.55))


def _bg_front(c, f):
    BG.tunnel(c, **cam_front(f))


FIT_DRAW = {"lback": lambda c: LL.l_back(c, hl=1.0), "lb1": lambda c: LL.l_b1(c), "lb2": lambda c: LL.l_b2(c),
            "lstand": lambda c: LS.stand(c), "lfig": lambda c: LF.figure(c, pose="walk2")}
FIT_BG = {"lback": _bg_front, "lb1": _bg_front, "lb2": _bg_front, "lstand": _bg_front, "lfig": _bg_front}
FIT_INFO = {"lback": ((1160.0, 600.0), (975, 280, 1345, 1485)), "lb1": ((1050.0, 600.0), (640, 170, 1390, 1085)),
            "lb2": ((800.0, 600.0), (250, 0, 1300, 1085)), "lstand": (LS.ANCHOR, LS.BOX), "lfig": (LF.FIG_ANCHOR, LF.FIG_BOX)}
SCRATCH_HOOKS = True


def get_fit_ctx():
    from dn import render
    return render.get_ctx(0.4444)
    # (the FIT_* tables are only read by measuring scripts, never by draw)
FIT_FG = {"lstand": lambda c, f: l_section_a(c, f)}    # drawn over the fitted cel (things in front of it)


LB_ANCHOR = (1160.0, 600.0)
LB_KEYS = [
    (3388, 0.081, 1202.0, 392.5), (3393, 0.0916, 1241.0, 352.6), (3398, 0.097, 1192.0, 376.4),
    (3403, 0.113, 1150.0, 403.0), (3408, 0.127, 1174.7, 391.6), (3413, 0.146, 1270.0, 344.5),
    (3418, 0.172, 1196.0, 438.0), (3423, 0.2085, 1145.9, 412.0), (3428, 0.2653, 1091.2, 392.0),
    (3433, 0.338, 1192.6, 496.3), (3438, 0.477, 1257.4, 441.8), (3443, 0.593, 1176.3, 504.5),
    (3448, 0.749, 1093.4, 576.0), (3453, 0.869, 1124.5, 587.3), (3458, 1.0, 1160.0, 600.0),
    (3463, 1.62, 1076.0, 769.0), (3468, 2.35, 860.0, 1010.0),
]
LB1_ANCHOR = (1050.0, 600.0)
LB1_BODY = [(3463.5, 0.80, 1060.0, 598.0), (3466.0, 1.0, 1050.0, 600.0), (3468.5, 1.06, 956.0, 627.0),
            (3471.0, 1.83, 800.0, 681.0)]
LB1_HAIR = [(3463.5, 0.71, 1081.0, 529.0), (3466.0, 1.0, 1050.0, 600.0), (3468.5, 1.085, 1000.0, 600.0),
            (3471.0, 1.98, 757.5, 760.0)]
LB2_ANCHOR = (800.0, 600.0)
LB2_KEYS = [(3468.5, 0.55, 1023.0, 513.0), (3471.0, 1.0, 800.0, 600.0), (3473.5, 1.55, 532.0, 819.0)]
LB3_ANCHOR = (300.0, 600.0)
LB3_KEYS = [(3471.0, 0.40, 959.0, 470.0), (3473.5, 0.62, 599.0, 570.0), (3476.0, 1.0, 300.0, 600.0),
            (3478.5, 1.9, -520.0, 640.0)]


def _cel_track(keys, half=0.5, smooth=True):
    return Track([(k[0] + half, (math.log(k[1]), k[2], k[3])) for k in keys], smooth=smooth)


_LB = _cel_track(LB_KEYS)
_LB1B = _cel_track(LB1_BODY, 0.0, False)
_LB1H = _cel_track(LB1_HAIR, 0.0, False)
_LB2 = _cel_track(LB2_KEYS, 0.0, False)
_LB3 = _cel_track(LB3_KEYS, 0.0, False)


def xfade(f, f0, f1):
    """Cross-fade weights (out, in) between two drawings over f0..f1: the outgoing one stays solid through the
    first half while the incoming one comes up on top of it, then the outgoing one leaves (no see-through)."""
    t = clamp((f - f0) / float(f1 - f0))
    return clamp(2.0 * (1.0 - t)), clamp(2.0 * t)


def place(c, track, anchor, f):
    """Apply a cel placement to the canvas; returns the scale."""
    ls, ax, ay = track(f)
    s = math.exp(ls)
    c.translate(ax, ay)
    c.scale(s, s)
    c.translate(-anchor[0], -anchor[1])
    return s


def l_section_a(c, f):
    if f >= 3478.5:
        return
    a_back = xfade(f, 3463.5, 3466.0)[0]
    if a_back > 0.0:
        with layer(c, a=a_back, blur=1.0):
            c.save()
            s = place(c, _LB, LB_ANCHOR, f)
            LL.l_back(c, hl=clamp(0.5 + s), detail=clamp(s * 3.0), haze=clamp(0.52 - 1.0 * s, 0.0, 0.5))
            c.restore()
    a1 = xfade(f, 3463.5, 3466.0)[1] * xfade(f, 3468.5, 3471.0)[0]
    if a1 > 0.0:
        with layer(c, a=a1, blur=1.6):
            c.save()
            place(c, _LB1B, LB1_ANCHOR, f)
            LL.l_b1(c, part="body")
            c.restore()
            c.save()
            place(c, _LB1H, LB1_ANCHOR, f)
            LL.l_b1(c, part="hair")
            c.restore()
    a2 = xfade(f, 3468.5, 3471.0)[1] * xfade(f, 3471.0, 3473.5)[0]
    if a2 > 0.0:
        with layer(c, a=a2, blur=3.0):
            c.save()
            place(c, _LB2, LB2_ANCHOR, f)
            LL.l_b2(c)
            c.restore()
    a3 = xfade(f, 3471.0, 3473.5)[1] * ramp(f, 3476.0, 3478.0, 1.0, 0.0)
    if a3 > 0.0:
        with layer(c, a=a3, blur=3.5):
            c.save()
            place(c, _LB3, LB3_ANCHOR, f)
            LL.l_b3(c)
            c.restore()


LS_KEYS = [
    (3461.0, 0.33, 1250.0, 566.0), (3463.5, 0.34, 1258.0, 563.0), (3466.0, 0.375, 1274.0, 563.0),
    (3468.5, 0.41, 1285.0, 546.0), (3471.0, 0.4388, 1308.6, 542.1), (3473.5, 0.4396, 1284.4, 552.8),
    (3476.0, 0.4733, 1281.4, 570.3), (3478.5, 0.4775, 1256.7, 580.6), (3481.0, 0.5100, 1254.8, 597.0),
    (3483.5, 0.5150, 1230.4, 607.4), (3486.0, 0.6315, 1285.9, 564.5), (3488.5, 0.6542, 1318.8, 511.8),
    (3491.0, 0.7802, 1312.3, 560.8), (3493.5, 0.7833, 1283.7, 603.0), (3496.0, 0.8832, 1323.2, 597.0),
    (3498.5, 0.8951, 1342.4, 581.4), (3501.0, 0.9994, 1382.2, 575.0), (3503.5, 1.0047, 1401.8, 558.7),
    (3506.0, 1.17, 1390.2, 624.1),      # (where the next drawing's collar sits: the two cross-fade in register)
]
_LS = _cel_track(LS_KEYS, 0.0, False)


def light_far(c, f):
    if f < 3459 or f >= 3506:
        return
    a = xfade(f, 3503.5, 3506.0)[0]
    with layer(c, a=a, blur=0.9):
        c.save()
        s = place(c, _LS, LS.ANCHOR, f)
        LS.stand(c, detail=clamp(s * 2.2 - 0.3), fog=clamp(0.9 - s * 0.6))
        c.restore()


# The tilting drawings D1 (3506, 3508.5), D2 (3511, 3513.5), D3 (3516, 3518.5): body = LF.figure (frame-3511
# coordinates, anchor = collar V 1400,645), head = LF.head3 (frame-3516 coordinates, pivot = chin 1420,538).
# Keys: (frame, s, rot, ax, ay) = where the anchor / pivot sits on screen.
LM_ANCHOR = LF.T3_ANCHOR
LM_BODY = [(3503.5, 0.340, 0.0, 1401.8, 558.7), (3506.0, 0.396, 0.0, 1390.2, 624.1), (3508.5, 0.400, 0.0, 1366.1, 652.1),
           (3511.0, 0.563, 0.0, 1404.3, 644.8), (3513.5, 0.568, 0.0, 1431.2, 616.0), (3516.0, 1.0, 0.0, 1427.0, 689.0),
           (3518.5, 1.40, 0.0, 1417.0, 760.0), (3521.0, 1.65, 0.0, 1400.0, 800.0)]
LM_HEAD = [(3503.5, 0.36, 0.0, 1406.0, 520.0), (3506.0, 0.42, 0.0, 1392.0, 557.0), (3508.5, 0.424, 0.0, 1368.0, 585.0),
           (3511.0, 0.65, 0.0, 1398.0, 555.0), (3513.5, 0.655, 0.0, 1425.0, 526.0), (3516.0, 1.0, 0.0, 1420.0, 538.0),
           (3518.5, 1.05, 0.0, 1410.0, 550.0), (3521.0, 1.6, 0.0, 1400.0, 560.0)]


def _sim_track(keys):
    return Track([(k[0], (math.log(k[1]), k[2], k[3], k[4])) for k in keys])


_LMB = _sim_track(LM_BODY)
_LMH = _sim_track(LM_HEAD)


def sim_matrix(track, anchor, f):
    ls, rot, ax, ay = track(f)
    s = math.exp(ls)
    m = skia.Matrix()
    m.setTranslate(-anchor[0], -anchor[1])
    m.postScale(s, s)
    m.postRotate(rot)
    m.postTranslate(ax, ay)
    return m


def place_sim(c, track, anchor, f):
    ls, rot, ax, ay = track(f)
    s = math.exp(ls)
    c.translate(ax, ay)
    c.rotate(rot)
    c.scale(s, s)
    c.translate(-anchor[0], -anchor[1])
    return s


def light_mid(c, f):
    if f <= 3503.5 or f >= 3521:
        return
    a = xfade(f, 3503.5, 3506.0)[1] * xfade(f, 3518.5, 3521.0)[0]
    with layer(c, a=a, blur=1.2):
        c.save()
        place_sim(c, _LMB, LM_ANCHOR, f)
        LF.torso3(c)
        LF.head3(c)
        c.restore()


ZOOM_LM = [   # (frame, (left eye x, y), (right eye x, y))      left / right = as seen on screen
    (3516.0, (1407.5, 437.0), (1452.5, 436.0)),
    (3518.5, (1375.0, 465.0), (1440.0, 455.0)),
    (3521.0, (1258.0, 492.0), (1397.0, 494.0)),
    (3523.5, (1162.0, 536.0), (1352.0, 510.0)),
    (3526.0, (957.8, 536.0), (1263.0, 541.7)),
    (3528.5, (660.0, 510.0), (1280.0, 520.0)),
]


def _lm_params(el, er):
    dx, dy = er[0] - el[0], er[1] - el[1]
    return (math.log(math.hypot(dx, dy)), math.atan2(dy, dx), 0.5 * (el[0] + er[0]), 0.5 * (el[1] + er[1]))


_ZOOM = Track([(k[0], _lm_params(k[1], k[2])) for k in ZOOM_LM])


def place_lm(c, f, el, er):
    """Carry art whose landmarks are (el, er) onto the zoom's screen landmarks at frame f; returns the scale."""
    ld, ang, cx, cy = _ZOOM(f)
    ld0, ang0, cx0, cy0 = _lm_params(el, er)
    s = math.exp(ld - ld0)
    c.translate(cx, cy)
    c.rotate(math.degrees(ang - ang0))
    c.scale(s, s)
    c.translate(-cx0, -cy0)
    return s


ZH_KEYS = [(3516.0, 0.1418, -0.39, 1452.5, 436.0), (3518.5, 0.2069, -0.39, 1440.0, 455.0),
           (3521.0, 0.4375, -0.39, 1396.5, 493.7), (3523.5, 0.63, -0.2, 1352.0, 510.0), (3526.0, 1.0, 0.0, 1273.0, 546.0),
           (3528.5, 2.03, 0.0, 1280.0, 520.0), (3531.0, 3.05, 0.0, 1313.0, 434.0)]
_ZH = _sim_track(ZH_KEYS)


def _come_up(f, f0, n=1.25):
    """Opacity of a drawing arriving at source picture f0 (solid n frames later)."""
    return clamp((f - f0) / n)


ZE_KEYS = [(3526.0, 0.328, 0.0, 1273.0, 546.0), (3528.5, 0.667, 0.0, 1280.0, 520.0), (3531.0, 1.0, 0.0, 1313.0, 434.0),
           (3533.5, 1.65, 0.0, 1223.0, 412.0), (3536.0, 2.116, 0.0, 1140.0, 440.0)]
_ZE = _sim_track(ZE_KEYS)


def _key_layer(c, f, track, anchor, draw_fn, a=1.0, feather=(0, 0, 0, 0), blur=0.0):
    """One full-frame key drawing under its zoom placement.  While it is shown smaller than the screen its frame
    borders are feathered out (left, top, right, bottom widths in key pixels) so the drawing under it shows there."""
    c.save()
    s = place_sim(c, track, anchor, f)
    k = clamp((1.0 - s) / 0.08)
    with layer(c, a=a, blur=blur, bounds=(-6, -6, W + 6, H + 6)):
        c.save()
        c.clipRect(skia.Rect.MakeWH(W, H))
        draw_fn(c)
        c.restore()
        if k > 0.0:
            l, t, r, b = [v * k for v in feather]
            clear, solid = "#00000000", "#000000ff"
            if l > 1:
                c.drawRect(skia.Rect.MakeLTRB(-8, -8, l, H + 8), paint(shader=lin((0, 0), (l, 0), [clear, solid]), blend="dstin"))
            if r > 1:
                c.drawRect(skia.Rect.MakeLTRB(W - r, -8, W + 8, H + 8), paint(shader=lin((W, 0), (W - r, 0), [clear, solid]), blend="dstin"))
            if t > 1:
                c.drawRect(skia.Rect.MakeLTRB(-8, -8, W + 8, t), paint(shader=lin((0, 0), (0, t), [clear, solid]), blend="dstin"))
            if b > 1:
                c.drawRect(skia.Rect.MakeLTRB(-8, H - b, W + 8, H + 8), paint(shader=lin((0, H), (0, H - b), [clear, solid]), blend="dstin"))
    c.restore()
    return s


ZY_KEYS = [(3531.0, 0.4727, 0.0, 1313.0, 434.0), (3533.5, 0.78, 0.0, 1223.0, 412.0), (3536.0, 1.0, 0.0, 1140.0, 440.0),
           (3538.5, 2.234, 0.0, 1046.0, 400.0), (3541.0, 3.32, 0.0, 1000.0, 470.0), (3543.5, 3.71, 0.0, 968.0, 470.0),
           (3546.0, 4.1, 0.0, 960.0, 470.0)]
_ZY = _sim_track(ZY_KEYS)
# the eye drawing dissolves away over the tilted view; the iris's own sheen thins out as the iris opens up
EYE_A = Track([(3538.5, 1.0), (3540.0, 0.7), (3541.0, 0.6), (3543.5, 0.3), (3546.0, 0.0)])
EYE_SOFT = Track([(3541.0, 0.8), (3543.5, 5.0), (3546.0, 12.0)])
VEIL_A = Track([(3531.0, 0.7), (3536.0, 0.6), (3538.5, 0.3), (3541.0, 0.12), (3543.5, 0.04), (3546.0, 0.0)])
IN_VK = (1126.0, 667.0)            # its vanishing point on 3536, in D7's coordinates (before 3536 it rides with the iris)
IN_V = Track([(3536.0, (1126.0, 667.0)), (3538.5, (880.0, 869.0)), (3541.0, (312.0, 984.0)), (3543.5, (312.0, 984.0)),
              (3546.0, (301.7, 996.5))])
IN_S = Track([(3536.0, 0.91), (3538.5, 1.0), (3546.0, 1.0)])
IN_D = Track([(3531.0, 2.853), (3533.5, 2.853), (3536.0, 2.458), (3538.5, 2.458), (3541.0, 2.0), (3543.5, 2.0), (3546.0, 1.668)])


def inner_cam(f):
    """(V on screen, picture scale, lamp-row phase) of the tilted view seen through the iris at frame f."""
    if f <= 3536.0:
        ls, rot, ax, ay = _ZY(f)
        s = math.exp(ls)
        return (ax + s * (IN_VK[0] - ZY.ANCHOR[0]), ay + s * (IN_VK[1] - ZY.ANCHOR[1])), 0.91 * s, float(IN_D(f))
    v = IN_V(f)
    return (float(v[0]), float(v[1])), float(IN_S(f)), float(IN_D(f))


def tilt_inner(c, ctx, V, sc, d):
    """The tilted view as it is seen through Light's iris during the whip zoom (before 3546): the picture of the
    first hold (3546) with its vanishing point moved to V, scaled by sc about it, lamp row at phase d."""
    F0 = float(TILT_CAM[0][0])
    vx, vy, ang = TILT_CAM[0][2]
    c.save()
    c.translate(V[0], V[1])
    c.scale(sc, sc)
    c.translate(-vx, -vy)
    draw_tilt(c, F0, ctx, cam=dict(V=(vx, vy), ang=ang, K=TILT_K, d=d, fl=float(_TILT_FL(F0))))
    light_back(c, F0, ctx, over=True)
    #                                           the small white figure in the iris view from 3541 on)
    fx.vignette(c, 0.4, inner=0.5, outer=1.1)
    c.restore()


# the key drawings are static: each is drawn once into an image (kept larger than the screen, they are zoomed into)
ZH_BOX = (380.0, -110.0, 1810.0, 2030.0)      # x, y, w, h of the head + bust drawing in its 3526 coordinates


def _zh_draw(cv, t=1.0):
    cv.translate(-ZH_BOX[0], -ZH_BOX[1])
    ZH.head(cv, t=t)


def _img_zh(c, ctx, f):
    """The head + bust drawing ZH: key A on 3521, key B on 3526, tweened between them (kept as five images: the
    tween parameter is taken in quarters, which the motion blur between the pictures covers)."""
    tq = round(4.0 * clamp((f - 3521.0) / 5.0)) / 4.0
    draw_image(c, ctx.cache(("s33zh", tq), ZH_BOX[2], ZH_BOX[3], lambda cv: _zh_draw(cv, tq), res=1.25)[0], *ZH_BOX)


def _img_ze(c, ctx):
    draw_image(c, ctx.cache("s33ze", W, H, ZE.eyes, res=1.6)[0], 0, 0, W, H)


def _img_zy(c, ctx):
    draw_image(c, ctx.cache("s33zy", W, H, lambda cv: ZY.eye(cv, hole=True), res=2.0)[0], 0, 0, W, H)


def light_zoom(c, f, ctx):
    if f <= 3518.5 or f >= 3546.0:
        return
    if f < 3531.0:
        with layer(c, a=_come_up(f, 3518.5, 2.5), blur=2.0):
            c.save()
            place_sim(c, _ZH, ZH.ANCHOR, f)
            _img_zh(c, ctx, f)
            c.restore()
    if 3526.0 < f < 3536.0:
        _key_layer(c, f, _ZE, ZE.ANCHOR, lambda cc: _img_ze(cc, ctx), a=_come_up(f, 3526.0), feather=(260, 200, 260, 200), blur=0.8)
    if 3531.0 < f < 3546.0:
        V, sc, d = inner_cam(f)
        m = sim_matrix(_ZY, ZY.ANCHOR, f)
        a = _come_up(f, 3531.0) * float(EYE_A(f))
        # the view inside the iris: clipped to the iris while the eye is still small, all over the frame after that
        # (the eye drawing has a hole where its iris is, and dissolves away over the view from 3538.5)
        c.save()
        if f < 3536.0:
            c.concat(m)
            c.clipPath(circle(ZY.IRIS_C[0], ZY.IRIS_C[1], ZY.IRIS_R), skia.ClipOp.kIntersect, True)
            inv = skia.Matrix()
            m.invert(inv)
            c.concat(inv)
        with layer(c, a=1.0 if f >= 3536.0 else a):
            tilt_inner(c, ctx, V, sc, d)
            va = float(VEIL_A(f))
            if va > 0.0:
                with xf(c, m=m):
                    ZY.veil(c, va)
        c.restore()
        _key_layer(c, f, _ZY, ZY.ANCHOR, lambda cc: _img_zy(cc, ctx), a=a, feather=(260, 200, 260, 200),
                   blur=float(EYE_SOFT(f)) if f > 3541.0 else 0.8)


def light_section(c, f, ctx):
    light_mid(c, f)
    light_zoom(c, f, ctx)


TILT_K = 1520.0
TILT_CAM = [
    (3546, 1.668, (301.7, 996.5, -96.43), (299.8, 1006.9, -96.65)),
    (3551, 1.266, (292.9, 1026.6, -96.76), (305.7, 1006.8, -96.03)),
    (3556, 0.867, (339.9, 970.9, -96.27), (322.6, 979.5, -96.31)),
    (3561, 0.475, (290.3, 993.6, -95.77), (271.2, 1002.1, -95.63)),
    (3566, 0.073, (243.2, 1017.1, -95.70), (225.7, 1025.9, -95.75)),
    (3571, -0.322, (262.1, 1003.2, -94.78), (296.1, 984.6, -94.68)),
    (3576, -0.727, (358.9, 953.7, -94.73), (332.9, 984.2, -94.73)),
    (3581, -1.120, (287.6, 1035.6, -94.29), (271.1, 1021.0, -94.46)),
    (3586, -1.516, (242.5, 998.0, -93.99), (226.1, 984.1, -94.01)),
    (3591, -1.917, (188.6, 962.2, -92.61), (227.3, 994.2, -92.44)),
    (3596, -2.310, (301.8, 1048.8, -92.97), (327.3, 1019.8, -92.98)),
    (3601, -2.712, (365.3, 974.3, -92.32), (339.6, 986.8, -92.51)),
    (3606, -3.106, (291.6, 1008.0, -91.96), (253.5, 1019.9, -91.03)),
    (3611, -3.491, (229.1, 1040.3, -92.57), (252.2, 1031.6, -92.86)),
    (3616, -3.892, (271.4, 1027.3, -92.03), (295.5, 1020.3, -92.65)),
    (3621, -4.277, (321.4, 1012.9, -92.02), (321.6, 1028.1, -92.07)),
    (3626, -4.672, (318.1, 1058.9, -92.05), (327.5, 1043.8, -92.72)),
    (3631, -5.056, (339.9, 1024.3, -93.59), (341.1, 1009.8, -93.32)),
    (3636, -5.435, (316.4, 1024.1, -93.76), (300.6, 1031.3, -93.99)),
    (3641, -5.815, (270.7, 1057.7, -94.71), (249.0, 1064.6, -94.35)),
    (3646, -6.220, (224.5, 1086.0, -95.79), (248.6, 1047.7, -95.97)),
    (3651, -6.645, (295.0, 983.0, -97.18), (287.0, 1020.2, -98.71)),
    (3656, -7.094, (242.7, 1069.1, -98.16), (256.7, 1056.7, -98.09)),
    (3661, -7.513, (299.2, 1038.6, -100.94), (313.6, 1027.3, -100.98)),
    (3666, -8.033, (320.8, 1002.3, -98.18), (295.6, 1028.6, -98.03)),
    (3671, -8.636, (256.5, 1050.6, -97.29), (304.4, 1017.1, -101.39)),
    (3676, -9.150, (360.0, 953.5, -101.0), (353.0, 968.5, -101.0)),
]
# scale of the lamp row (px x stations), per hold
TILT_KT = Track([(3546, 1520.0), (3638.5, 1520.0), (3641, 1516.0), (3643.5, 1516.0), (3646, 1470.0), (3648.5, 1470.0),
                 (3651, 1396.0), (3653.5, 1396.0), (3656, 1308.0), (3658.5, 1308.0), (3661, 1260.0), (3663.5, 1260.0),
                 (3666, 1140.0), (3668.5, 1140.0), (3671, 980.0), (3673.5, 980.0), (3676, 913.0)])
# screen angle (degrees) of the foot of the wall (the dark line where wall meets floor; it runs through V), on twos
TILT_FLOOR = [(3546, -8.64), (3556, -8.86), (3566, -8.69), (3571, -9.31), (3581, -9.31), (3586, -9.23), (3591, -9.37),
              (3596, -9.61), (3601, -9.82), (3606, -10.51), (3611, -11.2), (3616, -10.85), (3621, -12.35), (3636, -12.63),
              (3641, -13.45), (3646, -13.02), (3651, -11.15), (3656, -8.67), (3661, -5.71), (3666, -2.21), (3671, 1.0),
              (3676, 5.7)]
_TILT_FL = Track([k for F0, v in TILT_FLOOR for k in ((float(F0), v), (F0 + 2.5, v))])


def _tilt_tracks():
    vk, pk = [], []
    for F0, ph, A, P3 in TILT_CAM:
        B = tuple(a + (p - a) / 0.75 for a, p in zip(A, P3))
        vk += [(float(F0), A), (F0 + 2.5, B)]
        pk += [(float(F0), ph), (F0 + 2.5, ph)]
    return Track(vk), Track(pk)


_TILT_V, _TILT_PH = _tilt_tracks()


def cam_tilt(f):
    """Camera of the tilted view at frame f -> TV.view arguments."""
    vx, vy, ang = _TILT_V(f)
    # (the fog and the lit floor fall away as the camera rises toward L's face at the end)
    return dict(V=(vx, vy), ang=ang, K=float(TILT_KT(f)), d=_TILT_PH(f), fl=float(_TILT_FL(f)),
                fogk=ramp(f, 3651.0, 3676.0, 1.0, 0.3), gain=ramp(f, 3656.0, 3676.0, 1.0, 1.3))


# Light seen from behind (cel LK, frame-3621 coordinates, anchor = tip of his left shoe).  He stands still; the
# camera closes in and passes him.  Keys (frame, s, rot, ax, ay): where the anchor sits on screen.
LK_KEYS = [
    (3546, 0.1405, -4.41, 337.8, 991.8), (3548, 0.1405, -4.63, 334.0, 1003.0), (3551, 0.1489, -4.74, 328.1, 1025.3),
    (3553, 0.1489, -4.01, 344.5, 1004.4), (3556, 0.1583, -4.25, 377.1, 972.6), (3558, 0.1583, -4.29, 358.9, 981.6),
    (3561, 0.1688, -3.75, 328.7, 1000.2), (3563, 0.1688, -3.61, 309.8, 1008.3), (3566, 0.1811, -3.68, 279.8, 1026.9),
    (3568, 0.1811, -3.73, 262.4, 1035.9), (3571, 0.1950, -2.76, 298.6, 1013.4), (3573, 0.1950, -2.66, 333.4, 993.6),
    (3576, 0.2117, -2.71, 391.9, 959.2), (3578, 0.2117, -2.71, 365.3, 989.8), (3581, 0.2309, -2.27, 318.7, 1042.2),
    (3583, 0.2309, -2.44, 303.4, 1028.5), (3586, 0.2542, -1.97, 273.2, 1007.2), (3588, 0.2542, -1.99, 256.2, 992.4),
    (3591, 0.2830, -0.59, 220.9, 965.6), (3593, 0.2830, -0.42, 260.3, 998.1), (3596, 0.3185, -0.95, 331.0, 1056.9),
    (3598, 0.3185, -0.96, 357.3, 1026.9), (3601, 0.3652, -0.30, 400.7, 981.9), (3603, 0.3652, -0.49, 374.5, 993.2),
    (3606, 0.4266, 0.06, 330.9, 1005.7), (3608, 0.4266, 0.99, 303.6, 1003.4), (3611, 0.5350, -0.55, 274.5, 1059.8),
    (3616, 0.7153, -0.01, 338.8, 1061.1),
    (3621.0, 1.0, 0.0, 440.0, 1015.0), (3626.0, 1.73, 0.0, 522.0, 1045.0),
    (3628.5, 2.75, 0.0, 615.0, 992.0), (3631.0, 7.1, 0.0, 1015.0, 950.0), (3633.5, 15.0, 0.0, 2450.0, 830.0),
    (3636.0, 15.0, 0.0, 2450.0, 830.0),
]
_LK = _sim_track(LK_KEYS)
_LK_BOX = (240.0, 0.0, 760.0, 1080.0)
LEG_LOST = Track([(3541.0, 480.0), (3546.0, 520.0), (3556.0, 700.0), (3566.0, 800.0), (3586.0, 900.0), (3604.0, 960.0), (3622.0, 1080.0)])
LEG_HAZE = Track([(3541.0, 0.95), (3586.0, 0.95), (3604.0, 0.75), (3612.0, 0.45), (3622.0, 0.0)])
LK_OVER = (3616.0, 3622.0)
PASS_SHUTTER = 0.6                # motion blur of the close pass: shutter (frames) and copies per frame
PASS_N = 10


def _light_pass(c, f, ctx):
    x0, y0, x1, y1 = _LK_BOX
    img = ctx.cache(("s33lk", 0.0), x1 - x0, y1 - y0, lambda cv: (cv.translate(-x0, -y0), LK.back(cv, fog=0.0)), res=2.0)[0]
    k = ramp(f, 3626.0, 3631.0)
    v = 1.0 - 0.3 * k
    cf = skia.ColorFilters.Matrix([v, 0, 0, 0, 0, 0, v, 0, 0, 0, 0, 0, v, 0, 0, 0, 0, 0, 1, 0])
    sh = PASS_SHUTTER * (0.3 if abs(f - 3631.0) < 0.01 else 1.0)
    a0, a1 = _LK(f - 0.5 * sh), _LK(f + 0.5 * sh)
    travel = math.hypot(a1[2] - a0[2], a1[3] - a0[3]) + 250.0 * abs(a1[0] - a0[0])      # px across the shutter
    sig = max(2.5 + 4.0 * k, 0.55 * travel / PASS_N)
    with layer(c, cf=cf):
        for i in range(PASS_N):
            fs = f + ((i + 0.5) / PASS_N - 0.5) * sh
            c.save()
            sc = place_sim(c, _LK, LK.ANCHOR, fs)
            m = 3.0 * sig / sc
            with layer(c, a=1.0 / PASS_N, blend="add", blur=sig / sc, bounds=(x0 - m, y0 - m, x1 + m, y1 + m)):
                draw_image(c, img, x0, y0, x1 - x0, y1 - y0)
            c.restore()


def light_back(c, f, ctx, over=False):
    if f >= 3633.5:
        return
    if f > 3626.0:
        if over:
            _light_pass(c, f, ctx)
        return
    k_over = ramp(f, LK_OVER[0], LK_OVER[1])
    if not over:
        return
    ls = _LK(f)[0]
    s = math.exp(ls)
    fogq = 0.0 if over else round(clamp(0.9 - 1.2 * s) * 10.0) / 10.0     # (the cel is kept as an image per fog step)
    x0, y0, x1, y1 = _LK_BOX
    img = ctx.cache(("s33lk", fogq), x1 - x0, y1 - y0, lambda cv: (cv.translate(-x0, -y0), LK.back(cv, fog=fogq)), res=(0.5 if s < 0.3 else (1.0 if s < 0.7 else 2.0)))[0]
    c.save()
    place_sim(c, _LK, LK.ANCHOR, f)
    m = 40.0 / s
    with layer(c, blur=1.0 / s, bounds=(x0 - m, y0 - m, x1 + m, y1 + m)):
        draw_image(c, img, x0, y0, x1 - x0, y1 - y0)
        if over and k_over < 1.0:
            hz = float(LEG_HAZE(f))
            if hz > 0.01:
                #                    on 3586: 75,74,74; on 3604: 63,58,60; the cel's own are 50,30,26)
                fill(c, rect(x0 - m, 440.0, (x1 - x0) + 2 * m, (y1 - 440.0) + m), blend="srcatop",
                     shader=lin((0, 440.0), (0, 480.0), [col("#4a494a", 0.0), col("#4a494a", hz)], [0.0, 1.0]))
            y0f = float(LEG_LOST(f))
            fill(c, rect(x0 - m, y0f, (x1 - x0) + 2 * m, (y1 - y0f) + m), blend="dstout",
                 shader=lin((0, y0f), (0, y0f + 150.0), [col("#000", 0.0), col("#000", 1.0 - k_over)], [0.0, 1.0]))
    c.restore()


LDF_REG = [   # in units of the 3651 key
    (3621, (0.5297, 5.27, 347.1, 879.8), (0.5295, 5.30, 347.2, 895.0)),
    (3626, (0.5981, 5.44, 341.7, 914.8), (0.5975, 5.10, 346.5, 899.5)),
    (3631, (0.6553, 4.16, 354.4, 876.0), (0.6580, 4.02, 359.5, 860.9)),
    (3636, (0.7132, 2.64, 336.1, 867.9), (0.7079, 2.71, 317.9, 876.0)),
    (3641, (0.7723, 1.57, 286.1, 892.7), (0.7707, 1.31, 267.6, 900.4)),
    (3646, (0.8645, 0.66, 239.0, 917.0), (0.8659, -0.32, 262.7, 877.2)),
]
LDM_REG = [   # in units of the 3666 key
    (3651, (0.6618, 3.96, 293.4, 806.4), (0.6612, 3.57, 271.8, 838.5)),
    (3656, (0.7474, 2.17, 231.2, 890.0), (0.7464, 2.19, 245.6, 877.8)),
    (3661, (0.9234, 1.32, 256.3, 854.0), (0.9234, 1.34, 270.5, 841.7)),
]
LD_REG = [    # in units of the 3676 key
    (3666, (0.4331, -0.05, 289.1, 823.0), (0.4340, 0.18, 264.8, 850.4)),
    (3671, (0.6616, -1.22, 217.1, 899.1), (0.6613, -1.29, 243.1, 868.7)),
    (3676, (1.0, 0.0, 285.0, 820.0), (1.2692, -0.76, 293.1, 859.8)),
]
# Before 3621 he is a pale speck in the fog: there the cel follows the lamp camera: scale = 1 / (LDF_SLOPE * (phase -
# LDF_PHASE)) (in 3651 units), neck at V + s * R(rot) * LDF_OFF, roll = LDF_ROT0 + column angle.
LDF_SLOPE, LDF_PHASE = 0.41, -8.81
LDF_OFF = (25.2, -254.7)
LDF_ROT0 = 5.3 + 92.02
_K51, _R51 = 0.6618 * 0.4331, 3.96 - 0.05          # 3651 key -> 3676 key
_K66, _R66 = 0.4331, -0.05                         # 3666 key -> 3676 key


def _l1_track():
    keys = []
    for F0, ph, A, P3 in TILT_CAM:
        if F0 >= 3621:
            break
        B = tuple(a + (p - a) / 0.75 for a, p in zip(A, P3))
        sc = 1.0 / (LDF_SLOPE * (ph - LDF_PHASE))
        for F, (vx, vy, ang) in ((float(F0), A), (F0 + 2.5, B)):
            rot = LDF_ROT0 + ang
            r = math.radians(rot)
            ox = sc * (math.cos(r) * LDF_OFF[0] - math.sin(r) * LDF_OFF[1])
            oy = sc * (math.sin(r) * LDF_OFF[0] + math.cos(r) * LDF_OFF[1])
            keys.append((F, (math.log(sc * _K51), rot + _R51, vx + ox, vy + oy)))
    for reg, k, dr in ((LDF_REG, _K51, _R51), (LDM_REG, _K66, _R66), (LD_REG, 1.0, 0.0)):
        for F0, A, P3 in reg:
            ka = (math.log(A[0] * k), A[1] + dr, A[2], A[3])
            k3 = (math.log(P3[0] * k), P3[1] + dr, P3[2], P3[3])
            keys.append((float(F0), ka))
            keys.append((F0 + 2.5, tuple(u + (v - u) / 0.75 for u, v in zip(ka, k3))))
    # the drawing leaves in register with the bust (L2): where its neck would be on 3681 (face 1.88 x larger there)
    keys.append((3681.0, (math.log(1.88), 0.0, 300.0, 846.0)))
    return Track(keys)


_L1 = _l1_track()
L1_BOX = (150.0, 590.0, 630.0, 1250.0)       # x, y, w, h of drawing L1 (both cels of s33_corridor_lend2: he leans)
L2_KEYS = [(3678.5, 0.73, -1.0, 300.0, 738.0), (3681.0, 1.0, 0.0, 330.0, 730.0), (3683.5, 1.2, 0.0, 410.0, 755.0),
           (3686.0, 2.1, 0.0, 538.0, 722.0)]
L3_KEYS = [(3683.5, 0.57, 0.0, 340.0, 762.0), (3686.0, 1.0, 0.0, 408.0, 728.0), (3688.5, 1.6, 0.0, 560.0, 710.0),
           (3691.0, 15.0, 0.0, 755.0, 640.0)]
L4_KEYS = [(3686.0, 0.098, 0.0, 407.0, 719.0), (3688.5, 0.157, 0.0, 558.2, 695.8), (3691.0, 1.0, 0.0, 755.0, 640.0),
           (3692.0, 1.93, 0.0, 885.0, 600.0), (3693.0, 2.13, 0.0, 870.0, 615.0), (3694.0, 2.2, 0.0, 870.0, 576.0),
           (3695.0, 2.2, 0.0, 855.0, 555.0), (3696.0, 2.2, 0.0, 850.0, 550.0)]
_L2 = _sim_track(L2_KEYS)
_L3 = _sim_track(L3_KEYS)
_L4 = _sim_track(L4_KEYS)


L_SHOWS = Track([(3582.0, 0.0), (3586.0, 0.15), (3592.0, 0.30), (3604.0, 0.38), (3612.0, 0.65), (3620.0, 1.0)])


def _l1_draw(cv):
    cv.translate(-L1_BOX[0], -L1_BOX[1])
    LN.l1(cv)


def l_far(c, f, ctx, over=False):
    if f >= 3681.0:
        return
    k_over = ramp(f, 3651.0, 3663.5)
    if over and k_over <= 0.0:
        return
    s = math.exp(_L1(f)[0])
    res = 0.5 if s < 0.3 else (1.0 if s < 0.7 else 2.0)
    img = ctx.cache(("s33l1", LN.l1_set(f)), L1_BOX[2], L1_BOX[3], _l1_draw, res=res)[0]      # far cel to 3648.5, near cel from 3651
    a = xfade(f, 3678.5, 3681.0)[0] * (k_over if over else 1.0) * float(L_SHOWS(f))
    if a <= 0.003:
        return
    c.save()
    place_sim(c, _L1, LN.L1_ANCHOR, f)
    bl = clamp(0.9 / s, 0.6, 3.0)
    with layer(c, a=a, blur=bl, bounds=(L1_BOX[0] - 12, L1_BOX[1] - 12, L1_BOX[0] + L1_BOX[2] + 12, L1_BOX[1] + L1_BOX[3] + 12)):
        draw_image(c, img, *L1_BOX)
    c.restore()


def l4_image(c, ctx):
    draw_image(c, ctx.cache("s33l4", W, H, LY.eye, res=2.0)[0], 0, 0, W, H)


# The bust and the head are ONE drawing with two typed keys (LH, s33_corridor_lhead.py: key A = 3681, key B = 3686, in
# head space = 3686 coordinates, anchor = the nostril).  LH_KEYS: (frame, scale, rot, where the nostril sits on screen);
# LH_T: the tween parameter (0 = key A, 1 = key B); LH_EA: how far the eyes show (they are still hidden on 3683.5).
LH_KEYS = [(3678.5, 0.3443, -1.0, 304.4, 759.2), (3681.0, 1.0 / LH.K, 0.0, 336.0, 759.0), (3683.5, 0.60, -10.0, 406.0, 786.0),
           (3686.0, 1.0, 0.0, 565.0, 786.0), (3688.5, 1.6, -8.0, 823.5, 766.8), (3691.0, 10.2, 0.0, 2367.0, 1323.0)]
_LH = _sim_track(LH_KEYS)
LH_T = Track([(3681.0, 0.0), (3683.5, 0.5), (3686.0, 1.0)])
LH_EA = Track([(3683.5, 0.0), (3686.0, 1.0)])


LH_BOX = (-60.0, 170.0, 1320.0, 950.0)        # x, y, w, h of key B in head space (kept as an image from 3686 on)


def _lh_draw(cv):
    cv.translate(-LH_BOX[0], -LH_BOX[1])
    LH.head(cv, 1.0, ea=1.0)


def l_near(c, f, ctx):
    """The bust / head (drawing LH, two keys) and the eye (L4) of the final whip, over the tilted view."""
    if f <= 3678.5:
        return
    dk = ramp(f, 3680.0, 3688.0, 0.0, 0.92)            # the tunnel behind him goes dark as the camera closes in
    if dk > 0.0:
        c.drawPaint(paint("#020305", a=dk))
    a = xfade(f, 3678.5, 3681.0)[1] * xfade(f, 3688.5, 3691.0)[0]
    if a > 0.0:
        with layer(c, a=a, blur=1.0 + (5.0 if WHIP_MIX else 1.5) * ramp(f, 3686.0, 3688.5) + 14.0 * ramp(f, 3688.5, 3690.5)):
            c.save()
            place_sim(c, _LH, LH.ANCHOR, f)
            if f >= 3686.0:          # key B itself: one image, zoomed
                draw_image(c, ctx.cache("s33lh1", LH_BOX[2], LH_BOX[3], _lh_draw, res=2.0)[0], *LH_BOX)
            else:
                LH.head(c, float(LH_T(f)), ea=float(LH_EA(f)))
            c.restore()
    a4 = xfade(f, 3688.5, 3691.0)[1]
    if a4 > 0.0:
        _key_layer(c, f, _L4, LY.ANCHOR, lambda cc: l4_image(cc, ctx), a=a4, feather=(200, 160, 200, 160), blur=0.8)


TILT_DK = Track([(3651.0, 0.0), (3656.0, 0.12), (3661.0, 0.27), (3676.0, 0.36)])
TILT_VIG = 0.15


def tilt_figures(c, f, ctx):
    l_far(c, f, ctx)
    light_back(c, f, ctx)


def draw_tilt(c, f, ctx, figures=True, cam=None):
    TV.view(c, ctx, f=f, figures=(lambda cc: tilt_figures(cc, f, ctx)) if figures else None, **(cam_tilt(f) if cam is None else cam))


FIT_DRAW["lkback"] = lambda c: LK.back(c)
FIT_BG["lkback"] = lambda c, f: draw_tilt(c, f, get_fit_ctx(), figures=False)
FIT_INFO["lkback"] = (LK.ANCHOR, LK.BOX)


_BGZ = {}


WHIP_MIX = True
_W_A = {1: (0.0, 2.5, 0.70), 2: (2.5, 2.5, 0.0), 3: (2.5, 5.0, 0.32), 4: (2.5, 5.0, 0.76)}
_W_B = {1: (0.0, 2.5, 0.63), 2: (2.5, 2.5, 0.0), 3: (2.5, 5.0, 0.25), 4: (2.5, 5.0, 0.50)}
_WHIPS = ((3519, 3545, 3516, _W_A), (3682, 3690, 3681, _W_B))      # first and last mixed frame, a sharp frame, shares


_TILT_A = {4: (-1, 2, 0.26), 0: (-2, 1, 0.73)}       # frame % 5 -> (picture before, picture after, share), .. 3631
_TILT_B = {4: (-1, 2, 0.28), 0: (-2, 1, 0.52)}       # 3634 ..
TILT_MIX = False
_TILT_ONE = {3632: (3631.0, 3633.0, 0.6)}


def _whip_mix(f):
    """Frame -> (source time A, source time B, share of B) inside a whip zoom or the tilted views, else None."""
    if f != math.floor(f):
        return None
    if 3549 <= f <= 3680:
        if int(f) in _TILT_ONE:
            return _TILT_ONE[int(f)]
        if not TILT_MIX:
            return None
        m = (_TILT_A if f <= 3631 else _TILT_B).get(int(f) % 5)
        return None if m is None else (f + m[0], f + m[1], m[2])
    if not WHIP_MIX:
        return None
    for lo, hi, f0, tab in _WHIPS:
        if lo <= f <= hi:
            j = int(f - f0) % 5
            if j == 0:
                return None
            a, b, w = tab[j]
            return f - j + a, f - j + b, w
    return None


def draw(c, f, ctx):
    mix = _whip_mix(f)
    if mix is None:
        _draw1(c, f, ctx)
        return
    fa, fb, w = mix
    _draw1(c, fa, ctx)
    if w > 0.0:
        with layer(c, a=w):
            c.drawColor(skia.Color(0, 0, 0))
            _draw1(c, fb, ctx)


def _draw1(c, f, ctx):
    if f >= 3546:
        draw_tilt(c, f, ctx)
        dk = float(TILT_DK(f))                             # the tunnel sinks into the dark as the camera rises
        if dk > 0.0:
            c.drawPaint(paint(shader=lin((0, 0), (W, H), [col("#030404", 0.25 * dk), col("#030404", dk), col("#030404", dk)],
                                         [0.0, 0.35, 1.0])))
        l_far(c, f, ctx, over=True)
        light_back(c, f, ctx, over=True)
        fx.vignette(c, TILT_VIG, inner=0.5, outer=1.1)
        l_near(c, f, ctx)
        return
    if f < 3531.0:                 # (from 3531 on the face fills the frame)
        if f > 3518.5:             # whip zoom: the tunnel behind the head is drawn once per frame, not per sub-frame
            fi = math.floor(f + 0.5)
            key = (fi, ctx.scale)
            if _BGZ.get("key") != key:
                _BGZ["key"] = key
                surf = new_surface(ctx.w, ctx.h)
                cv = surf.getCanvas()
                cv.scale(ctx.w / float(W), ctx.h / float(H))
                BG.tunnel(cv, **cam_front(fi))
                _BGZ["img"] = surf.makeImageSnapshot()
            draw_image(c, _BGZ["img"], 0, 0, W, H)
        else:
            BG.tunnel(c, **cam_front(f))
        light_far(c, f)
        l_section_a(c, f)
    light_section(c, f, ctx)
    vg = ramp(f, 3521.0, 3531.0, 0.55, 0.0)
    if vg > 0.0:
        fx.vignette(c, vg, inner=0.35, outer=1.0)


def mblur(f):
    if 3518 < f < 3546 and (f - 3516) % 5 != 0:
        if WHIP_MIX:
            return None         # sharp pictures and mixtures of them (see _whip_mix)
        return (24, 1.2)        # many sub-frames over a wide shutter: one smooth zoom blur (4 / 8 sub-frames,
        #                         and the three-frame blend, showed as ghost copies of the eye)
    if 3681 < f < 3692 and (f - 3681) % 5 != 0:        # the last whip, into L's eye (same shutter as before, more
        if WHIP_MIX:                                   # sub-frames: the typed head's lines ghosted with 4 / 8)
            return None
        return (12, 0.8) if f > 3688 else (8, 0.6)
    return None


def tsmear(f):
    """not used here: on the whip zoom into the eye the three-frame blend showed as three copies of the eye;
    mblur() does the spreading there with one wide many-sample blur"""
    return False
