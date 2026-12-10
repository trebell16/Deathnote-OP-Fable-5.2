import math

from dn import *
import skia

SKY = "#30325e"
SKY_LO = "#3a3b68"
LIGHT = "#c2bcc6"      # lit wall
WHITE = "#dcd8e0"      # brightest wall / roof
GREY = "#9d979f"       # side walls
MID = "#6e6c77"
DARK = "#201e27"       # window slots
BLACK = "#07070c"      # shadow faces
PINK = "#ff2a6a"


def rows_slope(P, keys):
    """linear interpolation of a row slope against picture y (keys: [(P, slope), ...])"""
    if P <= keys[0][0]:
        return keys[0][1]
    for (p0, s0), (p1, s1) in zip(keys, keys[1:]):
        if P <= p1:
            return s0 + (s1 - s0) * (P - p0) / float(p1 - p0)
    return keys[-1][1]


def parse_spans(s):
    out = []
    for tok in s.split():
        a, b = tok.split("-")
        out.append((float(a), float(b)))
    return out


def slot_rows(c, rows, h, color, mull=(), gap=3.0, slope=0.0, xref=0.0, r=None, seed=0, wob=1.2):
    pth = skia.Path()
    for i, row in enumerate(rows):
        y, spans = row[0], row[1]
        hh = row[2] if len(row) > 2 else h
        sl = slope(y) if callable(slope) else slope
        for j, (x0, x1) in enumerate(parse_spans(spans)):
            cuts = [x0] + [m for m in mull if x0 + 4 < m < x1 - 4] + [x1]
            for k, (a, b) in enumerate(zip(cuts, cuts[1:])):
                ga = gap / 2 if k > 0 else 0.0
                gb = gap / 2 if k < len(cuts) - 2 else 0.0
                rg = rng_for("slot", seed, i, j, k)
                ya = y + sl * (a - xref) + rg.uniform(-wob, wob) * 0.6
                yb = y + sl * (b - xref) + rg.uniform(-wob, wob) * 0.6
                h0 = hh * (1 + rg.uniform(-0.12, 0.12))
                h1 = hh * (1 + rg.uniform(-0.12, 0.12))
                xa = a + ga + rg.uniform(-wob, wob)
                xb = b - gb + rg.uniform(-wob, wob)
                if xb - xa < 1.5:
                    continue
                rr = min(h0, h1) * 0.45 if r is None else r
                q = path(f"{xa},{ya - h0 / 2}! {(xa + xb) / 2},{(ya + yb) / 2 - (h0 + h1) / 4 + rg.uniform(-0.6, 0.6)} "
                         f"{xb},{yb - h1 / 2}! {xb + rr * 0.3},{yb}! {xb},{yb + h1 / 2}! "
                         f"{(xa + xb) / 2},{(ya + yb) / 2 + (h0 + h1) / 4 + rg.uniform(-0.6, 0.6)} "
                         f"{xa},{ya + h0 / 2}! {xa - rr * 0.3},{ya}!")
                pth.addPath(q)
    fill(c, pth, color)


def contrast_cf(k=2.6, pivot=0.5, lift=0.0):
    """colour-matrix contrast about a mid grey: out = (in - pivot) * k + pivot + lift (per channel)."""
    o = pivot * (1 - k) + lift
    return skia.ColorFilters.Matrix([k, 0, 0, 0, o, 0, k, 0, 0, o, 0, 0, k, 0, o, 0, 0, 0, 1, 0])


def poster(c, blur=1.3, k=2.6, pivot=0.5, lift=0.0):
    imf = skia.ImageFilters.ColorFilter(contrast_cf(k, pivot, lift), skia.ImageFilters.Blur(blur, blur))
    return layer(c, imf=imf)


_KB = [(0.0, -3.0), (0.03, -2.0), (0.16, -1.0), (0.27, -0.6), (0.38, -0.3), (0.5, 0.0), (0.62, 0.3), (0.73, 0.6),
       (0.85, 1.0), (0.97, 2.0), (1.0, 3.0)]


def kb(frac):
    return rows_slope(frac, _KB)


def mask_noise(c, shape, fx, fy, seed, bias=0.0, gain=8.0, octaves=2, out=False):
    """keep (dstin) or cut away (out=True: dstout) what is drawn so far in the current layer, with a hard-edged
    noise mask: bias > 0 keeps more, < 0 keeps less."""
    fill(c, shape, shader=noise(fx, fy, octaves, seed, color="#000000", gain=gain, bias=bias),
         blend="dstout" if out else "dstin")


def blotch(c, shape, color, fx, fy, seed, bias=-0.2, gain=8.0, octaves=3, a=1.0):
    """hard-edged noise blotches of a colour inside a shape (bias < 0: sparse)."""
    fill(c, shape, shader=noise(fx, fy, octaves, seed, color=color, gain=gain, bias=bias), a=a)


