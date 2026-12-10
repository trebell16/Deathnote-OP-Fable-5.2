"""Timing helpers: easing, keyed tracks, a 2D camera and shape tweening. All frame numbers are
global frame indices (0..4808 at 60 fps), never per-shot offsets."""
import math

import numpy as np
import skia

__all__ = ["key_matrix", "judder", "clamp", "lerp", "smooth", "smoother", "ease", "ramp", "Track", "Cam", "tween", "hold", "pulse",
           "rnd", "rng_for", "sim_matrix"]


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def smooth(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def smoother(t):
    t = clamp(t)
    return t * t * t * (t * (6 * t - 15) + 10)


EASES = {
    None: lambda t: t,
    "lin": lambda t: t,
    "in": lambda t: t * t,
    "out": lambda t: 1 - (1 - t) * (1 - t),
    "io": smooth,
    "io5": smoother,
    "in3": lambda t: t ** 3,
    "out3": lambda t: 1 - (1 - t) ** 3,
    "in4": lambda t: t ** 4,
    "out4": lambda t: 1 - (1 - t) ** 4,
    "sin": lambda t: 0.5 - 0.5 * math.cos(math.pi * t),
    "expo_out": lambda t: 1 - 2 ** (-10 * t) if t < 1 else 1.0,
    "expo_in": lambda t: 2 ** (10 * (t - 1)) if t > 0 else 0.0,
    "back_out": lambda t: 1 + 2.70158 * (t - 1) ** 3 + 1.70158 * (t - 1) ** 2,
    "step": lambda t: 0.0 if t < 1 else 1.0,
}


def ease(t, kind="io"):
    return EASES[kind](clamp(t))


def ramp(f, f0, f1, v0=0.0, v1=1.0, kind=None):
    """Value going v0 -> v1 while the frame goes f0 -> f1 (clamped outside), with an optional ease."""
    if f1 == f0:
        return v1 if f >= f1 else v0
    t = ease((f - f0) / float(f1 - f0), kind)
    return v0 + (v1 - v0) * t


def pulse(f, f0, f1, f2, f3=None, kind="io"):
    """0 -> 1 between f0..f1, hold, 1 -> 0 between f2..f3 (f3 defaults to f2: instant drop)."""
    up = ramp(f, f0, f1, 0.0, 1.0, kind)
    dn = 1.0 if f3 is None and f < f2 else (0.0 if f3 is None else ramp(f, f2, f3, 1.0, 0.0, kind))
    return up * dn


def hold(f, n=2, phase=0):
    """Quantise a frame number to steps of n (animate "on twos/threes" inside a 60 fps film)."""
    return ((int(f) - phase) // n) * n + phase


_JUD = (0.0, 0.625, 1.875, 2.5, 3.75, 5.0)


def judder(f, phase, f0=None, f1=None):
    """Uneven time step for 24-to-60 fps camera cadence. Inside every five frames the picture stands 0,
    0.625, 1.875, 2.5 and 3.75 frames after the cycle's start; `phase` sets the cycle alignment.
    Outside f0..f1 the frame comes back unchanged. Use it on a camera's frame argument."""
    if (f0 is not None and f < f0) or (f1 is not None and f > f1):
        return f
    u = float(f) - phase
    k = math.floor(u)
    i = int(k % 5)
    fr = u - k
    return (k - i) + phase + _JUD[i] + (_JUD[i + 1] - _JUD[i]) * fr


def rng_for(*key):
    """Deterministic random generator for a key (same key -> same numbers on every frame and machine)."""
    h = 2166136261
    for k in key:
        for ch in str(k):
            h = ((h ^ ord(ch)) * 16777619) & 0xFFFFFFFF
    return np.random.RandomState(h)


def rnd(*key):
    """One deterministic random float in 0..1 for a key."""
    return float(rng_for(*key).rand())


class Track:
    """Keyed value over frames.  Track([(f, value), (f, value, 'io'), ...], smooth=False)

    The ease named on a key shapes the segment that ARRIVES at that key. Values may be numbers or
    equal-shaped arrays/tuples. smooth=True runs a Catmull-Rom curve through all keys instead
    (good for smooth camera paths)."""

    def __init__(self, keys, smooth=False):
        ks = sorted(keys, key=lambda k: k[0])
        self.f = np.array([k[0] for k in ks], float)
        self.v = [np.asarray(k[1], float) for k in ks]
        self.e = [k[2] if len(k) > 2 else None for k in ks]
        self.smooth = smooth

    def __call__(self, f):
        F = self.f
        if f <= F[0]:
            return self._out(self.v[0])
        if f >= F[-1]:
            return self._out(self.v[-1])
        i = int(np.searchsorted(F, f, side="right") - 1)
        t = (f - F[i]) / (F[i + 1] - F[i])
        if self.smooth:
            v0 = self.v[max(i - 1, 0)]
            v1, v2 = self.v[i], self.v[i + 1]
            v3 = self.v[min(i + 2, len(self.v) - 1)]
            f0 = F[max(i - 1, 0)]
            f3 = F[min(i + 2, len(F) - 1)]
            d = F[i + 1] - F[i]
            m1 = (v2 - v0) / max(F[i + 1] - f0, 1e-9) * d
            m2 = (v3 - v1) / max(f3 - F[i], 1e-9) * d
            t2, t3 = t * t, t * t * t
            out = (2 * t3 - 3 * t2 + 1) * v1 + (t3 - 2 * t2 + t) * m1 + (-2 * t3 + 3 * t2) * v2 + (t3 - t2) * m2
            return self._out(out)
        t = ease(t, self.e[i + 1])
        return self._out(self.v[i] + (self.v[i + 1] - self.v[i]) * t)

    @staticmethod
    def _out(v):
        return float(v) if np.ndim(v) == 0 else v


def sim_matrix(s=1.0, rot=0.0, tx=0.0, ty=0.0):
    """Similarity transform as a Skia matrix: p -> s * R(rot degrees) * p + (tx, ty)."""
    r = math.radians(rot)
    cs, sn = math.cos(r) * s, math.sin(r) * s
    return skia.Matrix.MakeAll(cs, -sn, tx, sn, cs, ty, 0, 0, 1)


class Cam:
    """2D camera (pan / zoom / roll) for art drawn in the screen coordinates of one key frame.

    keys: [(frame, s, rot_deg, tx, ty), ...] where a point p of the art lands on screen at
          s * R(rot) * p + (tx, ty).  The base key frame is (f, 1, 0, 0, 0).
    Interpolation runs on (log s, rot, art point seen at the screen centre), so zooms stay centred.
    depth: use cam.matrix(f, depth=0.5) for a layer that should move half as much (parallax)."""

    CX, CY = 960.0, 540.0

    def __init__(self, keys, smooth=True):
        ks = []
        for k in keys:
            f, s, rot, tx, ty = k[:5]
            r = math.radians(rot)
            cs, sn = math.cos(r), math.sin(r)
            # art point at screen centre: p = R^-1 (centre - t) / s
            dx, dy = self.CX - tx, self.CY - ty
            px = (cs * dx + sn * dy) / s
            py = (-sn * dx + cs * dy) / s
            ks.append((f, (math.log(s), rot, px, py)) + tuple(k[5:6]))
        self.track = Track(ks, smooth=smooth and len(ks) > 2)

    def params(self, f):
        ls, rot, px, py = self.track(f)
        return math.exp(ls), rot, px, py

    def matrix(self, f, depth=1.0):
        s, rot, px, py = self.params(f)
        if depth != 1.0:
            s = math.exp(math.log(s) * depth)
            rot = rot * depth
            px = self.CX + (px - self.CX) * depth
            py = self.CY + (py - self.CY) * depth
        r = math.radians(rot)
        cs, sn = math.cos(r) * s, math.sin(r) * s
        tx = self.CX - (cs * px - sn * py)
        ty = self.CY - (sn * px + cs * py)
        return skia.Matrix.MakeAll(cs, -sn, tx, sn, cs, ty, 0, 0, 1)


def tween(A, B, t):
    """Blend two point strings / arrays with the same number of points (shape in-between)."""
    from .core import pts
    Pa, Ca, Ea = pts(A)
    Pb, Cb, Eb = pts(B)
    P = Pa + (Pb - Pa) * t
    E = None
    if Ea is not None and Eb is not None:
        E = Ea + (Eb - Ea) * t
    elif Ea is not None:
        E = Ea
    return P, Ca, E


def key_matrix(cam, f, key):
    """Matrix that places art authored in the coordinates of key frame `key` at frame f under camera `cam`
    (cam.matrix(f) x inverse(cam.matrix(key))). Use it when a shot has several typed keys of one
    static picture, each in the screen coordinates of its own frame."""
    inv = skia.Matrix()
    if not cam.matrix(key).invert(inv):
        return cam.matrix(f)
    return skia.Matrix.Concat(cam.matrix(f), inv)
