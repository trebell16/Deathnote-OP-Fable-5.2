"""The eroded letter edge of the DEATH NOTE logo seen very large (shot s11_title, the opening 768..828). The logo outlines of s11_title_logo.py were typed off the hold (logo scale 1.0), a point every 4-5 px, and are smooth curves. 1-2 logo px deep every 4-12 px, and dark eroded pits in the letter beside the edge. This module roughens the WOBBLE (seeded value noise along the arc length), SCALLOP (the same folded: round lobes, cusps between them) and BITES (rounded notches at seeded places, most into the letter, a few bumps). holes()   : the eroded holes of a letter: the typed specks of s11_title_logo (60 % size, outlines roughened) and PITS, a few small seeded holes 1.5-4.5 px inside the edge. of this file): the end of the T, the T bar's lower edge, the H's left edge, a lobe of the gap. Everything is in LOGO coordinates and depends only on the letter's name, so it is the same on every frame and scales with the camera. k (0..1) scales the roughness; s11_title lets it run out 808..828 (EROSION), where the white glow swallows the letter edge and the smooth typed outline takes over again."""
import math

import numpy as np
import skia
from dn import *

from . import s11_title_logo as LG

STEP = 0.3                                        # spacing of the outline samples, logo px
WOBBLE = ((0.9, 13.0), (0.2, 2.9))                # (amplitude, wavelength) of the smooth edge wobble, logo px
SCALLOP = (0.65, 7.0)                             # rounded lobes with cusps between them
BITE_EVERY = 17.0                                 # one notch about every so many px of outline
BITE_DEPTH = 2.0                                  # deepest notch, logo px
BITE_WIDTH = 1.9                                  # its half-width along the outline
SPECK_SIZE = 0.6                                  # the typed specks are the holes of the dark hold logo; in the
PIT_EVERY = 34.0                                  # one seeded pit about every so many px of outline
SPECK_WOBBLE = 0.22                               # roughness of a typed speck's outline (fraction of its size)


def _noise1(s, total, lam, *key):
    """smooth seeded noise (-1..1) along a closed outline: s = arc length of each sample, lam = wavelength"""
    n = max(3, int(round(total / lam)))
    v = rng_for("s11open", lam, *key).uniform(-1.0, 1.0, n)
    u = s / total * n
    i = np.floor(u).astype(int) % n
    t = u - np.floor(u)
    t = t * t * (3.0 - 2.0 * t)
    return v[i] * (1.0 - t) + v[(i + 1) % n] * t


def _frame(spec):
    """samples of the closed typed outline: (points, outward unit normals, arc length, total length)"""
    xy, _ = sample_spline(spec, closed=True, step=STEP)
    if len(xy) > 2 and np.hypot(*(xy[-1] - xy[0])) < 1e-6:
        xy = xy[:-1]
    d = np.roll(xy, -1, 0) - np.roll(xy, 1, 0)
    for _ in range(2):                            # soften the tangent a little so sharp corners do not fold
        d = 0.25 * np.roll(d, 1, 0) + 0.5 * d + 0.25 * np.roll(d, -1, 0)
    t = d / np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-9)[:, None]
    nrm = np.stack([t[:, 1], -t[:, 0]], 1)
    x, y = xy[:, 0], xy[:, 1]
    if 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)) < 0.0:
        nrm = -nrm
    seg = np.hypot(*(np.roll(xy, -1, 0) - xy).T)
    s = np.concatenate([[0.0], np.cumsum(seg)[:-1]])
    return xy, nrm, s, float(seg.sum())


def _push(s, total, *key):
    """how far each outline sample is pushed outward (logo px): wobble + notches"""
    d = np.zeros_like(s)
    for amp, lam in WOBBLE:
        d += amp * _noise1(s, total, lam, *key)
    d += SCALLOP[0] * (1.0 - 2.0 * np.abs(_noise1(s, total, SCALLOP[1], "sc", *key)))
    rng = rng_for("s11bite", *key)
    n = max(1, int(total / BITE_EVERY))
    for j in range(n):
        s0 = (j + rng.uniform(0.1, 0.9)) * total / n
        dep = BITE_DEPTH * rng.uniform(0.35, 1.0)
        if rng.rand() < 0.72:
            dep = -dep                            # a bite into the letter
        else:
            dep *= 0.6                            # a bump
        w = BITE_WIDTH * rng.uniform(0.6, 1.5)
        x = (s - s0 + 0.5 * total) % total - 0.5 * total
        d += dep * np.exp(-(x / w) ** 2)
    return d


def _poly(p, xy):
    p.addPoly([skia.Point(float(a), float(b)) for a, b in xy], True)


_FRAMES = {}


def _outline(name, kind, i, spec):
    key = (name, kind, i)
    if key not in _FRAMES:
        xy, nrm, s, total = _frame(spec)
        _FRAMES[key] = (xy, nrm, _push(s, total, name, kind, i), s, total)
    return _FRAMES[key]


_SHAPES = {}


def shape(name, k=1.0):
    """the letter with its roughened edge (k = 1: full roughness, 0: the smooth typed outline)"""
    k = round(float(k), 3)
    key = (name, k)
    if key not in _SHAPES:
        if len(_SHAPES) > 60:
            _SHAPES.clear()
        L = LG.LETTERS[name]
        p = skia.Path()
        for kind in ("outer", "holes"):
            for i, spec in enumerate(L.get(kind, [])):
                xy, nrm, d, _, _ = _outline(name, kind, i, spec)
                _poly(p, xy + nrm * (d * k)[:, None])
        if L.get("holes"):
            p.setFillType(skia.PathFillType.kEvenOdd)
        _SHAPES[key] = p
    return _SHAPES[key]


