"""Shot 4, light: the black / olive background and the four star-bursts (soft core + tapered rays). Nothing pulses or turns in this shot (only the camera shake in s04_reach.py moves the layer), so the bursts are static."""
import math

from dn import *
import skia

OLIVE = "#2c3a19"
HALO = "#2e3b1a"           # olive glow round a burst
TIP = "#e8f3a6"            # pale yellow-green the long rays turn to near their tips

# olive field: present in a broad band from the lower left to the right, absent (black) in the top-left
# corner and along the top between B1 and the sleeve
FIELD = path("-80,600 150,555 300,500 450,450 700,400 1000,330 1080,170 1200,110 1500,100 2000,120! 2000,1160! -80,1160!")

# ray classes: (width at the centre, peak opacity, edge blur)
RAY = {"X": (104, 1.0, 9.0), "S": (60, 0.95, 7.0), "M": (42, 0.72, 6.0), "W": (30, 0.45, 5.0)}

#   c     the point the rays run out from          core  (x, y, rx, ry): centre and radii of the white part
#   halo  radius of the olive glow                  rays  "x,y,class ...": the tip of every main ray
#   rayk  opacity of this burst's rays             rayw  width of this burst's rays (1 = B1's)
BURSTS = {
    "B1": dict(c=(702, 258), core=(708, 258, 160, 140), halo=560, colour="#e5e2e6", a=0.97, glow=HALO, rayk=1.0, rayw=1.0, rays=(
        "1200,238,S 1010,332,M 1040,498,S 872,540,M 745,715,S 610,565,W 385,595,S 415,388,M "
        "310,262,S 395,158,W 375,0,S 612,-5,M 733,-20,S 815,5,M 1010,-8,S 1035,102,M")),
    "B2": dict(c=(1635, 235), core=(1622, 234, 108, 100), halo=360, colour="#e6e3e9", a=0.98, glow=HALO, rayk=1.0, rayw=0.7, rays=(
        "1415,98,S 1450,205,M 1423,261,S 1467,328,M 1506,396,S 1608,391,M 1682,474,S 1732,387,M "
        "1828,333,M 1815,283,W 1854,191,M 1784,152,W 1687,61,M 1623,9,S 1556,61,M")),
    "B3": dict(c=(1087, 894), core=(1082, 868, 128, 120), halo=450, colour="#e9e6ea", a=1.0, glow=HALO, rayk=1.0, rayw=1.05, rays=(
        "600,655,S 750,890,M 690,1075,S 946,1077,M 1075,1110,M 1303,1070,M 1303,938,M 1485,767,X "
        "1262,570,S 1171,674,W 1097,641,M 990,520,S 889,674,M 800,760,W")),
    # the lower left burst is a neutral grey veil, hardly green, and its rays are dim
    "B4": dict(c=(176, 870), core=(165, 890, 105, 105), halo=380, colour="#928f93", a=0.97, glow="#262a22", rayk=0.85, rayw=0.8, rays=(
        "345,545,S 531,766,S 350,735,M 182,585,M 38,572,M 400,891,W 475,1041,M 250,1085,W "
        "55,1055,W 20,745,W")),
}
ORDER = ("B4", "B1", "B2", "B3")


def _rays(spec):
    out = []
    for tok in spec.split():
        x, y, k = tok.split(",")
        out.append((float(x), float(y), k))
    return out


def background(c):
    c.drawPaint(paint("#000000"))
    fill(c, FIELD, OLIVE, blur=55)
    for name in ORDER:
        b = BURSTS[name]
        cx, cy = b["core"][:2]
        R = b["halo"]
        g = b["glow"]
        sh = rad((cx, cy), R, [col(g, 0.55), col(g, 0.55), col(g, 0.3), col(g, 0.0)], [0.0, 0.58, 0.78, 1.0])
        c.drawCircle(cx, cy, R, paint(shader=sh, blend="screen"))
    # behind the head the field is black again (lower right corner)
    c.drawPaint(paint(shader=rad((1960, 1120), 520, ["#000000ff", "#000000e0", "#00000000"], [0, 0.45, 1.0])))


