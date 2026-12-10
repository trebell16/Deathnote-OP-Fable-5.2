"""Shot 37 hand rig: key drawings stored as named items, in-betweened item by item. Every key drawing is a list of items (name, kind, points[, opts]). Two neighbouring drawings are points (closed shapes are also rotated to the best-matching start point), then blended. An item that exists in only one of the two drawings pops at the middle of the transition. kinds: base (skin silhouette parts: outlined as one union, filled with the light tone), lit / mid / shade / dark (tone fills), hl (white highlights, soft), nail, ln (ink line, open, x,y,w), slv (sleeve black), shl (sleeve highlight), drop (water drop)"""
import math

import numpy as np
import skia

from dn import *
from dn.core import pts, sample_spline

N_CLOSED = 96
N_OPEN = 40

PAL0 = {"light": "#bcb2bb", "hl": "#d4ccd6", "mid": "#7a6f78", "shade": "#625c64", "dark": "#403a42",
        "nail": "#2c1a26", "ink": "#2a252c", "slv": "#0c0d12", "shl": "#c8d4d6", "rim": "#d8d6de"}

_RS = {}


def resample(spec, closed, n):
    key = (spec if isinstance(spec, str) else id(spec), closed, n)
    if isinstance(spec, str) and key in _RS:
        return _RS[key]
    P, C, E = pts(spec)
    xy, u = sample_spline((P, C, E), closed=closed, step=1.0)
    seg = np.hypot(*np.diff(xy, axis=0).T)
    s = np.concatenate([[0.0], np.cumsum(seg)])
    tgt = np.linspace(0.0, s[-1], n, endpoint=not closed)
    x = np.interp(tgt, s, xy[:, 0])
    y = np.interp(tgt, s, xy[:, 1])
    if E is not None:
        idx = np.arange(len(E) + (1 if closed else 0), dtype=float)
        vals = np.concatenate([E, E[:1]]) if closed else E
        w = np.interp(np.interp(tgt, s, u), idx, vals)
    else:
        w = np.full(n, 3.0)
    out = np.stack([x, y, w], 1)
    if isinstance(spec, str):
        _RS[key] = out
    return out


def _align_closed(A, B):
    """rotate (and if needed reverse) B so its points correspond to A's."""
    best = None
    ca, cb = A[:, :2].mean(0), B[:, :2].mean(0)
    a = A[:, :2] - ca
    for rev in (False, True):
        Bb = B[::-1] if rev else B
        b = Bb[:, :2] - cb
        for k in range(0, len(B), 2):
            d = np.sum((a - np.roll(b, -k, axis=0)) ** 2)
            if best is None or d < best[0]:
                best = (d, rev, k)
    _, rev, k = best
    Bb = B[::-1] if rev else B
    return np.roll(Bb, -best[2], axis=0)


def _pair(sa, sb, closed):
    n = N_CLOSED if closed else N_OPEN
    A = resample(sa, closed, n)
    B = resample(sb, closed, n)
    if closed:
        key = ("al", sa, sb)
        if key not in _RS:
            _RS[key] = _align_closed(A, B)
        B = _RS[key]
    return A, B


CLOSED_KINDS = {"base", "lit", "mid", "shade", "dark", "hl", "nail", "slv", "shl", "drop", "tone"}


def blend_items(DA, DB, t):
    """-> list of (name, kind, array (n,3) or spec, opts) for in-between t (0 = DA, 1 = DB)."""
    if t <= 0.0 or DB is None:
        return [(it[0], it[1], it[2], it[3] if len(it) > 3 else {}) for it in DA]
    if t >= 1.0:
        return [(it[0], it[1], it[2], it[3] if len(it) > 3 else {}) for it in DB]
    ia = {it[0]: it for it in DA}
    ib = {it[0]: it for it in DB}
    order = [it[0] for it in DA]
    # items new in B: insert after their predecessor in B
    for j, it in enumerate(DB):
        if it[0] not in ia:
            prev = DB[j - 1][0] if j > 0 else None
            pos = order.index(prev) + 1 if prev in order else len(order)
            order.insert(pos, it[0])
    out = []
    for nm in order:
        a, b = ia.get(nm), ib.get(nm)
        if a is not None and b is not None:
            closed = a[1] in CLOSED_KINDS
            A, B = _pair(a[2], b[2], closed)
            oa = a[3] if len(a) > 3 else {}
            ob = b[3] if len(b) > 3 else {}
            op = dict(oa if t < 0.5 else ob)
            if "a" in oa or "a" in ob:
                op["a"] = oa.get("a", 1.0) + (ob.get("a", 1.0) - oa.get("a", 1.0)) * t
            out.append((nm, a[1], A + (B - A) * t, op))
        elif a is not None and t < 0.5:
            out.append((nm, a[1], a[2], a[3] if len(a) > 3 else {}))
        elif b is not None and t >= 0.5:
            out.append((nm, b[1], b[2], b[3] if len(b) > 3 else {}))
    return out