def _blob(cx, cy, rx, ry, rot, rough, *key):
    """a rough-edged blob: an ellipse whose radius wanders by `rough` (seeded)"""
    m = 40
    a = np.arange(m) * (2.0 * math.pi / m)
    r = 1.0 + rough * (_noise1(a, 2.0 * math.pi, 2.0 * math.pi / 5.0, "b5", *key)
                       + 0.6 * _noise1(a, 2.0 * math.pi, 2.0 * math.pi / 11.0, "b11", *key))
    x, y = rx * r * np.cos(a), ry * r * np.sin(a)
    cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    p = skia.Path()
    _poly(p, np.stack([cx + x * cr - y * sr, cy + x * sr + y * cr], 1))
    return p


_HOLES = {}


def holes(name):
    """[(path, opacity)]: the eroded holes of a letter: its typed specks, roughened, and a few seeded pits"""
    if name not in _HOLES:
        out = []
        L = LG.LETTERS[name]
        for i, sp in enumerate(L.get("specks", [])):
            if isinstance(sp[0], str):
                xy, nrm, s, total = _frame(sp[0])
                d = 0.45 * _noise1(s, total, 3.1, name, "sp", i) + 0.25 * _noise1(s, total, 1.6, name, "sq", i)
                q = xy + nrm * d[:, None]
                cen = q.mean(0)
                p = skia.Path()
                _poly(p, cen + (q - cen) * SPECK_SIZE)
                out.append((p, sp[1]))
            else:
                x, y, rx, ry, rot, a = sp
                out.append((_blob(x, y, rx * SPECK_SIZE, ry * SPECK_SIZE, rot, SPECK_WOBBLE, name, "sp", i), a))
        for i, spec in enumerate(L.get("outer", [])):
            xy, nrm, _, s, total = _outline(name, "outer", i, spec)
            rng = rng_for("s11pit", name, i)
            n = max(1, int(total / PIT_EVERY))
            for j in range(n):
                s0 = (j + rng.uniform(0.0, 1.0)) * total / n
                depth = rng.uniform(1.5, 4.5)
                r = rng.uniform(0.4, 1.0)
                a = rng.uniform(0.2, 0.6)
                if rng.rand() < 0.6:
                    continue
                q = int(np.searchsorted(s, s0)) % len(xy)
                cx, cy = xy[q] - nrm[q] * depth
                out.append((_blob(cx, cy, r, r * rng.uniform(0.7, 1.6), rng.uniform(0, 180), 0.3, name, "pit", i, j), a))
        _HOLES[name] = out
    return _HOLES[name]


S792 = 1.0468 + 0.039892 * (990.6 - 792.0)        # logo scale on frame 792 (s11_title.cam_params)


def _from_792(spec):
    out = []
    for tok in spec.split():
        corner = "!" if tok.endswith("!") else ""
        x, y = (float(v) for v in tok.rstrip("!").split(","))
        out.append("%.2f,%.2f%s" % (957.8 + (x - 960.0) / S792, 539.2 + (y - 540.0) / S792, corner))
    return " ".join(out)


T_END = _from_792("640,90! 838,90! 838,140 838,180 840,220 843,260 846,300 848,330 845,360 836,384 822,399 800,405 "
                  "776,410 761,420 750,431 735,435 716,426 705,410 700,390 698,360 695,330 690,302 681,276 668,252 "
                  "655,232 640,222!")
T_BAR = _from_792("-220,150! 660,150! 660,226! 640,214 600,208 520,202 440,206 360,204 280,206 200,204 120,203 "
                  "40,203 -60,204 -220,204!")
T_LENS = _from_792("706,132 716,140 728,152 742,172 756,198 768,225 775,250 775,268 766,284 742,296 718,292 "
                   "704,278 698,255 697,225 698,190 700,160")
H_LEFT = _from_792("1000,-40! 992,60 986,150 987,250 977,340 977,420 975,500 979,570 975,650 969,720 974,790 "
                   "982,850 976,930 971,1000 978,1040 994,1052! 1035,1052! 1035,-40!")
H_LOBE = _from_792("1400,125! 1345,116 1325,112 1311,124 1308,150 1318,178 1335,205 1350,232 1364,258 1400,240!")
PATCHES = {"T1": dict(add=[T_END, T_BAR], cut=[T_LENS]), "H": dict(add=[H_LEFT], cut=[H_LOBE])}
CUT_A = {"T1": 0.75, "H": 1.0}                    # the lens in the T is not eaten right through (paler than the ground)
_PATCH = {}


def patches(name):
    """(shapes laid over the letter, shapes cut out of it) for the opening; roughened like the letter edge"""
    if name not in _PATCH:
        add, cut = [], []
        P = PATCHES.get(name, {})
        for kind, dst, k in (("add", add, 1.0), ("cut", cut, 0.45)):
            for i, spec in enumerate(P.get(kind, [])):
                xy, nrm, d, _, _ = _outline(name, kind, i, spec)
                q = skia.Path()
                _poly(q, xy + nrm * (d * k)[:, None])
                dst.append(q)
        _PATCH[name] = (add, cut)
    return _PATCH[name]
