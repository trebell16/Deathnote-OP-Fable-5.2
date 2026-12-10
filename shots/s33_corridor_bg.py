"""Construction (all 2D): * V = vanishing point on screen. Everything is drawn in "section units" U around V: one flat drawing of the tunnel's cross-section (lights at Y = -CEIL above V, floor at Y = +FLOOR below V, floor edges at X = ex -/+ HALFW), and that same flat drawing is repeated at stations that shrink toward V with the scale k = 1 / t,  t = d + n  (n = 0, 1, 2 ...). d is the phase of the row: when d shrinks the row slides toward the viewer, when it grows the row recedes. Long edges (floor edges, kerb) are rays out of V; the light on the floor is a fan around V (sweep gradient) times a fall-off with the distance from V. * camera shake / dutch angle = one 2D similarity (move V, rotate about V) applied to the whole drawing. at y = vy + 1480/t, floor edges with slope +/-0.77 through V."""
import math

from dn import *
import skia

CEIL = 1420.0      # U: ceiling glow bars above V
FLOOR = 1480.0     # U: floor below V (default; the frontal camera gives it per frame from the edge rays)
HALFW = 1844.0     # U: half the floor width, gutter (left) to kerb line (right)
WFLOOR = 2 * HALFW

DARK = "#0a0b0a"
FLOOR_PEAK = "#868c7f"
BAR = "#7d8678"
POOL = "#aab2a0"

FAN = [(0.93, 0.54), (0.0, 1.0), (-0.92, 0.45)]
WALL_DARK = (0.60, 0.55)       # how much the wall side of the right / left edge ray is darkened
FALL = [(0, 0.3), (63, 0.71), (160, 0.92), (480, 0.76), (1600, 0.4)]


def edges_to_floor(thL, thR):
    """Floor drop H below V and sideways position ex of the floor middle (both in U) from the angles (degrees,
    clockwise from +x on screen) of the two floor-edge rays through V."""
    a = 1.0 / math.tan(math.radians(180.0 - thL))
    b = 1.0 / math.tan(math.radians(thR))
    H = WFLOOR / (a + b)
    return H, b * H - HALFW


def _ell(cx, cy, rx, ry):
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
    return p


def glow_ellipse(c, cx, cy, rx, ry, color, a, falloff=(0.0, 0.45, 1.0), mids=0.55, blend="screen"):
    """Soft elliptical glow: a radial gradient squashed to (rx, ry)."""
    c.save()
    c.translate(cx, cy)
    c.scale(rx, ry)
    sh = skia.GradientShader.MakeRadial(skia.Point(0, 0), 1.0,
                                        [col(color, a), col(color, a * mids), col(color, 0.0)], list(falloff))
    c.drawCircle(0, 0, 1.0, paint(shader=sh, blend=blend))
    c.restore()


def stations(d, tmin=0.42, n=16):
    """Station numbers t = d + i that are on (or just off) screen, nearest first."""
    i0 = int(math.floor(tmin - d)) + 1
    return [d + i for i in range(i0, i0 + n)]


def lamp(c, lx, a=1.0):
    """One hanging lamp in section units (drawn at k = 1): stem, dark bell, small bright lens."""
    fill(c, path("%f,-1410! %f,-1410! %f,-1335 %f,-1262! %f,-1262! %f,-1335" %
                 (lx - 12, lx + 12, lx + 40, lx + 52, lx - 52, lx - 40)), "#232520", a=0.85 * a, blur=6)
    fill(c, _ell(lx + 4, -1300, 28, 28), "#4c5149", a=0.5 * a, blur=8)
    fill(c, _ell(lx, -1254, 30, 7), "#b4bcad", a=0.5 * a, blur=4)


def ceiling_lights(c, d, lx, gain=1.0, lamps=True, wide=1.0):
    for t in reversed(stations(d)):
        k = 1.0 / t
        a = clamp(0.10 + 2.3 * k, 0.0, 0.86) * gain
        if t < 1.0:
            a *= clamp((t - 0.42) / 0.5)
        c.save()
        c.scale(k, k)
        # wide soft glow on the ceiling and a brighter core (the core sits a little right of the lamp)
        glow_ellipse(c, lx + 120, -CEIL, 1750 * wide, 150, BAR, a * 0.34, (0.0, 0.5, 1.0), 0.5)
        glow_ellipse(c, lx + 110, -CEIL, 1050 * wide, 52, "#aab3a3", a * 0.92, (0.0, 0.6, 1.0), 0.66)
        if lamps and k > 0.10:
            lamp(c, lx, clamp((k - 0.10) / 0.08))
        c.restore()


def _fan_shader(ex, H):
    cols, pos = [skia.Color(0, 0, 0, 255)], [0.0]
    for u, lv in FAN:
        ang = math.degrees(math.atan2(H, u * HALFW + ex))
        ang = min(max(ang, 3.0), 177.0)
        g = int(round(255 * lv))
        cols.append(skia.Color(g, g, g, 255))
        pos.append(ang / 360.0)
    cols.append(skia.Color(0, 0, 0, 255))        # black from the left horizon on (the sweep holds its last stop)
    pos.append(0.5)
    return skia.GradientShader.MakeSweep(0.0, 0.0, cols, pos)


