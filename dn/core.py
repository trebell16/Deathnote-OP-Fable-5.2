"""Core 2D drawing helpers on a Skia canvas.

Coordinate space: every shot draws in 1920 x 1080 canvas pixels, origin top-left.
The renderer scales the canvas, so the same code gives 480p previews and the 1080p final.

Point strings ("pts"): whitespace-separated "x,y" tokens. A trailing "!" marks a sharp corner,
every other point is smooth. An optional third number is a per-point value (stroke width).
    "100,200 150,180! 220,240"         "300,400,2 340,420,9 400,430,0"
"""
import math
from contextlib import contextmanager

import numpy as np
import skia

W, H = 1920, 1080

__all__ = [
    "W", "H", "col", "mix", "pts", "path", "poly", "circle", "ellipse", "rect", "taper", "taper_path",
    "fill", "stroke", "lin", "rad", "sweep", "clip", "layer", "xf", "soft", "glow_layer", "noise",
    "paint", "union", "inter", "diff", "to_np", "from_np", "new_surface", "draw_image", "path_pts",
    "sample_spline", "BLEND", "ink", "tex_fill", "line", "bbox", "grain_image", "Ctx",
]

BLEND = {
    None: skia.BlendMode.kSrcOver, "over": skia.BlendMode.kSrcOver, "add": skia.BlendMode.kPlus,
    "screen": skia.BlendMode.kScreen, "mul": skia.BlendMode.kMultiply, "overlay": skia.BlendMode.kOverlay,
    "soft": skia.BlendMode.kSoftLight, "hard": skia.BlendMode.kHardLight, "dodge": skia.BlendMode.kColorDodge,
    "burn": skia.BlendMode.kColorBurn, "darken": skia.BlendMode.kDarken, "lighten": skia.BlendMode.kLighten,
    "dstin": skia.BlendMode.kDstIn, "dstout": skia.BlendMode.kDstOut, "srcin": skia.BlendMode.kSrcIn,
    "srcatop": skia.BlendMode.kSrcATop, "color": skia.BlendMode.kColor, "lum": skia.BlendMode.kLuminosity,
    "hue": skia.BlendMode.kHue, "sat": skia.BlendMode.kSaturation, "diff": skia.BlendMode.kDifference,
    "src": skia.BlendMode.kSrc, "clear": skia.BlendMode.kClear, "xor": skia.BlendMode.kXor,
    "dstover": skia.BlendMode.kDstOver,
}


# ----------------------------------------------------------------------------- colour
def _rgb(c):
    if isinstance(c, str):
        s = c.lstrip("#")
        if len(s) == 3:
            s = "".join(ch * 2 for ch in s)
        r, g, b = int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)
        a = int(s[6:8], 16) if len(s) >= 8 else 255
        return r, g, b, a
    if isinstance(c, (tuple, list, np.ndarray)):
        v = [float(x) for x in c]
        if len(v) == 3:
            v.append(255.0)
        return int(round(v[0])), int(round(v[1])), int(round(v[2])), int(round(v[3]))
    if isinstance(c, int):
        return (c >> 16) & 255, (c >> 8) & 255, c & 255, (c >> 24) & 255
    raise TypeError("bad colour %r" % (c,))


def col(c, a=None):
    """Colour -> Skia colour int. c: '#rrggbb', '#rrggbbaa', (r, g, b[, a]) in 0..255. a: opacity 0..1."""
    r, g, b, al = _rgb(c)
    if a is not None:
        al = int(round(max(0.0, min(1.0, a)) * al))
    r, g, b = (max(0, min(255, v)) for v in (r, g, b))
    return skia.Color(r, g, b, max(0, min(255, al)))


def mix(c0, c1, t):
    """Blend two colours (t = 0 -> c0, t = 1 -> c1); returns an (r, g, b, a) tuple."""
    a = _rgb(c0)
    b = _rgb(c1)
    t = max(0.0, min(1.0, float(t)))
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(4))


