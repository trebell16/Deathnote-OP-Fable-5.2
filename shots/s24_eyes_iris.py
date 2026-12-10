"""Shared iris model for s24_eyes: rings are ellipses in-betweened from the pupil ellipse (t=0) to the iris outline (t=1); band colours and fibre bands are listed per piece (pieces 1 and 3 in t units; piece 2 places each ring"""
import math

from dn import *
import skia


def ring(Eo, Ep, t):
    """ellipse (cx, cy, rx, ry, rot) at parameter t between pupil Ep (t=0) and outline Eo (t=1)"""
    return tuple(Ep[i] + (Eo[i] - Ep[i]) * t for i in range(5))


def epath(E):
    return ellipse(E[0], E[1], E[2], E[3], E[4])


def epoint(E, ang_deg, k=1.0):
    """point on ellipse E at parametric angle (k scales the radii)"""
    a = math.radians(ang_deg)
    r = math.radians(E[4])
    x, y = E[2] * k * math.cos(a), E[3] * k * math.sin(a)
    return (E[0] + x * math.cos(r) - y * math.sin(r), E[1] + x * math.sin(r) + y * math.cos(r))


def bands(c, Eo, Ep, stops, blur=3.0):
    """stops: [(t, colour[, dx, dy]), ...] from outside in (t descending): fill ellipse(t) with colour.
    dx / dy shift that ring's centre (the drawn rings are not exactly in-betweens)"""
    for st in stops:
        t, colr = st[0], st[1]
        E = list(ring(Eo, Ep, t))
        if len(st) > 2:
            E[0] += st[2]
            E[1] += st[3] if len(st) > 3 else 0.0
        fill(c, epath(E), colr, blur=blur)


def fibres(c, Eo, Ep, t0, t1, n, color, w, a=1.0, seed="fib", jit=0.25, lmin=0.5, lmax=1.0, tilt=0.0,
           ang0=0.0, ang1=360.0, wv=0.4, dx=0.0, blur=0.0, clump=0, spread=2.5):
    rg = rng_for(seed)
    d0, d1 = (dx, dx) if not isinstance(dx, (tuple, list)) else dx

    def R(t):
        E = ring(Eo, Ep, t)
        k = (t - t0) / (t1 - t0) if t1 != t0 else 0.0
        return (E[0] + d0 + (d1 - d0) * k,) + tuple(E[1:])

    centres = [ang0 + (ang1 - ang0) * (j + rg.uniform(-0.3, 0.3)) / clump for j in range(clump)] if clump else None
    for i in range(n):
        if centres:
            ang = centres[rg.randint(len(centres))] + rg.normal(0.0, spread)
        else:
            ang = ang0 + (ang1 - ang0) * (i + rg.uniform(-jit, jit)) / n
        L = rg.uniform(lmin, lmax)
        ts = rg.uniform(t0, t0 + (t1 - t0) * (1.0 - L))
        te = ts + (t1 - t0) * L
        p0 = epoint(R(ts), ang)
        p1 = epoint(R(te), ang + tilt)
        pm = epoint(R((ts + te) * 0.5), ang + tilt * 0.5)
        ww = w * rg.uniform(1.0 - wv, 1.0 + wv)
        taper(c, "%.1f,%.1f,0.2 %.1f,%.1f,%.2f %.1f,%.1f,0.2" % (p0[0], p0[1], pm[0], pm[1], ww, p1[0], p1[1]),
              color=color, a=a * rg.uniform(0.7, 1.0), blur=blur)