def _wedge(ex, H, u0, u1, far=1.9):
    """Thin wedge out of V between the floor rays u0 and u1."""
    p = skia.Path()
    p.moveTo(0, 0)
    p.lineTo(far * (u0 * HALFW + ex), far * H)
    p.lineTo(far * (u1 * HALFW + ex), far * H)
    p.close()
    return p


def _wall_side(ex, H, u, side, far=1.9):
    """Everything on the wall side of the floor ray u (side +1 = right, -1 = left), from that ray up to the horizon."""
    p = skia.Path()
    p.moveTo(0, 0)
    p.lineTo(far * (u * HALFW + ex), far * H)
    p.lineTo(side * 9000.0, far * H)
    p.lineTo(side * 9000.0, 0)
    p.close()
    return p


def floor(c, d, ex=0.0, gain=1.0, H=FLOOR, pools=True):
    """Light on the floor: fan around V x fall-off with the distance from V, plus the pools under the lamps."""
    r, g, b, _ = mix(FLOOR_PEAK, FLOOR_PEAK, 0)
    cols = [skia.Color(int(min(255, r * lv * gain)), int(min(255, g * lv * gain)), int(min(255, b * lv * gain)), 255) for _, lv in FALL]
    pos = [y / FALL[-1][0] for y, _ in FALL]
    big = skia.Rect.MakeLTRB(-4000, -40, 4000, 2600)
    c.saveLayer(big, skia.Paint(BlendMode=skia.BlendMode.kPlus))
    # (drawn a little inside the layer so that the fan mask below covers its soft edge completely)
    c.drawRect(skia.Rect.MakeLTRB(-3980, -20, 3980, 2580),
               paint(shader=skia.GradientShader.MakeRadial(skia.Point(0, 0), FALL[-1][0], cols, pos)))
    if pools:
        px = ex + 0.03 * HALFW
        for t in reversed(stations(d, tmin=0.6)):
            k = 1.0 / t
            a = clamp(0.95 * k - 0.03, 0.0, 0.24) * gain * clamp((t - 0.6) / 0.5)
            c.save()
            c.scale(k, k)
            glow_ellipse(c, px, H, HALFW * 1.25, 135, POOL, a, (0.0, 0.6, 1.0), 0.62, blend="add")
            # darker gap half-way to the next pool
            glow_ellipse(c, px, H * (1 + 0.5 / t), HALFW * 1.2, 120, "#000000", 0.10, (0.0, 0.6, 1.0), 0.6, blend=None)
            c.restore()
    c.drawRect(big, paint(shader=_fan_shader(ex, H), blend="mul"))
    # the walls take little of the floor light: darken the wall side of each floor-edge ray; then the edge lines as
    # thin rays out of V: the dark gutter (left), the light kerb and the dark line just outside it (right)
    c.drawPath(_wall_side(ex, H, 1.04, +1), paint("#000000", a=WALL_DARK[0], blur=1.5))
    c.drawPath(_wall_side(ex, H, -1.04, -1), paint("#000000", a=WALL_DARK[1], blur=1.5))
    c.drawPath(_wedge(ex, H, -1.05, -0.975), paint("#000000", a=0.42, blur=1.0))
    c.drawPath(_wedge(ex, H, 1.045, 1.12), paint("#000000", a=0.30, blur=1.0))
    c.drawPath(_wedge(ex, H, 0.965, 1.035), paint(shader=skia.GradientShader.MakeRadial(skia.Point(0, 0), FALL[-1][0], cols, pos),
                                                  a=0.10, blend="add", blur=1.0))
    c.restore()


def haze(c, gain=1.0):
    """Lit haze hanging over the far end of the floor, and the black mouth of the tunnel around V."""
    glow_ellipse(c, 0, 82, 400, 78, "#aeb4a6", 0.30 * gain, (0.0, 0.45, 1.0), 0.5)
    glow_ellipse(c, 10, 170, 300, 130, "#aeb4a6", 0.10 * gain, (0.0, 0.5, 1.0), 0.55)
    glow_ellipse(c, 0, -24, 130, 46, "#040404", 0.9, (0.0, 0.5, 1.0), 0.75, blend=None)


_FOG = {}


def _noise(seed, fx_, fy_, gain, bias, color="#b9c0b0", octaves=3):
    key = (seed, fx_, fy_, gain, bias, color, octaves)
    if key not in _FOG:
        _FOG[key] = noise(fx_, fy_, octaves, seed, color=color, gain=gain, bias=bias)
    return _FOG[key]


def _trap(x, a, b, c_, d):
    """0 below a, rising to 1 at b, 1 up to c_, falling to 0 at d."""
    if x <= a or x >= d:
        return 0.0
    if x < b:
        return (x - a) / (b - a)
    if x <= c_:
        return 1.0
    return (d - x) / (d - c_)