# ----------------------------------------------------------------------------- points and paths
def pts(spec):
    """Parse a point string / list -> (P float array (n, 2), corner bool array (n,), extra array (n,) or None)."""
    if isinstance(spec, tuple) and len(spec) == 3 and isinstance(spec[0], np.ndarray):
        return spec
    if isinstance(spec, np.ndarray):
        a = np.asarray(spec, float)
        ex = a[:, 2].copy() if a.shape[1] > 2 else None
        return a[:, :2].copy(), np.zeros(len(a), bool), ex
    if isinstance(spec, str):
        P, C, E = [], [], []
        for tok in spec.split():
            corner = tok.endswith("!")
            if corner:
                tok = tok[:-1]
            v = [float(x) for x in tok.split(",")]
            P.append(v[:2])
            C.append(corner)
            E.append(v[2] if len(v) > 2 else None)
        ex = None
        if any(e is not None for e in E):
            # fill gaps by carrying the previous value
            last = next(e for e in E if e is not None)
            out = []
            for e in E:
                if e is not None:
                    last = e
                out.append(last)
            ex = np.array(out, float)
        return np.array(P, float).reshape(-1, 2), np.array(C, bool), ex
    P, C, E = [], [], []
    for it in spec:
        it = list(it)
        corner = bool(it and it[-1] == "!")
        if corner:
            it = it[:-1]
        P.append([float(it[0]), float(it[1])])
        C.append(corner)
        E.append(float(it[2]) if len(it) > 2 else None)
    ex = np.array([e if e is not None else 0.0 for e in E], float) if any(e is not None for e in E) else None
    return np.array(P, float).reshape(-1, 2), np.array(C, bool), ex


def _tangents(P, C, closed):
    """Unit tangent for every smooth point (circle-through-three-points rule)."""
    n = len(P)
    T = np.zeros_like(P)
    for i in range(n):
        if closed:
            a, b = P[(i - 1) % n], P[(i + 1) % n]
        else:
            a = P[i - 1] if i > 0 else None
            b = P[i + 1] if i < n - 1 else None
        if a is None and b is None:
            continue
        if a is None:
            t = b - P[i]
        elif b is None:
            t = P[i] - a
        else:
            d1 = P[i] - a
            d2 = b - P[i]
            l1 = math.hypot(*d1) + 1e-9
            l2 = math.hypot(*d2) + 1e-9
            t = d1 / l1 * l2 + d2 / l2 * l1
        L = math.hypot(*t)
        T[i] = t / L if L > 1e-9 else 0.0
    return T


def _segments(P, C, closed, k=1 / 3.0):
    """Cubic segments (p0, c1, c2, p3) of the smooth curve through P; corners break the tangent."""
    n = len(P)
    T = _tangents(P, C, closed)
    segs = []
    m = n if closed else n - 1
    for i in range(m):
        j = (i + 1) % n
        p0, p3 = P[i], P[j]
        d = p3 - p0
        L = math.hypot(*d)
        c1 = p0 + (d * k if C[i] else T[i] * L * k)
        c2 = p3 - (d * k if C[j] else T[j] * L * k)
        segs.append((p0, c1, c2, p3, bool(C[i] and C[j])))
    return segs


def path(spec, closed=True, k=1 / 3.0):
    """Smooth path through the points of `spec` ("!" = corner). closed=False leaves it open."""
    if isinstance(spec, skia.Path):
        return spec
    P, C, _ = pts(spec)
    p = skia.Path()
    if len(P) == 0:
        return p
    p.moveTo(*P[0])
    if len(P) == 1:
        return p
    for p0, c1, c2, p3, straight in _segments(P, C, closed, k):
        if straight:
            p.lineTo(*p3)
        else:
            p.cubicTo(c1[0], c1[1], c2[0], c2[1], p3[0], p3[1])
    if closed:
        p.close()
    return p


def poly(spec, closed=True):
    """Straight-edged polygon through the points."""
    P, _, _ = pts(spec)
    p = skia.Path()
    p.moveTo(*P[0])
    for q in P[1:]:
        p.lineTo(*q)
    if closed:
        p.close()
    return p


def line(x0, y0, x1, y1):
    p = skia.Path()
    p.moveTo(x0, y0)
    p.lineTo(x1, y1)
    return p


def circle(cx, cy, r):
    p = skia.Path()
    p.addCircle(cx, cy, r)
    return p


