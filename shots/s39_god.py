"""Shot 39 (frames 4241..4575): white flash, fade in on Light (white shirt) before a painterly mass of flame wings and the dark creature; long pull back to his full standing figure with open arms; fade to white. forearms from 4400, hands from 4430, trousers from 4466, the painting behind him from 4470."""
import math

from dn import *
import skia

from .s39_god_head6 import draw_face, draw_top
from .s39_god_fig import draw_chest, draw_chest_shade, draw_torso
from .s39_god_low import draw_low_shirt, draw_hands, draw_legs
from .s39_god_back import MX, MY, BW, BH
from .s39_god_paint import draw_back2


WHITE = (253, 251, 254)
REL = (2.9376, -1857.2, -67.0)          # wide-key (4470) coords -> close-key (4320) screen coords

FIG20_AT = {
    4262: (1.5495, -527.1, -18.0), 4270: (1.4899, -469.7, -18.1), 4280: (1.3747, -359.5, -12.8),
    4290: (1.2701, -259.6, -8.0), 4300: (1.1727, -166.0, -3.1), 4310: (1.0829, -79.6, -1.9),
    4320: (1.0, 0.0, 0.0), 4330: (0.9231, 73.4, 2.9), 4340: (0.8515, 142.3, 5.5), 4350: (0.7848, 206.1, 7.0),
    4360: (0.7239, 264.5, 9.1), 4370: (0.6675, 318.6, 9.9),
}
FIG70_AT = {
    4380: (1.8110, -777.5, -29.6), 4390: (1.6728, -644.7, -24.2), 4400: (1.5458, -523.3, -18.2),
    4410: (1.4343, -416.5, -14.5), 4420: (1.3364, -322.5, -10.7), 4430: (1.2476, -237.3, -9.1),
    4440: (1.1716, -164.8, -4.5), 4450: (1.1048, -100.5, -3.0), 4460: (1.0448, -42.9, 0.1),
    4470: (1.0, 0.0, 0.0), 4480: (0.9617, 36.4, 3.7), 4490: (0.9329, 64.1, 3.3), 4500: (0.9090, 87.1, 4.1),
    4510: (0.8958, 99.9, 4.3), 4520: (0.8881, 107.1, 5.3), 4530: (0.8868, 108.4, 5.7), 4575: (0.8868, 108.4, 5.7),
}
BG70_AT = {
    4330: (2.0193, -978.6, -31.7), 4340: (1.8990, -861.9, -26.0), 4350: (1.7877, -755.7, -22.4),
    4360: (1.6836, -655.5, -17.5), 4370: (1.5903, -566.0, -16.4), 4380: (1.5041, -483.8, -13.1),
    4390: (1.4241, -406.2, -10.9), 4400: (1.3506, -336.4, -8.1), 4410: (1.2835, -272.0, -6.8),
    4420: (1.2217, -212.4, -4.1), 4430: (1.1660, -159.0, -4.2), 4440: (1.1165, -112.1, -1.1),
    4450: (1.0713, -68.4, -0.3), 4460: (1.0331, -31.8, 0.1), 4470: (1.0, 0.0, 0.0), 4480: (0.9716, 26.7, 2.7),
    4490: (0.9495, 48.0, 2.0), 4500: (0.9313, 65.7, 2.3), 4510: (0.9204, 76.4, 2.4), 4520: (0.9154, 81.0, 2.8),
    4530: (0.9145, 81.9, 3.2), 4575: (0.9145, 81.9, 3.2),
}
ZOOM_C = (959.0, 35.0)                  # the screen point the zoom holds still
BG_RATIO0 = 0.72                        # background log-scale / figure log-scale before 4330


def _fig_keys():
    ks = {}
    for f, (s, tx, ty) in FIG20_AT.items():
        ks[f] = (s * REL[0], s * REL[1] + tx, s * REL[2] + ty)
    ks.update(FIG70_AT)
    f0 = min(ks)
    s0, tx0, ty0 = ks[f0]
    for f in range(4241, f0, 7):
        s = s0 * math.exp(0.0080 * (f0 - f))
        ks[f] = (s, tx0 + (s0 - s) * ZOOM_C[0], ty0 + (s0 - s) * ZOOM_C[1])
    return [(f, v[0], 0, v[1], v[2]) for f, v in sorted(ks.items())]


CAM = Cam(_fig_keys())                  # Light, in wide-key (4470) coordinates


