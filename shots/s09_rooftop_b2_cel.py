from dn import *
import numpy as np
import skia

__all__ = ["P_", "F_", "T_", "G_", "L_", "hair_clip", "cut"]

_PC = {}
_TC = {}


def P_(spec, closed=True):
    """Path of a typed point string, built once."""
    k = (spec, closed)
    if k not in _PC:
        _PC[k] = path(spec, closed=closed)
    return _PC[k]


def F_(c, spec, color, blur=0.0, a=None, shader=None):
    c.drawPath(P_(spec), paint(color, a, None, shader, blur))


def G_(c, spec, p0, p1, colors, pos=None, blur=0.0, a=None):
    """A typed shape filled with a straight gradient p0 -> p1."""
    c.drawPath(P_(spec), paint("#000", a, None, lin(p0, p1, colors, pos), blur))


def T_(c, spec, color="#262531", a=None, blur=0.0):
    """Tapered ink / brush line: the third number of every point is the width there."""
    if spec not in _TC:
        _TC[spec] = taper_path(spec)
    c.drawPath(_TC[spec], paint(color, a, None, None, blur))


def L_(c, specs, color, a=None, blur=0.0):
    for s in specs:
        T_(c, s, color, a, blur)


_HC = {}


def hair_clip(specs):
    """One path holding several typed closed shapes (the hair mass and its free locks), for clipping."""
    k = tuple(specs)
    if k not in _HC:
        p = skia.Path()
        for s in specs:
            p.addPath(P_(s))
        p.setFillType(skia.PathFillType.kWinding)
        _HC[k] = p
    return _HC[k]


def cut(c, spec):
    """Clip to a typed shape."""
    return clip(c, P_(spec))
