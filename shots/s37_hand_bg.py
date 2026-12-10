"""Shot 37 background: teal storm sky. A light shaft falls from the top right towards the lower left, soft cloud bottom) and 4119 (right, where the hand has moved away). to 1-2 levels), so the sky is a still: no drift. Only the rain moves. Palette picked: glow core #9cb9b8 (1850,40) / #90bdb7 (1600,60), #6da89e (1400,150), #528d83 (1250,250), #456d6b (1100,500), #315e59 (1000,100), #224a4f cyan cloud (690,375), navy #0b0c12 (300,300), dark band #131922 (500,800), blue floor #15344b (200,1000), #223d53 (1700,950), lit blue cloud #305566 (1720,880)."""
import math

from dn import *
import skia

# ---------------------------------------------------------------------------------------- sky (static)
GLOW_C = (1900, -60)          # the light comes in at the top right; the shaft's long axis points down-left


def _glow_matrix(rl, rs, rot=135.0, at=GLOW_C):
    """unit circle -> ellipse at `at`, long radius rl along `rot` degrees (135 = down-left), short radius rs."""
    m = skia.Matrix()
    m.setTranslate(*at)
    m.preRotate(rot)
    m.preScale(rl, rs)
    return m


DARK = [
    # top left: the dark bank; its right edge runs down from (480,0) and bulges round the first cyan cloud
    ("-40,-40 300,-40 470,-40 480,100 500,200 545,300 560,400 530,470 440,500 300,520 200,500 -40,520",
     "#0b0c12", 0.9, 45),
    # a thin darker veil between the two lit clouds
    ("800,150 900,130 980,170 1000,240 940,290 850,280 790,230", "#1f3f40", 0.3, 40),
    # dark cloud at the right edge, under the brightest part of the shaft
    ("1960,110 1870,150 1770,230 1670,330 1590,440 1560,540 1620,640 1780,690 1960,700", "#2a3c3e", 0.58, 70),
]
# the dark band across the lower third (lumpy top edge), and its darkest core
BAND = ("-40,560 200,545 420,565 560,548 640,580 720,612 800,596 880,632 960,655 1040,634 1120,665 1220,652 "
        "1300,685 1400,700 1500,690 1620,715 1760,700 1960,715 1960,980 -40,980")
BAND_CORE = ("280,800 420,780 640,805 860,795 1040,815 1200,820 1260,860 1160,905 800,925 520,915 300,890")

# 2. the blue cloud floor at the bottom (lumpy top edge, rising at the right)
FLOOR = ("-40,905 150,888 300,915 450,945 600,952 700,928 770,950 900,962 1050,940 1200,955 1350,930 "
         "1450,885 1560,825 1700,800 1850,815 1960,800 1960,1130 -40,1130")

# 3. lit cloud lumps (cx, cy, rx, ry, rot, colour, alpha, blur): the light catches their upper right sides
LIT = [
    # blue cloud at the far left with a second lobe lower right, and a small one on the top edge
    (105, 300, 115, 62, 0, "#14263a", 0.85, 26),
    (70, 275, 60, 36, 0, "#1a3247", 0.6, 18),
    (235, 392, 78, 44, 10, "#131f30", 0.8, 24),
    (352, 12, 50, 30, 0, "#172838", 0.7, 20),
    # cyan clouds inside the teal haze
    (705, 398, 92, 74, -10, "#234b50", 0.85, 30),
    (728, 392, 46, 40, 0, "#2c5c5e", 0.7, 22),
    (640, 470, 70, 40, 0, "#1c3c42", 0.6, 26),
    (1052, 352, 64, 52, 0, "#4f8a84", 0.55, 24),
    (975, 372, 40, 34, 0, "#3f7772", 0.4, 20),
    (880, 300, 70, 46, -15, "#2f605c", 0.45, 26),
    (520, 300, 60, 80, 10, "#152a30", 0.5, 34),
    # blue lumps riding on the dark band
    (435, 655, 105, 48, -5, "#18283a", 0.8, 24),
    (480, 640, 50, 26, 0, "#1f3448", 0.5, 16),
    (640, 745, 74, 44, 12, "#182737", 0.75, 22),
    (300, 700, 90, 40, 0, "#151d2b", 0.6, 26),
    (130, 640, 110, 50, 0, "#111a26", 0.6, 30),
    (938, 732, 62, 40, 20, "#2c464a", 0.6, 22),
    (1000, 705, 34, 24, 0, "#34555a", 0.4, 16),
    (1165, 762, 84, 40, 0, "#22363f", 0.75, 22),
    (1330, 745, 70, 36, 0, "#263a40", 0.5, 22),
    # the big lit blue cloud at the lower right, and lumps on the floor
    (1705, 868, 215, 78, -4, "#2c5065", 0.8, 34),
    (1775, 850, 110, 44, 0, "#356075", 0.6, 24),
    (1560, 900, 100, 50, 0, "#274a60", 0.5, 26),
    (1010, 1005, 110, 48, 0, "#234560", 0.6, 26),
    (725, 962, 46, 36, 0, "#26475c", 0.6, 18),
    (160, 950, 170, 44, 0, "#1a3c55", 0.5, 28),
    (420, 1030, 200, 44, 0, "#1b3f5a", 0.5, 30),
    (1400, 1010, 180, 50, 0, "#1f3f58", 0.5, 30),
]