def _bg_keys():
    ks = dict(BG70_AT)
    f0 = min(ks)
    s0, tx0, ty0 = ks[f0]
    sf0 = CAM.params(f0)[0]
    for f in range(4241, f0, 10):
        s = s0 * math.exp(BG_RATIO0 * math.log(CAM.params(f)[0] / sf0))
        ks[f] = (s, tx0 + (s0 - s) * ZOOM_C[0], ty0 + (s0 - s) * ZOOM_C[1])
    return [(f, v[0], 0, v[1], v[2]) for f, v in sorted(ks.items())]


BGCAM = Cam(_bg_keys())                 # the painting behind him, in its 4470 coordinates


def _jud(f):
    return judder(f, 2) if f <= 4380.0 else judder(f, 4)

def fig_m(f, key):
    """matrix that places figure art typed in the screen coordinates of frame `key` at frame f"""
    return key_matrix(CAM, _jud(f), key)


def bg_m(f, key=4470):
    return key_matrix(BGCAM, _jud(f), key)


BG_BLUR = Track([(4241, 3.2), (4320, 2.8), (4360, 2.4), (4400, 2.1), (4440, 1.9), (4470, 1.8), (4490, 1.6)])


def _bg_image(ctx):
    return ctx.cache("s39_back2", BW, BH, lambda cv: (cv.translate(MX, MY), draw_back2(cv)), res=1.5)


def draw_bg(c, f, ctx):
    """the painting, out of focus: drawn small in proportion to the blur, blurred there and enlarged again
    (a full-frame blurred layer cost about a second per frame at 1080p)"""
    img, ppa = _bg_image(ctx)
    sig = BG_BLUR(f) * ctx.scale                    # blur in output pixels
    k = max(1.0, min(8.0, sig / 1.3))
    w, h = max(2, int(round(ctx.w / k))), max(2, int(round(ctx.h / k)))
    sg = sig * w / float(ctx.w)                     # the same blur in the small picture's pixels
    m = int(math.ceil(3 * sg)) + 2                  # margin, so the blur never reads past the picture's edge
    s1 = new_surface(w + 2 * m, h + 2 * m)
    cv = s1.getCanvas()
    cv.translate(m, m)
    cv.scale(w / 1920.0, h / 1080.0)
    with xf(cv, m=bg_m(f, 4470)):
        draw_image(cv, img, -MX, -MY, BW, BH)
    s2 = new_surface(w + 2 * m, h + 2 * m)
    p = skia.Paint()
    p.setImageFilter(skia.ImageFilters.Blur(sg, sg))
    s2.getCanvas().drawImage(s1.makeImageSnapshot(), 0, 0, skia.SamplingOptions(), p)
    c.drawImageRect(s2.makeImageSnapshot(), skia.Rect.MakeXYWH(m, m, w, h), skia.Rect.MakeWH(1920, 1080),
                    skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())


FADE_IN = Track([(4241, 1.000), (4242, 1.000), (4243, 0.998), (4244, 0.993), (4245, 0.971), (4246, 0.960),
                 (4247, 0.946), (4248, 0.944), (4249, 0.937), (4250, 0.924), (4251, 0.918), (4252, 0.895),
                 (4253, 0.888), (4254, 0.858), (4255, 0.844), (4256, 0.833), (4257, 0.813), (4258, 0.807),
                 (4259, 0.782), (4260, 0.776), (4261, 0.761), (4262, 0.738), (4263, 0.726), (4264, 0.705),
                 (4265, 0.703), (4266, 0.684), (4267, 0.662), (4268, 0.660), (4269, 0.654), (4270, 0.648),
                 (4271, 0.632), (4272, 0.619), (4273, 0.611), (4274, 0.598), (4275, 0.586), (4276, 0.568),
                 (4277, 0.546), (4278, 0.531), (4279, 0.510), (4280, 0.503), (4281, 0.490), (4282, 0.472),
                 (4283, 0.467), (4284, 0.444), (4285, 0.438), (4286, 0.417), (4287, 0.392), (4288, 0.386),
                 (4289, 0.376), (4290, 0.365), (4291, 0.341), (4292, 0.323), (4293, 0.318), (4294, 0.308),
                 (4295, 0.297), (4296, 0.272), (4297, 0.257), (4298, 0.249), (4299, 0.232), (4300, 0.222),
                 (4301, 0.197), (4302, 0.183), (4303, 0.180), (4304, 0.165), (4305, 0.158), (4306, 0.134),
                 (4307, 0.120), (4308, 0.109), (4309, 0.095), (4310, 0.087), (4311, 0.069), (4312, 0.053),
                 (4313, 0.041), (4314, 0.022), (4315, 0.017), (4316, 0.000), (4317, 0.0)])
