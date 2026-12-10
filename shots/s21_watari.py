"""Shot 21 (frames 2607..2709): a huge blackletter L on a glowing white disc of light; the camera tilts down (the picture slides up ~893 px) while Watari, in hat and trench coat, rises into frame in front of it."""
from dn import *
import skia

from .s21_watari_letter import LETTER
from .s21_watari_fig import draw_fig


# camera: art point p lands on screen at p + (TX, TY(f))
_TYV = [423.5, 417.9, 406.8, 401.2, 390.4, 384.3, 373.1, 362.0, 356.0, 345.2, 339.5, 328.7, 317.8,
        311.9, 301.0, 295.2, 284.4, 272.6, 267.1, 256.3, 250.7, 239.8, 228.5, 222.7, 211.9, 206.2,
        195.4, 189.7, 179.0, 167.5, 162.1, 150.8, 145.4, 134.5, 123.1, 117.4, 106.2, 100.5, 89.7,
        78.7, 73.0, 62.2, 56.4, 45.6, 34.3, 28.5, 17.0, 11.4, 0.0, -10.8, -16.2, -27.5,
        -33.4, -44.7, -55.5, -61.3, -72.6, -78.0, -89.2, -100.2, -106.0, -117.1, -122.7, -133.8, -145.4,
        -151.0, -161.9, -167.6, -178.7, -189.9, -195.4, -207.1, -212.3, -223.6, -234.6, -240.1, -251.6, -257.0,
        -268.1, -279.5, -285.2, -296.4, -302.2, -313.2, -324.2, -329.8, -341.1, -346.5, -357.9, -369.2, -375.2,
        -386.8, -392.1, -403.2, -414.1, -419.8, -432.4, -436.9, -448.6, -459.3, -464.9, -470.0, -470.0]
TY = Track([(2607 + i, v) for i, v in enumerate(_TYV)])
_TXT = Track([(2607, -0.9), (2630, -0.4), (2650, 0.4), (2665, -0.2), (2685, -0.6), (2695, -1.0), (2709, -1.9)])


def TX(f):
    return float(_TXT(f))


DISC_C = (956.0, -374.0)
DISC_R = 1714.0
SPOT_C = (940.0, 300.0)     # centre of the bright spot inside the disc (elliptical, wider than tall)
SPOT_R = 1500.0
SPOT_SY = 0.9
SPOT = (["#fdf7fe", "#fdf7fe", "#d2d0d6", "#a6a5ad", "#84838a"],
        [0.0, 0.47, 0.6, 0.78, 1.0])


def _spot(c):
    m = skia.Matrix.Scale(1.0, SPOT_SY)
    m.postTranslate(0, SPOT_C[1] * (1 - SPOT_SY))
    sh = skia.GradientShader.MakeRadial(skia.Point(*SPOT_C), SPOT_R, [col(x) for x in SPOT[0]], SPOT[1],
                                        skia.TileMode.kClamp, 0, m)
    c.drawPaint(skia.Paint(Shader=sh, AntiAlias=True))


_MESH = {}


def _mesh_shader():
    if "s" not in _MESH:
        px, h = 17.5, 11.5
        rec = skia.PictureRecorder()
        cv = rec.beginRecording(skia.Rect.MakeWH(2 * px, 2 * h))
        cv.drawPaint(paint("#e6e6e6"))
        for (x, y) in ((0, 0), (px, 0), (2 * px, 0), (px / 2, h), (1.5 * px, h), (0, 2 * h), (px, 2 * h),
                       (2 * px, 2 * h)):
            fill(cv, circle(x, y, 4.4), "#ffffff", blur=1.8)
        pic = rec.finishRecordingAsPicture()
        rot = skia.Matrix()
        rot.setRotate(-32.0)
        _MESH["s"] = pic.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.FilterMode.kLinear, rot)
    return _MESH["s"]


def background(c, mesh=True):
    cx, cy = DISC_C
    R = DISC_R
    _spot(c)
    c.drawPaint(paint(shader=rad((cx, cy), R + 400, ["#9a9a9a", "#7a7a7a", "#565656", "#3c3c3c", "#2a2a2a"],
                                 [R / (R + 400), (R + 30) / (R + 400), (R + 100) / (R + 400),
                                  (R + 220) / (R + 400), 1.0]), blend="mul"))
    # extra light low on the left (2685, x 300: ~+30 both sides of the rim)
    c.drawPaint(paint(shader=rad((380, 1250), 380, ["#262626", "#1a1a1a", "#00000000"], [0, 0.5, 1.0]), blend="add"))
    with layer(c):
        _spot(c)
        # the honeycomb screen shows where the light is dimmer
        if mesh:
            with layer(c, blend="mul"):
                c.drawPaint(skia.Paint(Shader=_mesh_shader()))
                m = skia.Matrix.Scale(1.0, SPOT_SY)
                m.postTranslate(0, SPOT_C[1] * (1 - SPOT_SY))
                c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(
                    skia.Point(*SPOT_C), SPOT_R, [col("#ffffff"), col("#ffffff"), col("#ffffff00")],
                    [0.0, 0.5, 0.8], skia.TileMode.kClamp, 0, m), BlendMode=skia.BlendMode.kDstOut))
        # the rim of the disc is darker
        c.drawPaint(paint(shader=rad((cx, cy), R, ["#ffffff", "#ffffff", "#b4b4b4"], [0, (R - 260) / R, 1.0]),
                          blend="mul"))
        c.drawPaint(paint(shader=rad((380, 1250), 380, ["#262626", "#1a1a1a", "#00000000"], [0, 0.5, 1.0]),
                          blend="add"))
        fill(c, NOT_DISC, "#fff", blend="dstout", blur=3.0)


