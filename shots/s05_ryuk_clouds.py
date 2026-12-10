"""pillar and Ryuk and to his right, with soft photographic cloud texture ... lozenge blobs with clean edges, confined to the upper-left third; everything right of the tall pillar is a static flat gradient; the sky is nearly still on every fourth frame, so it stutters." * phase correlation of the sky between frames 1 and 5 apart (left sky, right sky, the gap between pillar and Ryuk): no common shift beyond the camera's own (peaks 0.02..0.10): the cloud does not travel, it CHANGES SHAPE in place. So: still noise pictures that turn into one another, no wind; * the change per frame follows the camera's five-frame pattern (big, big, small, middle, small): the field is evaluated on the shot's judder clock (the caller passes that time); 168,166,75, 208,209,88 and the glare 242,237,140: the five stops of RAMP. Generated, not drawn: every still noise picture is a grid of seeded random numbers enlarged smoothly (three sizes added); two chains of such pictures (large masses, small billows) each turn from one picture into the next with cos / sin weights, which keeps the contrast even through the change. A typed brightness field (BIAS) puts the glare at the top right of the tall pillar and the olive dark in the lower left and the far upper right corner."""
import math

import dn  # noqa: F401
from dn import *
import numpy as np
import scipy.ndimage as ndi

Q = 4                                   # the field is kept at a quarter of the background layer's size
BGX, BGY, BGW, BGH = -260, -220, 2440, 1520
FW, FH = BGW // Q, BGH // Q

RAMP = [(0.00, (63, 62, 24)), (0.28, (113, 113, 54)), (0.52, (168, 166, 75)), (0.74, (208, 209, 88)),
        (1.00, (244, 239, 146))]
P_LARGE, P_SMALL = 6.5, 3.5             # frames for one picture of a chain to turn into the next
CELL_LARGE, CELL_SMALL = 84.0, 30.0     # grid spacing of the random numbers (field px; x 4 = picture px)
G_LARGE, G_SMALL = 0.44, 0.14           # strength of the two chains
CONTRAST = 1.9
SOFT = 2.2
# (first try, same day: cells 46 / 15, contrast 2.6, no blur: hard-edged two-tone blotches, "camouflage")
_FIELDS = {}


def _still(chain, k, cell):
    """one still noise picture with zero mean and unit spread (seeded: the same on every frame and machine)"""
    key = (chain, k)
    if key not in _FIELDS:
        r = rng_for("s05cloud", chain, k)
        out = np.zeros((FH, FW), np.float32)
        amp, c = 1.0, float(cell)
        for _ in range(3):
            gh, gw = int(FH / c) + 5, int(FW / c) + 5
            g = r.normal(0.0, 1.0, (gh, gw)).astype(np.float32)
            z = ndi.zoom(g, c, order=3)
            o = int(c)
            out += amp * z[o:o + FH, o:o + FW]
            amp *= 0.5
            c *= 0.5
        out -= out.mean()
        out /= (out.std() + 1e-6)
        if len(_FIELDS) > 24:
            _FIELDS.clear()
        _FIELDS[key] = out
    return _FIELDS[key]


def _chain(chain, t, period, cell):
    u = t / period
    k = int(math.floor(u))
    th = (u - k) * 0.5 * math.pi
    return math.cos(th) * _still(chain, k, cell) + math.sin(th) * _still(chain, k + 1, cell)


def _bias():
    if "bias" not in _FIELDS:
        ys, xs = np.mgrid[0:FH, 0:FW].astype(np.float32)
        x, y = xs * Q + BGX, ys * Q + BGY
        d = np.hypot((x - 1230.0) / 1500.0, (y + 60.0) / 1100.0)
        b = 0.445 - 0.58 * d            # (0.40 first: the built shot read 4 levels dark overall)
        b -= 0.22 * np.clip((x - 1750.0) / 350.0, 0.0, 1.0) * np.clip((500.0 - y) / 500.0, 0.0, 1.0)
        _FIELDS["bias"] = b.astype(np.float32)
    return _FIELDS["bias"]


def cloud_image(t):
    """the cloud picture at (judder) time t: skia image, FW x FH, to be drawn over BGX, BGY, BGW, BGH"""
    u = max(0.0, t - 167.0)
    t = 167.0 + 0.85 * u + 0.65 * u * u / 128.0
    v = G_LARGE * _chain("L", t, P_LARGE, CELL_LARGE) + G_SMALL * _chain("S", t + 3.0, P_SMALL, CELL_SMALL)
    # the side of every mass that faces the light (upper right) is a little brighter
    lit = v - np.roll(np.roll(v, 3, axis=0), -3, axis=1)
    s = 0.5 + CONTRAST * (v + 0.35 * lit) * 0.5 + _bias()
    s = ndi.gaussian_filter(s, SOFT)
    s = np.clip(s, 0.0, 1.0)
    pos = [p for p, _ in RAMP]
    rgb = np.dstack([np.interp(s, pos, [col[i] for _, col in RAMP]) for i in range(3)])
    return from_np(np.clip(rgb, 0, 255).astype(np.uint8))


def draw_clouds(c, t, m, a=1.0):
    """draw the cloud field under camera matrix m"""
    with xf(c, m=m):
        draw_image(c, cloud_image(t), BGX, BGY, BGW, BGH, a=a, cubic=False)