def ellipse(cx, cy, rx, ry, rot=0.0):
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
    if rot:
        m = skia.Matrix()
        m.setRotate(rot, cx, cy)
        p.transform(m)
    return p


def rect(x, y, w, h, r=0.0):
    p = skia.Path()
    if r:
        p.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    else:
        p.addRect(skia.Rect.MakeXYWH(x, y, w, h))
    return p


def bbox(p):
    b = p.computeTightBounds()
    return b.left(), b.top(), b.right(), b.bottom()


def sample_spline(spec, closed=False, step=2.0, k=1 / 3.0):
    """Sample the smooth curve -> (xy (m, 2), u (m,)) where u is the point-index parameter (0..n-1)."""
    P, C, _ = pts(spec)
    if len(P) < 2:
        return P.copy(), np.zeros(len(P))
    out, us = [], []
    segs = _segments(P, C, closed, k)
    for i, (p0, c1, c2, p3, straight) in enumerate(segs):
        L = math.hypot(*(p3 - p0)) + math.hypot(*(c1 - p0)) * 0.5 + math.hypot(*(p3 - c2)) * 0.5
        m = max(2, int(math.ceil(L / step)))
        t = np.linspace(0.0, 1.0, m, endpoint=False)[:, None]
        q = ((1 - t) ** 3) * p0 + 3 * ((1 - t) ** 2) * t * c1 + 3 * (1 - t) * t * t * c2 + (t ** 3) * p3
        out.append(q)
        us.append(i + t[:, 0])
    out.append(np.array([segs[-1][3]]))
    us.append(np.array([float(len(segs))]))
    return np.concatenate(out), np.concatenate(us)


def path_pts(spec):
    """Just the (n, 2) array of a point string."""
    return pts(spec)[0]


def taper_path(spec, w=None, w0=0.0, w1=0.0, peak=0.5, closed=False, step=2.0, power=1.0):
    """Outline of a brush/ink stroke along the smooth curve through the points.

    Width (full width, in px) comes from the per-point third value "x,y,w" if present; otherwise
    from a profile: w0*w at the start -> w at `peak` (0..1 along the stroke) -> w1*w at the end.
    """
    P, C, E = pts(spec)
    xy, u = sample_spline((P, C, E), closed=closed, step=step)
    n = len(xy)
    if n < 2:
        return skia.Path()
    if E is not None:
        idx = np.arange(len(E) + (1 if closed else 0), dtype=float)
        vals = np.concatenate([E, E[:1]]) if closed else E
        wid = np.interp(u, idx, vals)
        # smooth the piecewise-linear widths a little so the edge has no kinks
        if n > 8:
            ker = np.ones(5) / 5.0
            pad = np.concatenate([[wid[0]] * 2, wid, [wid[-1]] * 2])
            wid = np.convolve(pad, ker, mode="valid")
    else:
        seg = np.hypot(*np.diff(xy, axis=0).T)
        s = np.concatenate([[0.0], np.cumsum(seg)])
        s = s / (s[-1] + 1e-9)
        pk = min(max(peak, 1e-3), 1 - 1e-3)
        up = np.clip(s / pk, 0, 1)
        dn_ = np.clip((1 - s) / (1 - pk), 0, 1)
        e_up = np.sin(up * math.pi / 2) ** power
        e_dn = np.sin(dn_ * math.pi / 2) ** power
        wid = np.where(s <= pk, w0 + (1 - w0) * e_up, w1 + (1 - w1) * e_dn) * float(w)
    d = np.gradient(xy, axis=0)
    L = np.hypot(d[:, 0], d[:, 1]) + 1e-9
    nx, ny = -d[:, 1] / L, d[:, 0] / L
    hw = (wid * 0.5)[:, None]
    nrm = np.stack([nx, ny], 1)
    left = xy + nrm * hw
    right = xy - nrm * hw

    def clean(side):
        # drop samples that run backwards (inside of a tight bend)
        keep = [0]
        for i in range(1, n):
            v = side[i] - side[keep[-1]]
            if v[0] * d[i, 0] + v[1] * d[i, 1] >= 0:
                keep.append(i)
        return side[keep]

    left, right = clean(left), clean(right)
    p = skia.Path()
    p.moveTo(*left[0])
    for q in left[1:]:
        p.lineTo(*q)
    if wid[-1] > 0.8 and not closed:      # round end cap
        a0 = math.atan2(ny[-1], nx[-1])
        for a in np.linspace(a0, a0 - math.pi, 7)[1:-1]:
            p.lineTo(xy[-1, 0] + math.cos(a) * wid[-1] / 2, xy[-1, 1] + math.sin(a) * wid[-1] / 2)
    for q in right[::-1]:
        p.lineTo(*q)
    if wid[0] > 0.8 and not closed:       # round start cap
        a0 = math.atan2(-ny[0], -nx[0])
        for a in np.linspace(a0, a0 - math.pi, 7)[1:-1]:
            p.lineTo(xy[0, 0] + math.cos(a) * wid[0] / 2, xy[0, 1] + math.sin(a) * wid[0] / 2)
    p.close()
    return p


