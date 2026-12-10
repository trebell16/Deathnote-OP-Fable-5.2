from dn import *
import skia

from .s21_watari_fig_hat import draw_hat, draw_collar, draw_front, draw_buttons
from .s21_watari_fig_arms import draw_left_arm, draw_right_arm
from .s21_watari_fig_body import draw_body

INK = "#09090a"
OUTL = "#2a2a30"         # thin dark outline against the light

# =========================================================================================== construction
SIL = path(
    "832,86! 830,70 836,56 846,45! 856,34 868,22 880,10 890,2 900,-6 916,-14 935,-19 955,-20 973,-17 991,-8 1004,6 "
    "1020,20 1038,32 1054,45 1063,57 1069,72! "
    # brim: back right edge, its right corner, a little way down its front edge
    "1092,86 1117,104 1142,129 1167,158 1182,182 1187,197 1185,214 1179,238! "
    # the turned-up collar's edge, then the right shoulder
    "1181,248 1197,269 1214,289 1230,307 1241,319! 1263,329 1286,341 1308,356 1330,362 1350,368 1361,385! "
    # right arm, outer contour (bulging at each fold), right hand
    "1363,410 1366,435 1370,459 1373,487 1375,512 1373,534 1370,559 1367,590 1364,621 1366,651 1362,677 1356,695 "
    "1351,714 1351,744 1349,770 1343,788 1340,803 1342,814 1351,832 1354,847 1351,866 1345,881 1342,892 1343,907 "
    "1345,929 1342,951 1338,962 1337,980! 1336,1005 1332,1030 1326,1044 1318,1051! 1302,1080 1296,1100! "
    "643,1100! "
    # left hand (its outer edge), cuff, left arm outer contour up to the shoulder corner
    "641,1080 636,1061 627,1043 618,1022! 616,1024 607,1027 585,1038 563,1037 555,1027 546,1009 533,987 "
    "522,964 511,946 505,927 500,912 485,894 468,875 459,857 455,835 441,813 431,787 424,761 420,731 418,701 "
    "422,679 433,661 448,646 470,631 474,617 480,605 482,589 484,567 488,549 498,533 511,520 518,510 518,500 "
    "523,489 529,477 531,461 533,439 537,417 543,392 551,371 561,350! "
    # left shoulder top, the turned-up collar's edge up to the brim
    "585,346 608,342 630,333 650,325 672,317! 678,316 689,302 702,287 716,271 727,258 734,251! "
    # brim: front left edge up to the left corner, back left edge up to the crown
    "733,230 725,205 723,186 731,169 757,143 783,118 808,99 825,90")
# the gap of light between his left arm and the body
GAP = path("654,696! 656,705 659,720 681,742 687,753 683,775 685,798 689,812 682,827 679,846! 676,826 666,812 "
           "655,798 652,779 655,761 637,748 633,738! 646,727 652,712")
FIG = diff(SIL, GAP)

GX0, GY0, GW, GH = 300.0, -110.0, 1200.0, 1240.0
_GLOW = {}
GLOW_RES = 0.5
NO_OUTLINE = rect(700, 60, 150, 200)
EDGE_SOFT = 1.5           # px of softness of the silhouette edge
NOT_FIG = diff(rect(GX0 - 40, GY0 - 40, GW + 80, GH + 80), FIG)
FIG_WIDE = rect(GX0, GY0, GW, GH)
SOFT = 1.2                # px (at 1080p) of softness over the whole figure


def _blurred(img, sigma):
    surf = new_surface(img.width(), img.height())
    cv = surf.getCanvas()
    cv.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear),
                 skia.Paint(ImageFilter=skia.ImageFilters.Blur(sigma, sigma)))
    return surf.makeImageSnapshot()


def _glow_images():
    if "a" not in _GLOW:
        from . import s21_watari as W
        surf = new_surface(int(GW * GLOW_RES), int(GH * GLOW_RES))
        cv = surf.getCanvas()
        cv.scale(GLOW_RES, GLOW_RES)
        cv.translate(-GX0, -GY0)
        with xf(cv, W.TX(2709), float(W.TY(2709))):      # art coordinates -> screen coordinates of frame 2709
            W.background(cv, mesh=False)
            W.letter(cv)
        fill(cv, FIG, "#000000")
        img = surf.makeImageSnapshot()
        _GLOW["a"] = _blurred(img, 4.0 * GLOW_RES)
        _GLOW["b"] = _blurred(img, 14.0 * GLOW_RES)
        _GLOW["c"] = _blurred(img, 30.0 * GLOW_RES)
    return _GLOW["a"], _GLOW["b"], _GLOW["c"]


def draw_fig(c, off=0.0):
    """off = how far the figure is shifted down on screen relative to frame 2709 (screen y = y + off)"""
    with layer(c, bounds=(GX0, GY0, GX0 + GW, GY0 + GH)):
        with clip(c, FIG_WIDE):
            with layer(c, blur=SOFT):
                c.drawPaint(paint(INK))
                draw_front(c)
                draw_left_arm(c)
                draw_right_arm(c)
                draw_body(c)
                draw_collar(c)
                draw_buttons(c)
                draw_hat(c)
            ga, gb, gc = _glow_images()
            draw_image(c, ga, GX0, GY0, GW, GH, a=0.40, blend="screen")
            draw_image(c, gb, GX0, GY0, GW, GH, a=0.15, blend="screen")
            draw_image(c, gc, GX0, GY0, GW, GH, a=0.22, blend="screen")
        fill(c, NOT_FIG, "#fff", blend="dstout", blur=EDGE_SOFT)
    with clip(c, NO_OUTLINE, diff_=True):
        stroke(c, FIG, OUTL, 1.6, a=0.85, closed=True, blur=1.0)