def ray_path(cx, cy, tx, ty, w):
    """a spike: width w at the centre, slightly bellied sides, a point at the tip"""
    dx, dy = tx - cx, ty - cy
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    n = 12
    left, right = [], []
    for i in range(n + 1):
        u = i / float(n)
        hw = 0.5 * w * (1.0 - u) ** 0.9
        px, py = cx + dx * u, cy + dy * u
        left.append((px + nx * hw, py + ny * hw))
        right.append((px - nx * hw, py - ny * hw))
    p = skia.Path()
    p.moveTo(*left[0])
    for q in left[1:] + right[::-1]:
        p.lineTo(*q)
    p.close()
    return p


def _ray_shader(cx, cy, L, a, tint):
    """lilac white along the inner half, pale yellow-green further out, nothing at the tip (five stops)"""
    far = mix("#f1eff0", TIP, tint)
    mid = mix("#f1eff0", TIP, tint * 0.4)
    return rad((cx, cy), L, [col("#f1eff3", a), col("#f1eff3", a), col(mid, a * 0.9), col(far, a * 0.55),
                             col(far, 0.0)], [0.0, 0.45, 0.68, 0.85, 1.0])


def burst(c, b):
    cx, cy = b["c"]
    for tx, ty, k in _rays(b["rays"]):
        w, a, blur = RAY[k]
        a *= b["rayk"]
        w *= b["rayw"]
        # the typed tip is where the ray stops being visible; the spike itself runs a little further
        ex, ey = cx + (tx - cx) * 1.15, cy + (ty - cy) * 1.15
        L = math.hypot(ex - cx, ey - cy)
        tint = clamp((L - 280.0) / 250.0)          # only the long rays turn yellow-green
        # a faint wide skirt of yellow-green glow, then the ray itself
        if k != "W":
            c.drawPath(ray_path(cx, cy, ex, ey, w * 3.2),
                       paint(shader=_ray_shader(cx, cy, L, a * 0.3, 1.0), blur=24))
        c.drawPath(ray_path(cx, cy, ex, ey, w), paint(shader=_ray_shader(cx, cy, L, a, tint), blur=blur * b["rayw"]))
    # the core lies over the roots of the rays: white out to (rx, ry), thinning to nothing at 3 times that
    kx, ky, rx, ry = b["core"]
    R = rx * 3.0
    cc = b["colour"]
    with xf(c, 0, 0, sx=1.0, sy=ry / float(rx), about=(kx, ky)):
        sh = rad((kx, ky), R, [col(cc, b["a"]), col(cc, b["a"]), col(cc, b["a"] * 0.6), col(cc, b["a"] * 0.2),
                               col(cc, 0.0)], [0.0, 0.30, 0.52, 0.76, 1.0])
        c.drawCircle(kx, ky, R, paint(shader=sh))
    lim = rx * 1.7
    dark, light = mix(cc, "#000000", 0.22), mix(cc, "#ffffff", 0.55)
    c.drawCircle(kx, ky, lim, paint(shader=rad((kx, ky), lim, [col(dark, 0.0), col(dark, CORE_GAP * 0.4), col(dark, CORE_GAP),
                                                             col(dark, 0.0)], [0.0, 0.3, 0.72, 1.0])))
    for tx, ty, k in _rays(b["rays"]):
        w = RAY[k][0] * b["rayw"]
        ex, ey = cx + (tx - cx) * 1.15, cy + (ty - cy) * 1.15
        c.drawPath(ray_path(cx, cy, ex, ey, w * 1.3),
                   paint(shader=rad((kx, ky), lim, [col(light, 0.0), col(light, CORE_RAY * 0.5), col(light, CORE_RAY),
                                                    col(light, 0.0)], [0.0, 0.3, 0.7, 1.0]), blur=8.0))


CORE_GAP, CORE_RAY = 0.36, 0.75       # soft: sharp streaks read as spikes on a grey disc


def bursts(c):
    for name in ORDER:
        burst(c, BURSTS[name])