# ----------------------------------------------------------------------------- paints and shaders
def lin(p0, p1, colors, pos=None):
    """Linear gradient shader from point p0 to p1."""
    return skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], [col(c) for c in colors], pos)


def rad(center, r, colors, pos=None):
    """Radial gradient shader."""
    return skia.GradientShader.MakeRadial(skia.Point(*center), r, [col(c) for c in colors], pos)


def sweep(center, colors, pos=None):
    return skia.GradientShader.MakeSweep(center[0], center[1], [col(c) for c in colors], pos)


def noise(fx=0.01, fy=None, octaves=3, seed=1.0, kind="fractal", mono=True, gain=1.0, bias=0.0, color=None):
    """Perlin noise shader for clouds / mottled texture. fx, fy = frequency per canvas pixel.

    mono=True gives opaque grey noise (value about 0.5 +- contrast); gain raises the contrast around
    mid-grey, bias shifts it. color='#rrggbb' instead gives that colour with the noise as its opacity
    (useful for fog / cloud layers). Use it via fill(..., shader=) or tex_fill(...)."""
    fy = fx if fy is None else fy
    if kind == "turb":
        sh = skia.PerlinNoiseShader.MakeTurbulence(fx, fy, octaves, seed)
    else:
        sh = skia.PerlinNoiseShader.MakeFractalNoise(fx, fy, octaves, seed)
    if color is not None:
        r, g, b, _ = _rgb(color)
        o = 0.5 - 0.5 * gain + bias
        m = [0, 0, 0, 0, r / 255.0,
             0, 0, 0, 0, g / 255.0,
             0, 0, 0, 0, b / 255.0,
             gain, 0, 0, 0, o]
        return sh.makeWithColorFilter(skia.ColorFilters.Matrix(m))
    if mono:
        o = 0.5 - 0.5 * gain + bias
        k = gain / 3.0
        m = [k, k, k, 0, o,
             k, k, k, 0, o,
             k, k, k, 0, o,
             0, 0, 0, 0, 1.0]
        return sh.makeWithColorFilter(skia.ColorFilters.Matrix(m))
    return sh


def paint(color="#000", a=None, blend=None, shader=None, blur=0.0, style="fill", w=1.0, cap="round",
          join="round", cf=None, aa=True, imf=None):
    p = skia.Paint(AntiAlias=aa)
    if shader is not None:
        p.setShader(shader)
        if a is not None:
            p.setAlphaf(max(0.0, min(1.0, a)))
    else:
        p.setColor(col(color, a))
    if blend:
        p.setBlendMode(BLEND[blend])
    if blur and blur > 0:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, float(blur)))
    if cf is not None:
        p.setColorFilter(cf)
    if imf is not None:
        p.setImageFilter(imf)
    if style == "stroke":
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(float(w))
        p.setStrokeCap({"round": skia.Paint.kRound_Cap, "butt": skia.Paint.kButt_Cap, "square": skia.Paint.kSquare_Cap}[cap])
        p.setStrokeJoin({"round": skia.Paint.kRound_Join, "miter": skia.Paint.kMiter_Join, "bevel": skia.Paint.kBevel_Join}[join])
        p.setStrokeMiter(6.0)
    return p