FADE_OUT = Track([(4470, 0.0), (4478, 0.03), (4490, 0.15), (4500, 0.26), (4510, 0.38), (4520, 0.47),
                  (4530, 0.59), (4540, 0.69), (4550, 0.80), (4560, 0.89), (4566, 0.93), (4572, 1.0)])


def white_k(f):
    return max(FADE_IN(f) if f < 4320 else 0.0, FADE_OUT(f) if f > 4470 else 0.0)


# the 4360 torso drawing ends at that frame's bottom edge: it fades out over y 1000..1056 (4360 coords) and the
# 4400 drawing of the lower shirt carries on underneath
TORSO_FADE = lin((0, 1000), (0, 1056), ["#ffffffff", "#ffffff00"])


_PICS = {}


def _pic(key, fn):
    """the figure never changes: each part is recorded once as a Skia picture (vector, so it stays sharp at
    every zoom) and replayed under the camera; building the tapered strokes in Python every frame cost ~2.5 s"""
    if key not in _PICS:
        rec = skia.PictureRecorder()
        fn(rec.beginRecording(skia.Rect.MakeLTRB(-600, -600, 2600, 1900)))
        _PICS[key] = rec.finishRecordingAsPicture()
    return _PICS[key]


def _torso(cv):
    # above y 1000 the drawing is opaque; only the 60 px fade band needs an offscreen layer
    with clip(cv, rect(300, 300, 1300, 701)):
        draw_torso(cv)
    with layer(cv, bounds=(300, 1000, 1600, 1062)):
        with clip(cv, rect(300, 1000, 1300, 62)):
            draw_torso(cv)
        fill(cv, rect(300, 990, 1300, 80), shader=TORSO_FADE, blend="dstin")


def draw_figure(c, f):
    m20, m60 = fig_m(f, 4320), fig_m(f, 4360)
    with xf(c, m=fig_m(f, 4466)):
        c.drawPicture(_pic("legs", draw_legs))
    with xf(c, m=fig_m(f, 4400)):
        c.drawPicture(_pic("low", draw_low_shirt))
    with xf(c, m=fig_m(f, 4430)):
        c.drawPicture(_pic("hands", draw_hands))
    with xf(c, m=m60):
        c.drawPicture(_pic("chest", draw_chest))
    with xf(c, m=m20):
        c.drawPicture(_pic("face", draw_face))
    with xf(c, m=m60):
        c.drawPicture(_pic("chest_shade", draw_chest_shade))
        c.drawPicture(_pic("torso", _torso))
    with xf(c, m=m20):
        c.drawPicture(_pic("top", draw_top))


BG_VEIL = Track([(4400, 0.09), (4470, 0.165)])
VEIL_V, VEIL_K400 = 245.0, 0.09


def _veil_filter(f):
    k = float(BG_VEIL(min(max(f, 4400.0), 4470.0)))
    sc = (1.0 - k) / (1.0 - VEIL_K400)
    o = VEIL_V * (k - VEIL_K400 * sc) / 255.0
    return skia.ColorFilters.Matrix([sc, 0, 0, 0, o, 0, sc, 0, 0, o, 0, 0, sc, 0, o, 0, 0, 0, 1, 0])


def draw(c, f, ctx):
    k = white_k(f)
    if k >= 0.999:
        c.drawPaint(paint(WHITE))
        return
    # the painting alone (not the figure) lightens slowly before the fade: see BG_VEIL
    c.saveLayer(None, skia.Paint(ColorFilter=_veil_filter(f)))
    draw_bg(c, f, ctx)
    c.restore()
    draw_figure(c, f)
    if k > 0:
        c.drawPaint(paint(WHITE, a=k))


SOFT_IN = Track([(4241, 5.0), (4250, 4.0), (4258, 2.2), (4266, 1.0), (4272, 0.7)])


def post(rgb, f, ctx):
    return fx.soften(rgb, ctx, SOFT_IN(f) if f < 4272 else 0.7)
