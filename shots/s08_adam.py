"""Shot 8 (frames 327-454): the "Creation of Adam" painting (Light lower left reaches up to Ryuk upper right, the red apple between their hands) under a slow pull-back. Drawn by hand in code from frames 330 / 370 / 400 / 440 / 454."""
import math

from dn import *
import numpy as np
import skia
from scipy import ndimage as ndi

from .s08_adam_base import *
from .s08_adam_base import _undist
from .s08_adam_fans import upper_fan, lower_fan, vines
from .s08_adam_ryuk import ryuk_back, ryuk_claws, ryuk_ruff, ryuk_head
from .s08_adam_apple import apple, apple_glow, ryuk_arm
from .s08_adam_rhand import ryuk_hand
from .s08_adam_light import light_head, light_neck
from .s08_adam_lhand import light_hand, light_chain
from .s08_adam_lbody import light_body, light_sleeve, light_sleeve_left, light_shade
from .s08_adam_bg import paper, beams, finish
from .s08_adam_masses import masses_right, masses_under, masses_left
from .s08_adam_wc import wander
from .s08_adam_light2 import light_marks, left_forms, masses_marks
from .s08_adam_ryuk2 import ryuk_head2, ryuk_marks, ryuk_claws2
from .s08_adam_ll import ll_left, ll_upper, ll_behind, ll_under
from .s08_adam_sky import sky_ul
from .s08_adam_ryuk3 import ryuk3
from .s08_adam_ryuk4 import ryuk4_arm, ryuk4_body, ryuk4_ruff, ryuk4_head
from .s08_adam_ryuk5 import ryuk5_claws, ryuk5_ruff, ryuk5_head
from .s08_adam_ryuk7 import ryuk6_back, ryuk6_roots, ryuk7_arm, ryuk7_body, ryuk7_ruff, ryuk7_head
from .s08_adam_fans2 import fan_boards, fan_ink
from .s08_adam_lhead3 import light_head3, light_far_sleeve
from .s08_adam_light4 import light4_marks, light4_chest, light4_head
from .s08_adam_lhead5 import light5_head
from .s08_adam_lbody3 import ll3_left, ll3_upper, ll3_behind, ll3_under, lb3_trousers, lb3_shirt, lb3_sleeve
from .s08_adam_fans3 import upper_fan3, vines3, lower_fan3
from . import s08_adam_ryuk as _ryuk_mod

_ryuk_mod.FAN3 = True
_ryuk_mod.LFAN3 = True

LAYERS = ("paper", "sky_ul", "upper_fan3", "lower_fan3", "ryuk6_back", "vines3", "ryuk6_roots", "ryuk7_arm", "ryuk7_body", "ryuk7_ruff", "ryuk7_head",
          "apple_glow", "apple", "ryuk_hand", "ll3_left", "ll3_upper", "ll3_behind", "ll3_under", "lb3_trousers",
          "lb3_shirt", "lb3_sleeve", "light5_head", "light_chain",
          "light_hand", "beams")


def art(c, only=None):
    g = globals()
    for name in LAYERS:
        if only is None or name in only:
            g[name](c)


def art_pixels(w, h, m, x0, y0, ppa, only=None):
    """The painting for a w x h pixel window (m = art -> pixel matrix; pixel (0, 0) is art point x0, y0; ppa = pixels
    per art px): drawn soft, then every edge wanders a little (s08_adam_wc.wander).  Returns a skia.Image."""
    s = new_surface(w, h)
    cv = s.getCanvas()
    cv.clear(0xFF0B0910)
    cv.concat(m)
    with layer(cv, blur=0.32):
        art(cv, only)
    return from_np(wander(to_np(s), x0, y0, ppa))


def _art_cache(c):
    ppa = c.getTotalMatrix().getScaleX()
    w, h = int(math.ceil(AW * ppa)), int(math.ceil(AH * ppa))
    m = skia.Matrix.Scale(ppa, ppa)
    m.preTranslate(MARG, MARG)
    img = art_pixels(w, h, m, -MARG, -MARG, ppa)
    c.save()
    c.resetMatrix()
    c.drawImage(img, 0, 0)
    c.restore()
    c.translate(MARG, MARG)
    finish(c)


def draw(c, f, ctx):
    img, _ = ctx.cache("s08_art", AW, AH, _art_cache, res=RES)
    s = math.exp(ZOOM(judder(f, 3) if f <= 376.0 else judder(f, 0))) * PRE
    c.drawPaint(paint("#0b0910"))
    with xf(c, m=sim_matrix(s, 0.0, CX * (1 - s), CY * (1 - s))):
        draw_image(c, img, -MARG, -MARG, AW, AH)


VIG_R0, VIG_R1, VIG_CORNER = 0.45, 1.42, 0.33
_POST = {}


def _post_tables(w, h):
    key = (w, h)
    if key not in _POST:
        k = w / 1920.0
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float64)
        px, py = (xx + 0.5) / k, (yy + 0.5) / k
        qx, qy = _undist(px, py)
        sx = (CX + PRE * (qx - CX)) * k - 0.5
        sy = (CY + PRE * (qy - CY)) * k - 0.5
        rho = np.hypot((px - 960.0) / 960.0, (py - 540.0) / 540.0)
        t = np.clip((rho - VIG_R0) / (VIG_R1 - VIG_R0), 0.0, 1.0)
        vig = (1.0 - (1.0 - VIG_CORNER) * t * t * (3.0 - 2.0 * t)).astype(np.float32)
        _POST[key] = (np.stack([sy, sx]).astype(np.float32), vig)
    return _POST[key]


def post(rgb, f, ctx):
    h, w = rgb.shape[:2]
    coords, vig = _post_tables(w, h)
    out = np.empty((h, w, 3), np.float32)
    for i in range(3):
        out[..., i] = ndi.map_coordinates(rgb[..., i].astype(np.float32), coords, order=1, mode="nearest")
    out *= vig[..., None]
    # the top of the painting is out of focus (TOP_SOFT below)
    s = float(TOP_SOFT(f)) * (h / 1080.0)
    if s > 0.05:
        yy = np.arange(h, dtype=np.float32) * (1080.0 / h)
        wy = np.clip((TOP_SOFT_Y[1] - yy) / (TOP_SOFT_Y[1] - TOP_SOFT_Y[0]), 0.0, 1.0)
        wy = (wy * wy * (3.0 - 2.0 * wy))[:, None, None]
        out = out + (ndi.gaussian_filter(out, (s, s, 0)) - out) * wy
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


TOP_SOFT = Track([(327, 1.9), (335, 1.8), (365, 1.5), (400, 1.1), (425, 1.05), (454, 0.9)])
TOP_SOFT_Y = (150.0, 480.0)
