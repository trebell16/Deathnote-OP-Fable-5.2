"""Shot 16 (frames 2116..2151): extreme close-up of Misa's yellow-green eye and cheek under blue hair."""
import math

from dn import *
import skia

from . import s16_misaeye_eye as E
from . import s16_misaeye_hair as H


CAM = {
    2116: (0.99991, -0.0026, 1.73, -3.82), 2117: (0.99991, -0.0026, 1.73, -3.82), 2118: (0.99988, -0.0040, 1.79, -4.28),
    2119: (0.99990, -0.0034, 1.77, -4.59), 2120: (0.99992, -0.0065, 1.34, -4.52), 2121: (0.99981, -0.0061, 0.69, -3.83),
    2122: (0.99988, -0.0047, 0.09, -3.56), 2123: (0.99986, -0.0103, -0.40, -2.70), 2124: (0.99981, -0.0101, -0.65, -2.33),
    2125: (0.99983, -0.0092, -0.64, -1.41), 2126: (0.99993, -0.0034, -0.13, -0.36), 2127: (1.00002, -0.0032, 0.07, 0.19),
    2128: (1.00000, 0.0000, 0.00, 0.00), 2129: (1.00000, 0.0000, 0.00, 0.00), 2130: (0.99998, -0.0122, -0.57, -0.22),
    2131: (0.99998, -0.0104, -0.93, -0.59), 2132: (0.99994, -0.0182, -1.74, -1.10), 2133: (0.99991, -0.0116, -0.70, -1.19),
    2134: (0.99991, -0.0074, -0.18, -1.25), 2135: (0.99993, -0.0086, 1.21, -1.03), 2136: (1.00002, -0.0041, 2.04, -1.03),
    2137: (0.99987, -0.0034, 3.92, -0.70), 2138: (0.99991, 0.0026, 4.56, -0.50), 2139: (0.99988, 0.0076, 4.86, -0.49),
    2140: (0.99990, 0.0075, 4.86, -0.19), 2141: (0.99993, 0.0038, 4.55, 0.07), 2142: (0.99997, 0.0045, 3.93, 0.34),
    2143: (0.99989, 0.0078, 3.47, 0.64), 2144: (0.99993, 0.0039, 3.13, 0.85), 2145: (0.99988, 0.0037, 2.49, 1.24),
    2146: (0.99988, 0.0027, 2.17, 1.41), 2147: (0.99988, 0.0028, 1.48, 1.74), 2148: (0.99989, -0.0002, 0.43, 1.86),
    2149: (0.99992, -0.0019, -0.13, 1.90), 2150: (0.99993, -0.0037, -0.65, 1.96), 2151: (0.99993, -0.0037, -0.65, 1.96),
}
F0, F1 = 2116, 2151


def cam_matrix(f):
    i = min(max(int(math.floor(f)), F0), F1)
    j = min(i + 1, F1)
    t = min(max(f - i, 0.0), 1.0)
    a, b = CAM[i], CAM[j]
    return sim_matrix(*[a[q] + (b[q] - a[q]) * t for q in range(4)])


def hgrad(x0, x1, stops, y=500.0):
    """Horizontal gradient from (x, colour) stops."""
    return lin((x0, y), (x1, y), [s[1] for s in stops], [(s[0] - x0) / float(x1 - x0) for s in stops])


# ------------------------------------------------------------------------------------------- skin
# skin in shadow: lighter round the eye, darker to the right
SKIN_SH = hgrad(800, 1900, [(800, "#88889d"), (1300, "#88869b"), (1500, "#807e90"), (1750, "#6b6979"),
                            (1900, "#666472")])
# the lit cheek: its upper edge is the edge of the big soft shadow that crosses the face
CHEEK = path("779,476! 850,500 920,522 1002,556 1100,580 1180,594 1256,606 1330,620 1402,638 1460,657 1520,688 "
             "1584,730 1640,773 1684,811 1747,875 1838,943 1920,1002 1990,1045! 1990,1130! 885,1130! 856,1056 820,965 "
             "793,875 770,784 756,720 750,647 752,538")
CHEEK_SH = lin((900, 550), (1800, 1050), ["#e0dced", "#dcdae9", "#cfcfdf", "#a6a4b0"], [0, 0.45, 0.7, 1.0])
# shadow of the hair on the skin: a band along the hair edge, from the top down to the corner of the cheek
HAIR_SHADOW = path("1000,-40! 1000,0 975,55 935,111 885,183 848,233 812,305 795,389 782,444 779,476! 715,480! "
                   "730,364 760,255 835,114 900,0 900,-40!")
# darker skin of the top right corner: everything above the brow, from the strands at x 1400 to the right edge
DARK_TR = path("1380,-40! 1990,-40! 1990,400! 1795,356 1735,319 1676,278 1624,244 1565,211 1506,189 1450,172 "
               "1400,157 1385,100")