def eroded_rows(c, rows, h, color, bounds, seed, mull=(), gap=3.0, slope=0.0, xref=0.0, wob=1.5,
                keep=0.85, fat=1.5, fat_keep=0.25, nfx=0.035, nfy=0.09):
    with layer(c):
        slot_rows(c, rows, h, color, mull=mull, gap=gap, slope=slope, xref=xref, seed=seed, wob=wob)
        mask_noise(c, bounds, nfx, nfy, seed + 0.5, bias=kb(keep))
    if fat_keep is not None:
        with layer(c):
            slot_rows(c, rows, h * fat, color, mull=mull, gap=gap * 0.5, slope=slope, xref=xref, seed=seed + 1,
                      wob=wob * 1.5)
            mask_noise(c, bounds, nfx * 1.3, nfy * 1.1, seed + 1.5, bias=kb(fat_keep))


def cell_rows(c, rows, slope, xref, seed, band_h=15.0, band_col="#dcd8e0", cell_col="#14131a", pitch=12.0,
              cw=7.0, ch=9.0, keep=0.8, band_keep=0.9):
    """white bands (one per row, y at x = xref, sloping) holding a run of small dark window cells at a fixed
    pitch, as on tower C's left face; cells and band pieces drop out at random (seeded)."""
    band = skia.Path()
    cells = skia.Path()
    for i, row in enumerate(rows):
        y, spans = row[0], row[1]
        sl = slope(y) if callable(slope) else slope
        for j, (x0, x1) in enumerate(parse_spans(spans)):
            n = max(1, int((x1 - x0) / pitch))
            for k in range(n):
                rg = rng_for("cr", seed, i, j, k)
                xa = x0 + k * pitch
                yc = y + sl * (xa + pitch / 2 - xref)
                if rg.random() < band_keep:
                    q = skia.Path()
                    q.addPoly([skia.Point(xa - 0.5, yc - band_h / 2 - sl * pitch / 2),
                               skia.Point(xa + pitch + 0.5, yc - band_h / 2 + sl * pitch / 2),
                               skia.Point(xa + pitch + 0.5, yc + band_h / 2 + sl * pitch / 2),
                               skia.Point(xa - 0.5, yc + band_h / 2 - sl * pitch / 2)], True)
                    band.addPath(q)
                if rg.random() < keep:
                    w = cw * rg.uniform(0.75, 1.3)
                    h = ch * rg.uniform(0.75, 1.25)
                    cx = xa + pitch / 2 + rg.uniform(-1, 1)
                    cells.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - w / 2, yc - h / 2 + rg.uniform(-1, 1),
                                                                            w, h), w * 0.3, w * 0.3))
    fill(c, band, band_col)
    fill(c, cells, cell_col)


def grid_cells(c, quad, cols, rows, tone, seed, fx=0.7, fy=0.6, jit=0.1, wob=0.15):
    """irregular blob windows on a perspective grid (quad tl,tr,br,bl); tone(u, v) -> colour or None, with
    u, v the cell centre in 0..1 face coordinates."""
    m = quad_matrix(quad, cols, rows)
    for j in range(rows):
        for i in range(cols):
            colr = tone((i + 0.5) / cols, (j + 0.5) / rows, rng_for("gct", seed, i, j))
            if colr is None:
                continue
            rg = rng_for("gc", seed, i, j)
            w = fx * rg.uniform(0.7, 1.25)
            h = fy * rg.uniform(0.7, 1.3)
            x0 = i + 0.5 + rg.uniform(-jit, jit)
            y0 = j + 0.5 + rg.uniform(-jit, jit)
            pts = []
            for a in range(8):
                ang = a * math.pi / 4 + 0.39
                r = 1 + rg.uniform(-wob, wob)
                ex = max(-1, min(1, math.cos(ang) * 1.35)) * w / 2 * r
                ey = max(-1, min(1, math.sin(ang) * 1.35)) * h / 2 * r
                pts.append(m.mapXY(x0 + ex, y0 + ey))
            fill(c, path(" ".join(f"{p.x():.2f},{p.y():.2f}" for p in pts)), colr)


def quad_matrix(quad, cols, rows):
    """Perspective pin of a (cols x rows) unit grid onto 4 corner points (tl, tr, br, bl) - the allowed
    '2D transform of a flat pattern onto four corners'."""
    m = skia.Matrix()
    src = [skia.Point(0, 0), skia.Point(cols, 0), skia.Point(cols, rows), skia.Point(0, rows)]
    dst = [skia.Point(*p) for p in quad]
    m.setPolyToPoly(src, dst)
    return m


def cell_grid(c, quad, cols, rows, pattern, color, fx=0.62, fy=0.5, rr=0.18, seed=0, jit=0.06):
    """Window cells inside a typed face: pattern is a list of strings, one per row (top first), one
    character per column: '#' = dark cell, '-' = wide dark cell joined to the next, '.' = none."""
    m = quad_matrix(quad, cols, rows)
    pth = skia.Path()
    for j, line_ in enumerate(pattern):
        for i, ch in enumerate(line_):
            if ch == ".":
                continue
            rg = rng_for("cell", seed, i, j)
            w = fx + (1.0 - fx if ch == "-" else 0.0)
            x0 = i + (1 - fx) / 2 + rg.uniform(-jit, jit)
            y0 = j + (1 - fy) / 2 + rg.uniform(-jit, jit)
            pth.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0, w, fy * (1 + rg.uniform(-0.15, 0.15))),
                                               rr, rr))
    pth.transform(m)
    fill(c, pth, color)