def _spec(v):
    if isinstance(v, np.ndarray):
        return (v[:, :2], np.zeros(len(v), bool), v[:, 2])
    return v


def _shape(v, closed=True):
    s = _spec(v)
    return path(s, closed=closed)


def draw_items(c, items, pal):
    bases = [_shape(v) for (nm, k, v, op) in items if k == "base"]
    # outline of the skin union: stroke every part wide, then fill all parts on top
    for p in bases:
        stroke(c, p, pal["ink"], 4.2, closed=True)
    for p in bases:
        fill(c, p, pal["light"])
    # fingers with a body tone: the light tone stays as a rim on one side (opts body=tone, rim=(dx, dy))
    for (nm, k, v, op) in items:
        if k == "base" and "body" in op:
            p = _shape(v)
            dx, dy = op.get("rim", (0.0, 6.0))
            with clip(c, p):
                with xf(c, dx, dy):
                    fill(c, p, pal[op["body"]], blur=0.8)
    for (nm, k, v, op) in items:
        if k == "base":
            continue
        a = op.get("a", None)
        colr = op.get("c")
        bl = op.get("blur", 0.0)
        if k in ("lit", "mid", "shade", "dark", "tone"):
            fill(c, _shape(v), colr or pal["light" if k == "lit" else k], a=a, blur=bl or 0.6)
        elif k == "hl":
            sh = _shape(v)
            fill(c, sh, "#e6e2ea", a=0.35, blur=5.0)
            fill(c, sh, colr or pal["hl"], a=a if a is not None else 0.92, blur=bl or 1.2)
        elif k == "nail":
            fill(c, _shape(v), colr or pal["nail"], a=a, blur=bl or 0.6)
        elif k == "slv":
            fill(c, _shape(v), colr or pal["slv"], a=a, blur=bl or 0.6)
        elif k == "shl":
            fill(c, _shape(v), colr or pal["shl"], a=a if a is not None else 0.85, blur=bl or 1.0)
        elif k == "drop":
            fill(c, _shape(v), colr or "#d8e2e4", a=a if a is not None else 0.85, blur=bl or 0.8)
        elif k == "ln":
            s = _spec(v)
            if not isinstance(v, np.ndarray) and pts(v)[2] is None:
                taper(c, v, op.get("w", 3.0), colr or pal["ink"], a=a, w0=op.get("w0", 0.3), w1=op.get("w1", 0.3),
                      blur=bl or 0.5)
            else:
                c.drawPath(taper_path(s), paint(colr or pal["ink"], a, None, None, bl or 0.5))


# ---------------------------------------------------------------------------------------- deriving keys
def affine_fit(src, dst):
    S = np.array([[x, y, 1.0] for x, y in src])
    D = np.array(dst, float)
    M, *_ = np.linalg.lstsq(S, D, rcond=None)
    return M.T


def _xf_str(spec, M):
    out = []
    for tok in spec.split():
        corner = tok.endswith("!")
        v = [float(a) for a in tok.rstrip("!").split(",")]
        x = M[0, 0] * v[0] + M[0, 1] * v[1] + M[0, 2]
        y = M[1, 0] * v[0] + M[1, 1] * v[1] + M[1, 2]
        if v[0] >= 1920:          # points parked off the right edge stay off it
            x = max(x, 1925.0)
        if v[1] >= 1000:          # ... and off the bottom
            y = max(y, 1000.0)
        s = f"{x:.1f},{y:.1f}"
        if len(v) > 2:
            s += f",{v[2]:g}"
        out.append(s + ("!" if corner else ""))
    return " ".join(out)


def derive(D, M, drop=(), over=None, add=()):
    """a new key drawing: D moved by affine M, items in `drop` removed, `over` {name: points} replaced
    (in place, keeping kind/opts), `add` appended."""
    over = over or {}
    out = []
    for it in D:
        nm = it[0]
        if nm in drop:
            continue
        if nm in over:
            out.append((nm, it[1], over[nm]) + tuple(it[3:]))
        else:
            out.append((nm, it[1], _xf_str(it[2], M)) + tuple(it[3:]))
    return out + list(add)