DARK_TR_SH = hgrad(1385, 1750, [(1385, "#666479"), (1450, "#5c5a70"), (1560, "#585767"), (1650, "#505060"), (1750, "#4d4d5d")])
LIGHT_TRI = path("1546,61! 1632,145! 1516,114!")
# the brow: a thin line at its outer (left) end that widens into a soft dark band towards the nose
BROW_BAND = path("1400,157! 1450,172 1506,189 1565,211 1624,244 1676,278 1735,319 1795,356! 1795,444! 1728,400 "
                 "1676,348 1624,304 1565,256 1513,222 1450,190 1400,165!")
BROW_LINE = "1196,141,0 1260,146,3 1330,151,6 1400,160,8 1450,175,8 1506,192,7 1565,214,6 1624,247,5 1676,281,4 1735,322,0"
# dark skin right of strand D (down to a crisp edge), the soft shadow along the strand's left side
DARK_R = path("1788,340! 1990,340! 1990,553! 1795,519 1792,470")
D_SIDE = "1735,330,0 1745,400,30 1752,470,30 1750,540,20 1735,600,0"
# shadows round the inner corner: right of the lash tips, under the lower lid, a wedge, a thin fold line
FOLDS = [("1545,535,0 1590,548,10 1640,558,12 1690,580,8 1730,610,0", "#5e5c6e", 4),
         ("1480,560,0 1540,572,14 1600,585,16 1660,600,12 1720,640,0", "#6a687a", 5),
         ("1600,570,0 1640,580,3 1680,585,0", "#4a4858", 1.2), ("1640,545,0 1680,560,3 1700,585,0", "#4a4858", 1.2)]
# lid between the double-eyelid line and the lash band
LID_DARK = path("1010,283! 1040,238 1080,228 1120,223 1160,220 1200,221 1240,226 1280,235 1320,249 1360,264 1410,283 "
                "1440,295 1470,307 1500,321! 1498,366! 1470,357 1430,336 1390,317 1350,304 1305,290 1260,266 1220,259 "
                "1180,257 1140,258 1100,261 1060,265 1030,271")
# long thin dark hair that crosses the outer corner of the eye
HAIR_LINE_1 = "1012,270,5 1018,300,6 1030,345,5 1050,395,4 1075,440,3 1107,482,0"


def skin(c):
    c.drawPaint(paint(shader=SKIN_SH))
    c.drawPaint(paint(shader=lin((0, 40), (0, 260), ["#7b798eb0", "#7b798e00"])))
    fill(c, HAIR_SHADOW, "#626075", blur=2.5)
    fill(c, DARK_TR, shader=DARK_TR_SH, blur=7)
    fill(c, LIGHT_TRI, "#6d6b7b", blur=3)
    fill(c, DARK_R, "#4b4957", blur=3)
    taper(c, D_SIDE, color="#555363", blur=9)
    fill(c, BROW_BAND, "#504e5e", blur=8)
    taper(c, BROW_LINE, color="#2e2c38", blur=1.2)
    for sp, colr, bl in FOLDS:
        taper(c, sp, color=colr, blur=bl)
    fill(c, LID_DARK, shader=hgrad(1000, 1300, [(1000, "#6e6c80"), (1300, "#615d6e")]), blur=3)
    fill(c, CHEEK, shader=CHEEK_SH, blur=1.6)
    with clip(c, CHEEK):
        taper(c, H.TS_SHADOW, color="#8f8da2", blur=1.5)
        taper(c, H.GS, color="#a09eae", blur=1.0)
        taper(c, H.GS_EDGE, color="#6a6880", blur=0.8)


def picture(c):
    """The whole drawing in key-frame (2129) coordinates."""
    skin(c)
    E.eye(c)
    E.fine_hairs(c)
    fill(c, H.RIM_BAND, shader=lin((715, 0), (760, 0), ["#515365", "#5c5e70", "#6c6c7e"]), blur=1.2)
    H.curtain(c)
    H.top_strands(c)
    taper(c, HAIR_LINE_1, color="#1c1b24", blur=0.8)
    H.thin_strand(c)


PAD = 40


def _padded(c):
    c.translate(PAD, PAD)
    picture(c)


def draw(c, f, ctx):
    img, ppa = ctx.cache("s16_art", 1920 + 2 * PAD, 1080 + 2 * PAD, _padded)
    m = skia.Matrix.Concat(cam_matrix(f), skia.Matrix.Translate(-PAD, -PAD))
    m = skia.Matrix.Concat(m, skia.Matrix.Scale(1.0 / ppa, 1.0 / ppa))
    sh = img.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.CubicResampler.Mitchell()), m)
    c.drawPaint(paint(shader=sh))
