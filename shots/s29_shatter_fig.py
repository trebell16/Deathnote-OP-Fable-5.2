import math

from dn import *
import skia

SHIRT = path("742,-30! 1192,-30! 1190,0 1187,30 1175,70 1150,95 1120,105 1090,115 1060,120 1030,118 1000,124 "
             "960,127 920,124 885,138 850,120 865,100 825,80 775,55 747,25")
SHIRT_SHADE = path("850,120! 865,100 900,92 960,96 1020,92 1090,115 1060,120 1030,118 1000,124 960,127 920,124 885,138")
LAPEL_R = path("1010,70! 1050,100 1080,140 1105,180! 1070,160 1040,130 1022,100")
FLAP_L = path("850,120! 878,138 900,165! 885,155 862,135")
COLLAR_LINES = ["868,100,1 900,76,3 935,54,3.5 970,36,1", "1008,40,1 1032,70,3 1060,98,3 1092,116,1",
                "1010,70,1 1045,110,3 1075,145,2.5 1105,180,0.5", "850,120,0.5 878,138,2.5 900,165,0.5",
                "760,40,0.5 800,60,2.5 840,72,0.5", "1120,60,0.5 1150,50,2.5 1180,30,0.5"]
FACE = path("905,138 940,133 980,133 1015,138 1020,200 1022,260 1018,292 1000,306 970,312 940,314 910,305 "
            "896,280 899,240 900,200")
NECK = path("900,118 1020,113 1016,140 905,140")
FACE_LINES = ["910,148,0.5 906,180,2.5 904,212,0.5", "996,146,0.5 1004,180,2.5 1010,212,0.5",
              "936,220,0.5 955,218,2.5 975,220,0.5", "936,286,0.5 955,288,2.5 976,285,0.5"]
NOSE = ellipse(960, 255, 21, 13)
HAIR = path("868,332 890,318! 900,336 910,300! 925,330 940,305! 955,326 963,320! 976,312 985,300! 995,316 "
            "1005,304! 1016,286 1032,300 1050,330 1048,380 1032,410 992,428 950,433 910,423 885,402 866,366")
HAIR_LINES = ["900,345,0.5 905,380,3 915,410,0.5", "940,340,0.5 945,380,3 950,425,0.5", "985,335,0.5 990,380,3 992,420,0.5",
              "1025,320,0.5 1030,360,3 1028,400,0.5"]

SIL = union(union(SHIRT, FACE), union(HAIR, NECK))
# glass pieces the figure breaks into (seeded triangles over the figure's box), with their own drift
_rng = rng_for("s29fig")
PIECES = []
for gy in range(0, 440, 55):
    for gx in range(740, 1200, 60):
        jx = [_rng.uniform(-18, 18) for _ in range(4)]
        jy = [_rng.uniform(-18, 18) for _ in range(4)]
        a = (gx + jx[0], gy + jy[0]); b = (gx + 60 + jx[1], gy + jy[1])
        cc = (gx + 60 + jx[2], gy + 55 + jy[2]); d = (gx + jx[3], gy + 55 + jy[3])
        for tri in ((a, b, cc), (a, cc, d)):
            cx = sum(p[0] for p in tri) / 3
            cy = sum(p[1] for p in tri) / 3
            p = skia.Path()
            p.moveTo(*tri[0]); p.lineTo(*tri[1]); p.lineTo(*tri[2]); p.close()
            ang = math.atan2(cy - 260, cx - 980)
            PIECES.append((p, cx, cy, ang, _rng.uniform(0.5, 1.6), _rng.uniform(-40, 40), _rng.uniform(0, 1)))


def _figure(c):
    fill(c, SHIRT, shader=lin((0, 0), (0, 140), ["#d4d0d6", "#c8c3c9", "#b7b1b8"]), blur=1.0)
    fill(c, SHIRT_SHADE, "#9c959c", blur=2)
    fill(c, LAPEL_R, "#ddd8de", blur=1)
    fill(c, FLAP_L, "#d8d2d8", blur=1)
    fill(c, NECK, "#8f878d", blur=2)
    fill(c, FACE, shader=lin((0, 140), (0, 310), ["#cfc6cb", "#ddd5d9", "#d8d0d4"]), blur=1.2)
    fill(c, NOSE, "#8b8085", blur=2)
    for s in FACE_LINES:
        taper(c, s, color="#6f666c", blur=0.8)
    for s in COLLAR_LINES:
        taper(c, s, color="#4d474e", blur=0.8)
    fill(c, HAIR, shader=lin((0, 300), (0, 432), ["#5a1426", "#3c0a18", "#22040c"]), blur=1.2)
    for s in HAIR_LINES:
        taper(c, s, color="#7a2238", blur=1.0)


def draw_fig(c, f):
    if f < 3093.5:
        dy = -400.0
    elif f < 3094.5:
        dy = -150.0
    else:
        dy = ramp(f, 3095, 3096, -3.8, 0.0)
    if f < 3098.5:
        with xf(c, 0, dy):
            _figure(c)
        return
    if f >= 3106:
        return
    # turning to glass: 3099 cracks over a fading figure, 3100..3102 the pieces drift apart and fade
    t = f - 3098.5
    k = ramp(f, 3098.5, 3105.5)
    grow = 1.0 + 0.6 * ramp(f, 3098.5, 3103, kind="out")
    c.save()
    c.translate(980, 0)
    c.scale(grow, grow)
    c.translate(-980, 0)
    for p, cx, cy, ang, sp, rot, ph in PIECES:
        d = sp * 90 * k ** 2.5
        dx, dyy = math.cos(ang) * d, math.sin(ang) * d + 40 * k * k
        a = clamp(1.0 - k ** 1.5 * (0.8 + 0.4 * ph))
        if a <= 0.01:
            continue
        with xf(c, dx, dyy, rot=rot * k, about=(cx, cy)):
            with clip(c, inter(p, SIL)):
                with layer(c, a=a * (1.0 - 0.45 * min(1.0, t))):
                    _figure(c)
                    fill(c, p, "#e8dce4", a=0.35 * min(1.0, t))
                stroke(c, p, "#ffe4ee", 2.6, a=a * min(1.0, t * 1.5) * 0.8, closed=True)
    c.restore()