def _angle_mask(fn, step=2.0):
    n = int(round(360.0 / step))
    cols = [skia.Color(0, 0, 0, int(round(255 * clamp(fn(i * step))))) for i in range(n + 1)]
    return skia.GradientShader.MakeSweep(0.0, 0.0, cols, [i / n for i in range(n + 1)])


def _fog_bank(th, thL, thR):
    """Where the fog lies: banked up in a band along the foot of each wall (full strength), thin over the lit
    floor between them and towards both horizons, nothing above the horizon."""
    if th >= 180.0:
        return 0.0
    right = _trap(th, max(1.0, thR - 40.0), thR - 29.0, thR - 7.0, thR + 11.0)
    left = _trap(th, thL - 11.0, thL + 6.0, thL + 26.0, min(179.0, thL + 36.0))
    thin = 0.27 * _trap(th, 0.0, max(2.0, thR - 37.0), min(178.0, thL + 33.0), 180.0)
    return max(right, left, thin)


def _wall_stain(th, thL, thR):
    """Where the wall stains show: everywhere except the lit floor (between the wall-edge rays) and, more weakly,
    the lamp row straight above."""
    return 1.0 - _trap(th, thR - 14.0, thR + 3.0, thL - 3.0, thL + 14.0) - 0.75 * _trap(th, 235.0, 258.0, 285.0, 305.0)


def fog(c, f, strength=1.0, thL=142.4, thR=40.0, drift=1.0):
    """Low drifting fog: two noise layers sliding at different speeds, banked up along the foot of both walls
    (the wedges just outside the floor-edge rays) and thin over the lit floor. Drawn around V so it shakes
    with the camera."""
    if strength <= 0.01:
        return
    big = skia.Rect.MakeLTRB(-2600, -60, 2600, 1700)
    c.saveLayer(big, skia.Paint(BlendMode=skia.BlendMode.kScreen))
    for seed, fq, sp, a in ((3.0, 0.0013, 0.8, 0.17), (11.0, 0.0031, -1.5, 0.11)):
        sh = _noise(seed, fq, fq * 2.2, 2.8, -0.14).makeWithLocalMatrix(skia.Matrix.Translate(f * sp * drift, f * 0.22 * sp * drift))
        c.drawRect(big, paint(shader=sh, a=min(1.0, a * strength)))
    c.drawRect(big, paint(shader=_angle_mask(lambda th: _fog_bank(th, thL, thR)), blend="dstin"))
    rad_mask = skia.GradientShader.MakeRadial(skia.Point(0, 0), 1700.0,
                                              [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 150),
                                               skia.Color(0, 0, 0, 255), skia.Color(0, 0, 0, 255), skia.Color(0, 0, 0, 170)],
                                              [0.03, 0.09, 0.2, 0.6, 1.0])       # an opacity mask of five stops
    c.drawRect(big, paint(shader=rad_mask, blend="dstin"))
    c.restore()


def walls(c, d, gain=1.0, thL=142.4, thR=40.0):
    """Stained concrete: faint greenish upright streaks and blotches on both walls, haze lifting their bases."""
    glow_ellipse(c, 700, 520, 900, 420, "#3c3f38", 0.22 * gain, (0.0, 0.5, 1.0), 0.6)
    glow_ellipse(c, -900, 560, 1000, 380, "#33362f", 0.24 * gain, (0.0, 0.5, 1.0), 0.6)
    big = skia.Rect.MakeLTRB(-2600, -1300, 2600, 1300)
    c.saveLayer(big, skia.Paint(BlendMode=skia.BlendMode.kScreen))
    c.drawRect(big, paint(shader=_noise(21.0, 0.0032, 0.00045, 2.6, -0.26, "#33402c"), a=0.15 * gain))
    c.drawRect(big, paint(shader=_noise(5.0, 0.0016, 0.0011, 2.4, -0.26, "#2c3327"), a=0.22 * gain))
    # not over the tunnel mouth, the lamp row or the lit floor
    c.drawRect(big, paint(shader=_angle_mask(lambda th: _wall_stain(th, thL, thR)), blend="dstin"))
    c.drawRect(big, paint(shader=skia.GradientShader.MakeRadial(skia.Point(0, 0), 600.0,
                                                                [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 255)], [0.15, 1.0]), blend="dstin"))
    c.restore()


def tunnel(c, V, d, thL=142.4, thR=40.0, rot=0.0, gain=1.0, lx=-300.0, f=0.0, fogk=1.0, lamps=True):
    """The whole frontal tunnel: vanishing point V, row phase d, the two floor-edge rays through V at screen
    angles thL / thR (degrees), roll rot (degrees), lx = sideways offset of the lamp row (U)."""
    H, ex = edges_to_floor(thL, thR)
    c.drawPaint(paint(DARK))
    c.save()
    c.translate(V[0], V[1])
    if rot:
        c.rotate(rot)
    walls(c, d, gain, thL, thR)
    floor(c, d, ex, gain, H)
    haze(c, gain)
    fog(c, f, fogk, thL, thR)
    ceiling_lights(c, d, lx, gain, lamps)
    c.restore()