NOT_DISC = diff(rect(-400, -1000, 2800, 3200), circle(DISC_C[0], DISC_C[1], DISC_R))


def letter(c):
    with layer(c):
        c.drawPaint(paint("#181818"))
        for sx, sy, a, up in GLOW:
            with layer(c, blend="add", a=a):
                with layer(c, imf=skia.ImageFilters.Blur(sx, sy)):
                    with xf(c, 0, -up):
                        background(c, mesh=False)
                        fill(c, LETTER, "#000")
        fill(c, FOOT_ZONE, "#3b3c40", blend="lighten", blur=25)
        # the two spurs on the left are soft pale greys, darkening towards the stem (2655 luma rows 450 / 700)
        # (five stops each, picked on 2655: spur 1 (380,450) #c5c4cd, (520,450) #7e7d86, (620,450) #363538;
        #  spur 2 (470,700) #a0a0a9, (600,700) #8b8993, (680,700) #5b5a5f)
        fill(c, SPUR1_ZONE, shader=lin((320, 0), (680, 0), ["#c5c4cd", "#c5c4cd", "#7e7d86", "#363538", "#26262600"],
                                       [0, 0.3, 0.6, 0.85, 1.0]),
             blend="lighten", blur=20)
        fill(c, SPUR2_ZONE, shader=lin((410, 0), (740, 0), ["#a0a0a9", "#a0a0a9", "#8b8993", "#5b5a5f", "#26262600"],
                                       [0, 0.3, 0.58, 0.82, 1.0]),
             blend="lighten", blur=20)
        fill(c, FLICK_ZONE, "#727176", blur=22)
        fill(c, CURL_ZONE, "#585960", blur=14)
        fill(c, FLAG_ZONE, "#49484e", blur=12)
        fill(c, FOOT_TIP_ZONE, "#4a4a4e", blur=12)
        fill(c, SPUR3_ZONE, "#7b7a83", blur=10)
        # one soft-edged cut for core and glow together (no dark seam along the edge)
        fill(c, NOT_LETTER, "#fff", blend="dstout", blur=EDGE_BLUR)


EDGE_BLUR = 1.2
SOFT_ZONE = poly("200,330 700,330 650,560 760,640 760,900 200,900")
SOFT_BLUR = 7.0
SPUR1_ZONE = poly("300,330 720,330 720,600 300,600")
SPUR2_ZONE = poly("380,640 740,640 740,840 380,840")
FOOT_ZONE = poly("1395,960 1950,960 1950,1250 1395,1250")
FLICK_ZONE = poly("1041,-323 1101,-343 1201,-373 1311,-383 1311,-313 1241,-273 1171,-223 1111,-173 1061,-193")
CURL_ZONE = ellipse(126, -124, 55, 50)
FLAG_ZONE = ellipse(1691, -329, 90, 30)
FOOT_TIP_ZONE = ellipse(1800, 955, 60, 40, -35)      # the foot's flick (2709: (1798,485))
SPUR3_ZONE = ellipse(405, 1146, 55, 26)              # the small third spur (2709: (403,676))
NOT_LETTER = diff(rect(-200, -700, 2400, 2600), LETTER)
GLOW = [(40.0, 2.0, 0.5, 0.0), (40.0, 2.0, 0.3, 0.0), (110.0, 3.0, 0.55, 0.0), (6.0, 22.0, 0.5, 8.0)]


AX0, AY0, AW, AH = -40.0, -480.0, 2000.0, 2100.0


def _art(cv):
    cv.translate(-AX0, -AY0)
    background(cv)
    letter(cv)
    with clip(cv, SOFT_ZONE):
        with layer(cv, blur=SOFT_BLUR):
            background(cv)
            letter(cv)


def vignette(c):
    c.drawPaint(paint(shader=rad((960, 540), 1150, ["#00000000", "#00000000", "#0000002a", "#00000066"],
                                 [0, 0.55, 0.8, 1.0])))


def draw(c, f, ctx):
    img, _ = ctx.cache("s21_art", AW, AH, _art, res=1.0)
    dx, dy = TX(f), float(TY(f))
    draw_image(c, img, AX0 + dx, AY0 + dy, AW, AH)
    # Watari is typed in frame 2709's screen coordinates
    with xf(c, dx - TX(2709), dy - float(TY(2709))):
        draw_fig(c, dy - float(TY(2709)))