def _aspath(shape, closed=True):
    return shape if isinstance(shape, skia.Path) else path(shape, closed=closed)


def fill(c, shape, color="#000", a=None, blend=None, shader=None, blur=0.0, cf=None, aa=True):
    """Fill a shape (Path or point string) with a colour or shader. blur = soft edge sigma in px."""
    c.drawPath(_aspath(shape), paint(color, a, blend, shader, blur, cf=cf, aa=aa))


def stroke(c, shape, color="#000", w=2.0, a=None, blend=None, closed=False, cap="round", join="round",
           blur=0.0, shader=None):
    """Uniform-width outline of a shape. Point strings are treated as open curves unless closed=True."""
    c.drawPath(_aspath(shape, closed), paint(color, a, blend, shader, blur, "stroke", w, cap, join))


def taper(c, spec, w=None, color="#000", a=None, w0=0.0, w1=0.0, peak=0.5, blend=None, blur=0.0,
          shader=None, closed=False, power=1.0):
    """Draw a tapered ink/brush stroke (see taper_path)."""
    c.drawPath(taper_path(spec, w, w0, w1, peak, closed=closed, power=power), paint(color, a, blend, shader, blur))


def ink(c, shape, color="#000", w=2.0, a=None, closed=True):
    """Shorthand: uniform ink outline of a closed shape."""
    stroke(c, shape, color, w, a, closed=closed)


def tex_fill(c, shape, shader, a=1.0, blend="mul", cf=None):
    """Lay a texture shader (noise etc.) over a shape with a blend mode."""
    c.drawPath(_aspath(shape), paint(a=a, blend=blend, shader=shader, cf=cf))


# ----------------------------------------------------------------------------- state helpers
@contextmanager
def clip(c, shape, aa=True, diff_=False):
    """Clip drawing to a shape (or to everything outside it when diff_=True)."""
    c.save()
    c.clipPath(_aspath(shape), skia.ClipOp.kDifference if diff_ else skia.ClipOp.kIntersect, aa)
    try:
        yield
    finally:
        c.restore()


@contextmanager
def layer(c, a=1.0, blend=None, blur=0.0, cf=None, imf=None, bounds=None):
    """Offscreen layer: everything drawn inside is composited as one image (opacity, blend, blur, colour filter)."""
    p = skia.Paint()
    if a < 1.0:
        p.setAlphaf(max(0.0, a))
    if blend:
        p.setBlendMode(BLEND[blend])
    f = imf
    if blur and blur > 0:
        b = skia.ImageFilters.Blur(float(blur), float(blur), input=f) if f is not None else skia.ImageFilters.Blur(float(blur), float(blur))
        f = b
    if f is not None:
        p.setImageFilter(f)
    if cf is not None:
        p.setColorFilter(cf)
    if bounds is not None:
        c.saveLayer(skia.Rect.MakeLTRB(*bounds), p)
    else:
        c.saveLayer(None, p)
    try:
        yield
    finally:
        c.restore()


@contextmanager
def xf(c, tx=0.0, ty=0.0, s=1.0, rot=0.0, about=None, sx=None, sy=None, m=None):
    """2D transform block: scale (s or sx/sy) and rotate (degrees) about `about`, then translate."""
    c.save()
    if m is not None:
        c.concat(m)
    else:
        c.translate(tx, ty)
        ax, ay = about if about is not None else (0.0, 0.0)
        if rot:
            c.rotate(rot, ax, ay)
        sx_ = s if sx is None else sx
        sy_ = s if sy is None else sy
        if sx_ != 1.0 or sy_ != 1.0:
            c.translate(ax, ay)
            c.scale(sx_, sy_)
            c.translate(-ax, -ay)
    try:
        yield
    finally:
        c.restore()


def soft(c, parent, shape, color, blur=8.0, a=None, blend=None, shader=None):
    """Soft-edged tone (shadow/highlight) inside a parent shape: `shape` blurred, clipped to `parent`."""
    with clip(c, parent):
        fill(c, shape, color, a=a, blend=blend, blur=blur, shader=shader)