def sky(c):
    c.drawPaint(paint("#0b0c12"))
    # wide faint teal haze behind everything (the scattered light around the shaft)
    with xf(c, m=_glow_matrix(1250, 620, 160.0, (1150, 330))):
        c.drawPaint(paint(shader=rad((0, 0), 1.0, ["#2a5554", "#1d3f41", "#12262b", "#0b0c1200"],
                                     [0, 0.45, 0.75, 1.0])))
    # the light shaft: elliptical glow, long axis from the top right corner down to the lower left
    with xf(c, m=_glow_matrix(1500, 800)):
        c.drawPaint(paint(shader=rad((0, 0), 1.0, ["#a2c2be", "#8fbcb5", "#68a298", "#3c6f69", "#1d3b3c00"],
                                     [0, 0.22, 0.42, 0.66, 1.0])))
    for (spec, colr, a, bl) in DARK:
        fill(c, path(spec), colr, a=a, blur=bl)
    # the dark band: slate at its top edge (the haze still shows through), near black in its core
    with layer(c, a=0.86, blur=60):
        fill(c, path(BAND), shader=lin((0, 560), (0, 940), ["#2b3b3e", "#1f2b31", "#141b22"], [0, 0.55, 1]))
    fill(c, path(BAND_CORE), "#0f141a", a=0.5, blur=45)
    # left of the light the band stays navy (the haze does not reach it)
    fill(c, path("-60,470 200,480 420,520 520,600 500,760 380,880 -60,900"), "#0d0e17", a=0.8, blur=60)
    # blue floor
    with layer(c, blur=24):
        fill(c, path(FLOOR), shader=lin((0, 800), (0, 1080), ["#173449", "#15344b", "#1b3d57"], [0, 0.5, 1]))
    for (cx, cy, rx, ry, rot, colr, a, bl) in LIT:
        fill(c, ellipse(cx, cy, rx, ry, rot), colr, a=a, blur=bl)
    # cloud texture: fractal mottling over everything (soft light keeps the tones, adds wisps) ...
    with layer(c, a=0.32, blend="soft"):
        c.drawPaint(paint(shader=noise(0.0028, 0.0046, 4, 7.0, gain=1.6)))
    # ... and faint streaks along the shaft (noise stretched along the fall line of the rain)
    with layer(c, a=0.07, blend="soft"):
        with xf(c, 0, 0, rot=12.5, about=(1500, 0)):
            c.drawRect(skia.Rect.MakeLTRB(-600, -600, 2600, 1800),
                       paint(shader=noise(0.012, 0.0011, 3, 21.0, gain=1.8)))


_SKY = {}


def draw_sky(c, ctx):
    key = (ctx.w, ctx.h)
    if key not in _SKY:
        surf = new_surface(ctx.w, ctx.h)
        cv = surf.getCanvas()
        cv.scale(ctx.w / 1920.0, ctx.h / 1080.0)
        sky(cv)
        _SKY[key] = surf.makeImageSnapshot()
    c.drawImageRect(_SKY[key], skia.Rect.MakeWH(ctx.w, ctx.h), skia.Rect.MakeWH(1920, 1080),
                    skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())


# ---------------------------------------------------------------------------------------- rain
# faint long streaks leaning top-right -> bottom-left, brightest where they cross the light shaft
def draw_rain(c, f, fg=False):
    n = 26 if fg else 70
    for i in range(n):
        r = rng_for("s37rain", fg, i)
        speed = r.uniform(70, 95) if fg else r.uniform(45, 65)
        L = r.uniform(160, 260) if fg else r.uniform(90, 180)
        x0 = r.uniform(-100, 2100)
        y0 = r.uniform(-300, 1300)
        y = (y0 + (f - 4031) * speed) % 1500 - 300
        x = x0 - (y - y0) * 0.22
        x = (x % 2100) - 100
        a = r.uniform(0.05, 0.12) if not fg else r.uniform(0.06, 0.14)
        # brighter inside the shaft (upper right)
        lit = clamp(1.0 - math.hypot(x - 1700, y + 50) / 1300.0)
        a *= 0.35 + 1.2 * lit
        w = 1.6 if not fg else 2.4
        taper(c, f"{x:.1f},{y:.1f} {x - L * 0.22:.1f},{y + L:.1f}", w, "#cfe6e2", a=min(a, 0.22), w0=0.2, w1=0.2,
              blur=0.8)
