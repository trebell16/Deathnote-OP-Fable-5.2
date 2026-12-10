"""Shot 29 floor: red / black checkerboard in 2D perspective, low angle (rows shrink toward a horizon above the frame, columns converge on a vanishing point above the centre). yl = yh + A / (D - v);  x = xc + u * kw * (yl - yh);  y = yl + kb * (x - xc)^2 + t * (x - xc) tile (i, j) dark when i + j is even."""
from dn import *
import skia

P0 = (973.643, -679.385, 0.175315, 14293.4, 11.9218, 1.32477e-05, -0.000315265)
SHAKE = Track([(3090, (0, 0)), (3096, (1, -5)), (3104, (3, 9)), (3112, (0, -4)), (3120, (2, 11)), (3130, (-6, 10)),
               (3140, (-2, 4)), (3148, (-4, 6)), (3153, (-4, 6))], smooth=True)


def point(u, v):
    xc, yh, kw, A, D, kb, t = P0
    yl = yh + A / (D - v)
    x = xc + u * kw * (yl - yh)
    dx = x - xc
    return x, yl + kb * dx * dx + t * dx


_L = [(20, "#de6ea4"), (102, "#d13668"), (252, "#c70025"), (564, "#730008"), (1014, "#2f0002")]
_D = [(20, "#2a1222"), (100, "#310e1e"), (250, "#20060d"), (571, "#040203"), (1014, "#020200")]


def _grad(tab):
    ys = [y for y, _ in tab]
    return lin((0, ys[0]), (0, ys[-1]), [c for _, c in tab], [(y - ys[0]) / (ys[-1] - ys[0]) for y in ys])


NSUB = 6


def _tile(i, j):
    pts_ = []
    for k in range(NSUB):
        pts_.append(point(i + k / NSUB, j))
    for k in range(NSUB):
        pts_.append(point(i + 1, j + k / NSUB))
    for k in range(NSUB):
        pts_.append(point(i + 1 - k / NSUB, j + 1))
    for k in range(NSUB):
        pts_.append(point(i, j + 1 - k / NSUB))
    p = skia.Path()
    p.moveTo(*pts_[0])
    for q in pts_[1:]:
        p.lineTo(*q)
    p.close()
    return p


def _build():
    dark = skia.Path()
    for j in range(-40, 8):
        y0 = point(0, j)[1]
        y1 = point(0, j + 1)[1]
        if y1 < -60 or y0 > 1140:
            continue
        for i in range(-30, 30):
            if (i + j) % 2:
                continue
            xa = point(i, j + 1)[0]
            xb = point(i + 1, j + 1)[0]
            if xb < -80 or xa > 2000:
                continue
            dark.addPath(_tile(i, j))
    return dark


DARK = _build()
_PAD = 40.0                     # the cached picture is this much bigger than the frame all round (shake is +-11 px)
_IMG = {}                       # output scale -> picture of the floor (it is static art; only the shake moves it)


def _paint_floor(c):
    c.drawPaint(paint(shader=_grad(_L)))
    c.drawPaint(paint(shader=noise(0.004, 0.012, 3, 11.0, kind="fractal", color="#ff7aa0"), a=0.04, blend="screen"))
    fill(c, DARK, shader=_grad(_D), blur=1.2)


def draw_floor(c, f, ctx=None):
    dx, dy = SHAKE(f)
    if ctx is None:
        with xf(c, dx, dy):
            _paint_floor(c)
        return
    # the floor costs ~1.3 s to paint at 1080p (noise + soft tile edges): paint it once per output scale
    key = round(ctx.scale, 5)
    if key not in _IMG:
        def art(cv):
            cv.translate(_PAD, _PAD)
            _paint_floor(cv)
        _IMG[key] = ctx.cache("s29_floor", 1920 + 2 * _PAD, 1080 + 2 * _PAD, art)[0]
    img = _IMG[key]
    c.drawImageRect(img, skia.Rect.MakeWH(img.width(), img.height()),
                    skia.Rect.MakeXYWH(dx - _PAD, dy - _PAD, 1920 + 2 * _PAD, 1080 + 2 * _PAD),
                    skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True))