@contextmanager
def glow_layer(c, sigma=12.0, a=1.0, blend="screen"):
    """Things drawn inside are blurred and added as light on top of what is already there."""
    with layer(c, a=a, blend=blend, blur=sigma):
        yield


def union(a, b):
    return skia.Op(_aspath(a), _aspath(b), skia.PathOp.kUnion_PathOp)


def inter(a, b):
    return skia.Op(_aspath(a), _aspath(b), skia.PathOp.kIntersect_PathOp)


def diff(a, b):
    return skia.Op(_aspath(a), _aspath(b), skia.PathOp.kDifference_PathOp)


# ----------------------------------------------------------------------------- surfaces / images
def new_surface(w, h):
    info = skia.ImageInfo.Make(int(w), int(h), skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
    return skia.Surface.MakeRaster(info)


def to_np(surface_or_image):
    """RGBA uint8 array (h, w, 4), premultiplied alpha."""
    img = surface_or_image.makeImageSnapshot() if isinstance(surface_or_image, skia.Surface) else surface_or_image
    return img.toarray(colorType=skia.kRGBA_8888_ColorType)


def from_np(a):
    """RGB or RGBA uint8 array -> skia.Image (RGBA is taken as premultiplied)."""
    a = np.ascontiguousarray(a)
    if a.shape[2] == 3:
        a = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])
    return skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)


_SAMPLING = skia.SamplingOptions(skia.CubicResampler.Mitchell())
_LINEAR = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def draw_image(c, img, x=0.0, y=0.0, w=None, h=None, a=1.0, blend=None, cubic=False, cf=None, imf=None):
    """Draw an image with its top-left at (x, y), optionally resized to (w, h). Linear filtering by default
    (cubic=True is sharper when enlarging but costs about a second per full-frame image in this Skia build)."""
    p = skia.Paint(AntiAlias=True)
    if a < 1.0:
        p.setAlphaf(max(0.0, a))
    if blend:
        p.setBlendMode(BLEND[blend])
    if cf is not None:
        p.setColorFilter(cf)
    if imf is not None:
        p.setImageFilter(imf)
    w = img.width() if w is None else w
    h = img.height() if h is None else h
    c.drawImageRect(img, skia.Rect.MakeWH(img.width(), img.height()), skia.Rect.MakeXYWH(x, y, w, h),
                    _SAMPLING if cubic else _LINEAR, p)


_GRAIN = {}


def grain_image(w, h, seed=0, mono=True, sigma=1.0):
    """Gaussian grain tile centred on mid-grey (use with blend='overlay' or 'soft')."""
    key = (int(w), int(h), seed, mono, sigma)
    if key not in _GRAIN:
        rng = np.random.RandomState(seed)
        if mono:
            g = rng.normal(0, 1, (int(h), int(w), 1)).repeat(3, 2)
        else:
            g = rng.normal(0, 1, (int(h), int(w), 3))
        a = np.clip(127.5 + g * 127.5 * 0.25 * sigma, 0, 255).astype(np.uint8)
        _GRAIN[key] = from_np(a)
    return _GRAIN[key]


class Ctx:
    """Per-render context handed to every shot: output scale, pixel size and an image cache."""

    def __init__(self, scale=1.0):
        self.scale = float(scale)
        self.w = int(round(W * scale / 2)) * 2
        self.h = int(round(H * scale / 2)) * 2
        self._cache = {}

    def cache(self, key, w, h, draw_fn, res=1.0):
        """Draw a static element once into an image of (w x h) art pixels and reuse it.

        draw_fn(canvas) draws in art pixels; `res` multiplies the stored resolution on top of the
        output scale (use res > 1 for art that is zoomed into). Returns (image, pixels_per_art_px)."""
        k = (key, self.scale, res)
        if k not in self._cache:
            ppa = self.scale * res
            s = new_surface(max(1, math.ceil(w * ppa)), max(1, math.ceil(h * ppa)))
            cv = s.getCanvas()
            cv.clear(0)
            cv.scale(ppa, ppa)
            draw_fn(cv)
            self._cache[k] = (s.makeImageSnapshot(), ppa)
        return self._cache[k]
