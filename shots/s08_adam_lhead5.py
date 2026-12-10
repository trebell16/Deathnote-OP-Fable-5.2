"""from nothing: hair, face, the far-side hair that hangs behind the jaw, and the join to neck and collar. light5_head REPLACES light4_head in LAYERS (light4_marks and light4_chest stay; the neck and the collar's inside of light4_chest are painted over here). The old head modules (s08_adam_light / _lhead3 / _light4) stay importable; none of their drawing data is used."""
from dn import *
import numpy as np
import skia

from .s08_adam_base import *
from .s08_adam_wc import pencil, bloom, scumble
from .s08_adam_bg import beams

F0 = 440                  # the frame most shapes are typed in
SOFTEN = 1.1              # art px: the masses are drawn as one soft layer (it is a wash painting, not line art)
SOFT_INK = 0.45           # ... the features and ink lines as a second, crisper one

# ----------------------------------------------------------------------------- palette (frame: point -> colour)
SK_TEMPLE = "#cfaca4"     # 440: 378,692  skin under the fringe
SK_LOWSH = "#a58582"      # 440: 386,750  the dusky shadow under the lip
SK_CHINLOBE = "#d6beb8"   # 440: 380,760  the chin
SK_CHINGREY = "#a69390"   # 440: 388,765  ... its shaded side
SK_BANDEDGE = "#d2c0b9"   # 440: 366,752  the lit band greys towards the jaw line
SK_FAR = "#dbb5b0"        # 440: 415,724  far cheek
SK_FARTOP = "#a6857d"     # 440: 418,714  far side under the bangs
SK_BETWEEN = "#a1766b"    # 380: 215,802  between mouth and far cheek
SK_LID = "#bda08f"        # 380: 213,753  band under the near eye's dark
C_GLINT = "#f2dcd3"       # 440: 392,687 (1 px)
C_IRIS = "#5d4036"        # 440: 395,695 (1 px)  the dark curve under the wedge
C_EYEBAND = "#e6c6bf"     # 440: 396,697 (1 px)  the pale band under it
C_LOWLINE = "#623e33"     # 440: 395,703 (1 px)
C_FAREYE = "#caada3"      # 440: 425,714 (1 px)
C_NOSELINE = "#6b4842"    # 440: 406,720 (1 px)
C_NOSTRIL = "#67483e"     # 440: 398,721 (1 px)
C_MOUTH = "#654037"       # 440: 378,728 (1 px)
C_UNDERLIP = "#785856"    # 440: 383,744 (1 px)
C_JAWLINE = "#523f3c"     # 440: 360,756 (1 px)
H_LEFT = "#9c6e70"        # 440: 345,668  crown, left
H_LEFTDARK = "#886569"    # 440: 340,672
H_CROWNL = "#b38282"      # 440: 356,655
H_TOP = "#bc8d91"         # 440: 400,636
H_SALMON = "#d19186"      # 440: 374,656  the salmon light
H_LOW = "#774e4b"         # 440: 395,665  dark red under the lit locks
H_LOCK = "#7c4b48"        # 380: 230,694  a dark crimson gap between locks
H_GAP = "#622f2f"         # 440: 388,658 (1 px)  ... its core
H_LOCKB = "#9e6a69"       # 440: 372,645
H_LOCKD = "#ab7b7a"       # 440: 396,659
H_PINKR = "#9b6a64"       # 440: 430,661
H_LITM = "#bb8886"        # 440: 395,648  lit locks
H_LITL = "#ad7e80"        # 440: 350,660
H_LITA = "#b68687"        # 440: 362,647
H_TUFT = "#957b7e"        # 440: 352,645  the loose tuft outside the outline
H_PINKBAND = "#a1716a"    # 440: 446,674
H_GREY = "#75625f"        # 440: 448,660  crown, right
H_GREY2 = "#806967"       # 440: 452,664
H_STREAK = "#ba908d"      # 440: 430,654 (3 x 3)  pale wedge
FR_LEFT = "#624b47"       # 440: 375,678  fringe
FR_DARKEST = "#513e3a"    # 440: 415,700
FR_TEMPLE = "#5e4844"     # 440: 362,700
FR_FAR = "#745755"        # 440: 450,715
FR_FARPINK = "#866d66"    # 440: 438,717 (3 x 3)
FR_ABOVE = "#705955"      # 440: 385,676  the fringe over the near eye
FR_L2 = "#795f5d"         # 440: 360,690  lighter hair at the near temple
FR_L3 = "#846665"         # 440: 365,678  the fringe left of the eye is mid mauve-brown
FR_L4 = "#6e5e5c"         # 440: 350,695
FR_L5 = "#876b6d"         # 440: 340,678
FR_FARLIT = "#966c6d"     # 440: 445,700  a lit lock of the far side
FR_FARDK = "#4f3836"      # 440: 452,725  the far side lower down
FR_FAR3 = "#7a5652"       # 440: 438,695
BK_1 = "#655251"          # 440: 335,720  back hair
BK_2 = "#785e5a"          # 440: 340,740
BK_DARK = "#503e3b"       # 380: 128,790
BK_DARK2 = "#544342"      # 380: 115,770
BK_MID = "#584443"        # 440: 328,735
BK_GREY = "#a99c99"       # 440: 345,703  the grey-white streak over the ear
BK_GREYW = "#c8bcb7"      # 440: 347,709 (3 x 3)
SEAT_L = "#937871"        # 440: 310,720  the form left of the back hair
UN_CHIN = "#7d6561"       # 440: 395,755  right of the chin
UN_1 = "#4f413e"          # 440: 419,750  mass under the far cheek
UN_2 = "#5d4d49"          # 440: 430,745
UN_LOW = "#675a58"        # 440: 420,757
UN_3 = "#7c5a55"          # 440: 445,750
UN_BAND = "#6c514e"       # 440: 442,779  strip over the shoulder line
UN_PINK = "#d2aea8"       # 440: 452,767  the pale band
NK_LIGHT = "#f4dcd0"      # 440: 336,775  lit neck
NK_SHADE = "#94746d"      # 440: 360,780
NK_SHADE2 = "#785b57"     # 380: 175,870
NK_LEFT = "#9f7267"       # 440: 326,800  the strip at the neck's left
NK_ORANGE = "#ab7d64"     # 380: 148,896
NK_ORANGE2 = "#a6725b"    # 440: 346,812
NK_PINK = "#d3a89e"       # 440: 355,812
NK_PINK2 = "#e2b3a1"      # 440: 336,815
CO_LOBE = "#bfabab"       # 440: 395,772  small pale lobe under the chin
CO_DOT = "#958281"        # 440: 393,775 (1 px)
CO_IN1 = "#68625e"        # 440: 392,792  inside of the collar
CO_IN2 = "#7c706d"        # 440: 384,797
CO_LIGHT = "#c6bbb8"      # 440: 388,808
CO_LIGHT2 = "#cac2bd"     # 440: 374,814
INK_OUT = "#574444"       # 440: 447,646 (1 px)  the hair's outline
INK_BODY = "#423432"      # 440: 382,790 (1 px)  the shirt's edge
HG_PALE = "#aa837b"       # 440: 441,766  between that hair and the pale band
C_SLITDASH = "#492c25"    # 440: 426,718 (1 px)  the dark dash under the far eye
H_LOCKLINE = "#49302d"    # 440: 446,731 (1 px)  ink between the far locks
FR_BANG1 = "#634d46"      # 440: 429,715  the bang beside the far eye
FR_BANG3 = "#5b433f"      # 440: 436,727
FR_S1 = "#67504d"         # 440: 415,683  lit locks in the dark of the fringe
FR_S2 = "#6b5551"         # 440: 414,689
SK_DUSKFAR = "#805c54"    # 440: 410,738  under the far cheek
SK_DUSKFAR2 = "#5e4a45"   # 440: 420,741
HG_1 = "#594e4a"          # 440: 414,756  the hair that hangs behind the jaw
HG_2 = "#755e5b"          # 440: 433,773
HG_LIT = "#9b7773"        # 440: 436,760
SK_PEACH = "#e7c3b1"      # 440: 386,708  the skin
SK_UNDERFR = "#bf9e97"    # 440: 380,689  wash shadow under the fringe
SK_NOSESIDE = "#ccaca5"   # 440: 403,714  wash shadow along the nose
SK_WHITECORE = "#f4deda"  # 440: 362,728  the white at the jaw
SK_BANDTOP = "#e0ceca"    # 440: 356,714
SK_GREYSTROKE = "#97817f" # 440: 358,748  grey strokes in the white


def Q(spec, F=F0):
    return P(spec, F)


def G(x0, y0, x1, y1, cols, pos=None, F=F0):
    return lin(A(x0, y0, F), A(x1, y1, F), cols, pos)


def W(c, spec, color, a=1.0, blur=1.5, F=F0):
    """A soft-edged wash (blur in frame-F px)."""
    wash(c, spec, color, a=a, blur=blur, F=F)


def BR(c, spec, color, a=1.0, blur=0.4, F=F0, wk=1.0):
    """A brush stroke whose width is typed point by point ("x,y,w", frame-F px): it swells and tapers by hand."""
    c.drawPath(stroke_path(K(spec, F), wk=wk), paint(color, a, None, None, D(blur, F)))


def INKL(c, spec, w, color, a=0.9, F=F0, gap=0.16, restate=0.0, w0=0.3, w1=0.25, peak=0.5):
    """A thin, uneven, broken ink line: the kit's pencil with more lifts."""
    pencil(c, spec, w, color, a=a, F=F, gap=gap, restate=restate, w0=w0, w1=w1, peak=peak)


# ----------------------------------------------------------------------------- shapes (frame-440 px)
TOP = ("329.5,674.5 333,669.5 337.5,664 342,658 346,651.5 350,646 355,642 360,639.6 366,637 376,633.5 387,631 398,629.8 409,629.6 "
       "420,631.8 430,635.5 439,640.5 447,646.5 453.5,653 458,660 460.5,668")
# the far side: the outline runs down and curls in under the far cheek
RIGHT = "462,677 463,688 463,700 461.8,711 458,718 454.3,724.7 450.2,729.7 445.2,734.7 439.3,738.2"
LOWER = ("434,740.5 428.5,740 424,737 422.5,733.5 424.8,728 426,722 426.5,718 428.5,714.5 428.5,711 426,709.5 422,709.8 418,709.8 "
         "414,710.3 410.2,710.3! "
         "406.5,706 403,699.5 401.4,695 399,690.5 397,686 393,684 387,684! 381,683.5 374.8,686.5 372.4,691 "
         "371.8,699 371.2,704 370.2,709.2! 368.6,705.5 366.8,704.8 366,709.5 363.8,715! 361,710.5 358,708 355.5,708.3 "
         "353,709.5! 350.5,706 347.5,699 343,690 338,682 333,677")
HAIR = TOP + " " + RIGHT + " " + LOWER
# the dark of the fringe (its upper edge is soft: it is drawn blurred inside HAIR)
FR_DARK = ("334,675.5 348,677 363.5,674.5 376,671.5 391,670.5 405,672 417,675 429.6,679.6 439,684 452,686.5 463,688 "
           "463,700 461.8,711 458,718 454.3,724.7 450.2,729.7 445.2,734.7 439.3,738.2 " + LOWER)
# back hair: ragged outer edge, loose ends at the nape
BACK = ("330,675 332.5,683 331,690.5 326,696 322.5,701 318.5,706.5! 321.5,711 319.5,716 316.5,723! 320,727 319.5,733 "
        "318,739.5! 322,742 324,747 325.5,753! 328.5,750.5 331,755.5! 333,748.5 336.5,753.5! 339,746.5 343.5,750.5! "
        "346.5,743.5 350.5,737.5 353,729 352,719 352,709 356,703 362,699 366,690 360,682 348,676 338,673")
FACE = ("372,684 385,680 400,683 412,698 426,705 432,712 432.5,720 429,729 424,735 416,737.5 408,737 402,738.5 398,741 395.5,744 "
        "392.5,750 391.8,758 391.2,765 389,769.5 384.5,771.3 379,771.3 372.8,769.5 368.3,764.5 363.3,758 358.9,751.3 353.9,744.6 "
        "350.3,736 350.2,728 350.4,720 350.4,713.5 353,707 360,699")
# the lit band from the ear down the jaw: about 26 px wide; it ends where the chin begins
BAND = ("350.4,713.5 354,710 360,710 365.5,707 369,710.5 371.5,716 373.5,721.5 375.5,727 378.5,731.5 380,737 380,743 378.5,748.5 "
        "376,752.5 373,757.5 371.5,763 372.8,769.5 368.3,764.5 363.3,758 358.9,751.3 353.9,744.6 350.3,736 350.2,728 350.4,720")
# the chin: a paler lobe under the mouth, grey towards its right and lower edge; it makes the jaw end in a point
CHIN = ("378.5,752 382,751.5 386.5,753 390.5,755.5 391.8,760 391,766 388,769.6 382,771.2 376.5,770.5 372.8,769.5 371.5,764 "
        "373.5,758.5 376,754.5")
# the dusky shadow under the lip and across the far side of the chin
DUSK = ("380,739 384,738 389,738.5 394,739.5 398,742 400,746.5 399.5,752 396,757 392.6,757.5 391,755.5 388,753.5 384,752.5 "
        "380.5,749.5 379.5,743")
# the far side of the face, right of the strand that hangs to the nose tip: in the fringe's shadow
FAR = ("410,711 414,710.3 419,710 423.5,710 427.5,712 427.2,717.5 426.2,722.5 425,728 422.5,733 417,735 410,735.5 404.5,737 "
       "400.5,740.5 397,738 399,733 402,729 404.5,725 407,720.5 409,716")
HANG = ("399.5,746.5 406,745.3 412.7,745 418.5,745.3 423.5,746 428,747.2 431,749.7 434.5,753 437,757.5 438.5,762.5 438.5,768 "
        "437.5,773! 436,770.5 435,778.5! 433,773 431.5,782! 430,775.5 428.5,780! 427,774 426,771.3 423.5,768 418,766.7 "
        "412.7,765.5 406.5,763 401,760.5 399.3,754")
# the dusky strip between the far cheek and that hair (the jaw's underside in shadow)
DUSKFAR = ("400,741.5 404,737.5 410,735.5 417,734.8 423,735.5 428.5,740 434,740.5 439.3,738.2 436,746 431,749.7 428,747.2 "
           "423.5,746 418.5,745.3 412.7,745 406,745.3 399.5,746.5")
NECK = ("343,750 350,744 356,751 362,759 368,766 374,770 382,771.5 390,771 386,781 382.5,790 376,799 371,806 367.5,811 "
        "366.5,818 356,821 344,821.5 332,821 323,819 321,808 321,795 321.5,782 323,770 327,759 333,752")
STREAK = ("331,753 336,751.5 341,754 345.5,760 350,770 354,781 356.5,792 357.5,801 355,806.5 347,804.5 339,804 333,806 "
          "331.5,795 331,780 330.8,765")
COLL_IN = ("390,771.5 391,778 394,782 398.5,781.5 402.5,781 406,792.5 412.5,801.5 404,807 394,812.5 384,816.5 373,819 "
           "367.5,811 371,806 376,799 382.5,790 386,781")

LIT = (
    ("341,674,2 343.5,668,4 346.5,662.5,5.5 350.5,657.5,6 355,653,5.5 360,649,4.5 365,645.5,3", H_LITL, 1.0),
    ("362,649,3 366,645,5 371,642.5,5 376,641,3", H_LITA, 1.0),
    ("378,636.5,2 386,634.5,3.5 394,633.2,4 402,633,4 410,633.6,3.6 420,636,3 428,639.5,2", H_TOP, 0.9),
    ("377,661,2 381.5,657,3.5 386,654,4.5 391,651.5,5 397,649.5,5 403,648,5 409,647,4.5 415,646.3,3.5 421,646,2", H_LITM, 1.0),
    ("383,666.5,1.5 387.5,663.5,2.6 392.5,660.8,3 398,658.8,3.2 404,657.4,3.2 410,656.2,3 416,655.2,2.4 421,654.6,1.5", H_LOCKD, 1.0),
    ("420.5,659.5,1.5 426,660,4 432,661,4.5 437,662.8,3 439.5,664.5,1", H_PINKR, 0.95),
    ("428,668,2 434,668.5,5.5 441,670,7 448,672,6.5 453,674,4 456.5,675.5,1.5", H_PINKBAND, 0.95),
)
GAPS = (
    # the faint line beside the left outline
    "340,671,0.8 341.5,668.5,1.4 343,666,1.6 344.6,664,1.4 346,662.3,0.8",
    # the long line: up the left of the salmon light, then along under the top (dark spots at 375,646.5 and 392,644.4)
    "350.5,676,0.8 352.2,670.5,1.6 354.3,665.4,2 356.3,662.4,2 358.6,659.8,1.8 363,656,1.6 366,653,1.6 370,649.5,1.8 375,646.5,2.6 "
    "378.5,646.2,2 385.5,645.4,1.6 392,644.4,2.4 396.5,643.2,1.4 400.5,642,1.2 406.8,640.9,1.2 411.3,640.7,1.2 416.3,640.3,1.1 "
    "421.3,640,1 428,639.6,0.5",
    "373,668.5,1 376.8,665.4,1.8 381.8,661.6,2.4 385.5,658.8,2.6 390.5,656,2.4 395.5,654.1,2 400.5,652.9,1.8 406.8,652,1.6 "
    "411.5,651,1.4 416.5,650,1.2 423.6,649,0.6",
    "384.3,669.4,1.6 388,667.3,2.2 393,664.8,2 398,662.9,1.8 403,661.6,1.8 407.4,661,1.6 412,660,1.5 416.5,659,1.4 420.2,657.9,1.2 "
    "428,657.3,0.5",
)


def _seat(c):
    """Where the head lies against the forms behind it (no clean edge there)."""
    W(c, "316,694 327,691 333,702 331,722 330,742 333,758 324,768 310,766 302,752 300,732 302,712 307,700", SEAT_L, a=0.85, blur=3.5)
    W(c, "436,746 439.3,738.2 445.2,734.7 450.2,729.7 454.3,724.7 458,718 462,714 470,722 476,738 476,754 470,764 460,766 448,763 "
         "441,758", UN_3, a=1.0,
      blur=3.0)


def _neck(c):
    nk = Q(NECK)
    c.drawPath(nk, paint(shader=G(356, 756, 366, 812, [NK_SHADE2, NK_SHADE]), blur=D(1.2, F0)))
    with clip(c, nk):
        W(c, "321.5,778 330.5,776 331,790 331.5,805 332,820 323,820 321,806 321,792", NK_LEFT, a=0.9, blur=1.0)
        W(c, "332,806 345,803 358,806 367,811 366.5,819 358,824 344,825 332,824", NK_PINK, a=0.9, blur=2.0)
        W(c, "331.5,806 340,805 343,814 341,823 333,823", NK_PINK2, a=0.8, blur=1.6)
        with clip(c, Q("329.6,746 372,746 372,826 329.6,826")):          # the lit streak: a soft wash, firmer on its left
            W(c, STREAK, NK_LIGHT, a=0.9, blur=2.4)
        W(c, "340.5,805 346,803.5 350.5,806 351,812 347.5,816 342,815.5 340,810", NK_ORANGE, a=0.8, blur=1.2)
        W(c, "344,809.5 348,809 349.5,812.5 346.5,815 343.5,813.5", NK_ORANGE2, a=0.8, blur=0.8)
        scumble(c, Q("350,750 364,762 376,772 388,774 384,788 372,802 362,804 358,784"), "l5-nk", 62, 16, [INK_BODY, NK_SHADE2],
                a=0.2, length=(4, 10), width=(0.3, 0.6), jitter=14)
    # the inside of the collar between the neck and the white wing: dark by the wing, pale shirt grey below
    ci = Q(COLL_IN)
    c.drawPath(ci, paint(shader=G(392, 780, 382, 814, [CO_IN2, CO_LIGHT, CO_LIGHT2], [0, 0.4, 1.0]), blur=D(1.0, F0)))
    W(c, "391,783 397,782 402,783 405,792 401,798 394,797 390,790", CO_IN1, a=0.75, blur=2.0)
    scumble(c, ci, "l5-ci", 118, 16, [INK_BODY, CO_IN1], a=0.3, length=(4, 10), width=(0.3, 0.7), jitter=14)


def _back_hair(c):
    bk = Q(BACK)
    fill(c, bk, BK_1, blur=D(1.5, F0))
    with clip(c, bk):
        W(c, "322,704 329,699 334,706 334,722 333,738 328,746 323,740 320.5,728 320.5,714", BK_MID, a=0.45, blur=2.5)
        W(c, "336,712 344,710 349,718 350,730 346,740 340,744 336,734 335,722", BK_DARK, a=0.45, blur=2.5)
        W(c, "337,740 344,738 348,742 345,748 340,750", BK_2, a=0.7, blur=1.6)
        BR(c, "327,694,2 322.5,706,5 321,720,6 322.5,734,5 326.5,746,3.5 331,755,0.8", BK_DARK2, a=0.6)
        BR(c, "342,688,2 344.5,695,4.5 348,703,5 351.5,710,3.5 353.5,715,1", FR_DARKEST, a=0.85)
        scumble(c, bk, "l5-bk", 80, 40, [INK_BODY, BK_DARK], a=0.25, length=(5, 12), width=(0.3, 0.7), jitter=16)
    # the grey-white streaks: one down the back hair, a broad one over the ear that runs into the lit jaw
    BR(c, "331.5,687,1.5 333.5,693,4.5 336,700,5.5 338.5,707,4.5 340.5,713,2.5 341.5,716.5,1", BK_GREY, a=0.8, blur=1.0)
    BR(c, "340,699,1.5 344,704.5,6 348,709.5,7.5 352,714,6.5", BK_GREYW, a=0.85, blur=0.9)
    BR(c, "328,712,1 327,722,3 328.5,732,3 331,740,1", BK_GREY, a=0.35, blur=1.0)
    BR(c, "324,706,1 323,714,2.5 323.5,722,2.5 325.5,730,1", BK_GREY, a=0.3, blur=1.0)
    BR(c, "345,720,1 346.5,727,3 346,734,3 344,740,1", BK_2, a=0.6, blur=1.0)


def _hang(c):
    """The far-side hair that hangs behind the jaw (hair, not a mass on the chin), the pale band right of it."""
    W(c, "392,746 399.5,746.5 399.3,754 401,760.5 398,765 393,769.5 391.5,762 391.8,754", UN_CHIN, a=0.95, blur=1.2)
    W(c, "427,772 436,775 446,774.5 456,773.5 464,773 464.5,776 455,777.5 444,781 434,784 427.5,786", UN_BAND, a=0.85, blur=1.2)
    hg = Q(HANG)
    c.drawPath(hg, paint(shader=G(414, 747, 436, 780, [UN_1, HG_1, HG_2], [0, 0.4, 1.0]), blur=D(0.9, F0)))
    with clip(c, hg):
        W(c, "400,756 410,757.5 420,760.5 426,766 420,768 410,765 401,761.5", UN_LOW, a=0.6, blur=1.6)
        scumble(c, hg, "l5-hg", 52, 34, [INK_BODY, UN_1], a=0.22, length=(5, 12), width=(0.3, 0.7), jitter=14)
    W(c, "436,752 441,755.5 446,760 449,766 448,772 443,773 439.5,770 439,763 437.5,757", HG_PALE, a=0.85, blur=1.5)
    BR(c, "435.5,754,1 438,758.5,2.4 439.5,764,2.4 439.5,769.5,1.2", HG_LIT, a=0.7, blur=0.8)
    W(c, "443.5,759.5 449,758 456,758.8 462,761.5 463.5,767 460,771 452.5,772 449.5,768.5 446.5,763.5", UN_PINK, a=0.85, blur=1.5)
    # the small pale lobe under the chin
    fill(c, Q("390.5,768.5 395,767 399,770 399.8,776 397.5,781 393.5,781.5 390.5,777"), CO_LOBE, blur=D(0.6, F0))


def _face(c):
    fa = Q(FACE)
    fill(c, fa, SK_PEACH, blur=D(0.6, F0))                                  # one warm skin tone
    with clip(c, fa):
        # wash shadows (soft, a little grain): under the fringe, down the temple side, along the nose
        W(c, "370.5,689 375,685.5 381,683.8 387,684.5 390.5,689.5 392,695 388,697.5 382,697 377,699 373.5,704 370.8,700", SK_UNDERFR,
          a=0.9, blur=2.2)
        W(c, "371,700 375,698 377.5,703 375.5,709 372,711.5 370.6,706", SK_TEMPLE, a=0.5, blur=2.0)
        W(c, "399.5,703 404,705.5 407.5,709.5 406.5,716 404,721.5 401.5,725.5 399.5,720 400.5,713 399,707.5", SK_NOSESIDE, a=0.6,
          blur=1.5)
        scumble(c, Q("370.5,688 388,684 392,696 378,700 372,706"), "l5-g1", 24, 22, [SK_TEMPLE, SK_UNDERFR], a=0.35, length=(2.5, 6),
                width=(0.4, 0.8), jitter=30)
        scumble(c, Q("399,702 408,708 406,722 400,724"), "l5-g2", 70, 10, [SK_TEMPLE, SK_UNDERFR], a=0.3, length=(2.5, 6),
                width=(0.4, 0.8), jitter=30)
        # the white: a fluffy highlight along the jaw's edge only: a soft core, shorter strokes that leave its inner
        # edge ragged, the paler chin, grey strokes in it
        BR(c, "352,711,2 354,714.5,5 357,718,6 360.5,720.5,4", SK_BANDTOP, a=0.55, blur=1.5)
        BR(c, "354.5,716,3 356,721.5,8 358,728,13 361.5,736,14 365.5,744,14 370,751.5,13 375,758.5,12 380,764.5,9 384.5,768.5,5",
           SK_WHITECORE, a=1.0, blur=2.0)
        BR(c, "366,711.5,1.5 369.5,715.5,4 372,720.5,4 373.5,725,1.5", SK_WHITECORE, a=0.7, blur=1.6)
        BR(c, "361,716,2 365,721.5,6 368.5,727.5,7 371,733,5 372.5,737,2", SK_WHITECORE, a=0.9, blur=1.6)
        BR(c, "368,731,2 372,736.5,6 376,741,6.5 379,745,4 380.5,748,1.5", SK_WHITECORE, a=0.85, blur=1.6)
        BR(c, "371.5,742,2 375.5,747,6.5 378.5,751.5,6 380.5,755,2.5", SK_WHITECORE, a=0.9, blur=1.6)
        BR(c, "378,734.2,1.5 382,735.2,4 386.5,736.2,4.2 390,737.2,2", SK_CHINLOBE, a=0.7, blur=1.2)          # light under the mouth
        BR(c, "378.5,755,3 382,758.5,8 385,762.5,9 387.5,766.5,6 388.5,769.5,2", SK_CHINLOBE, a=0.95, blur=1.4)
        W(c, "385.5,757.5 391,758.5 391.5,765 388.5,769.6 384,770.5 384,763.5", SK_CHINGREY, a=0.8, blur=1.4)
        W(c, "356,744 360,748.5 364.5,754.5 369,760.5 372,766 368.5,766.5 364,761 359.5,755 355.5,749", SK_BANDEDGE, a=0.8, blur=1.2)
        for s_, a_ in (("355,727,0.6 357,734,1.6 360,741,1.8 363.5,748,1.6 367.5,754.5,1.2 371,759.5,0.6", 0.35),
                       ("359.5,722,0.6 362,730,1.4 365.5,738,1.6 369.5,745.5,1.2 373,751,0.6", 0.25),
                       ("366,742,0.6 370,749,1.4 374.5,755.5,1.4 379,761,0.8", 0.28),
                       ("354,716,0.5 355.5,721,1.2 357.5,725.5,0.6", 0.3)):
            BR(c, s_, SK_GREYSTROKE, a=a_, blur=0.6)
        # the far side, right of the strand: the far cheek seen past the nose: dim under the bangs, its pink light
        # below, dusk towards the jaw
        fill(c, Q(FAR), SK_FARTOP, blur=D(0.8, F0))
        W(c, "410.5,720 414,718.5 418,719.5 420.5,723 420,727.5 416.5,730.5 412,730.5 409.5,727 409.5,723", SK_FAR, a=0.95, blur=1.8)
        W(c, "401,733 406,731 413,731.5 420,731 424.5,729 424,734.5 417,736.5 409,737 402,739.5", SK_DUSKFAR, a=0.6, blur=1.6)
        W(c, "397.5,731 402,729.5 407,733 407.5,739 402,742 397,741 395.5,736", SK_BETWEEN, a=0.6, blur=1.2)
        W(c, "392,746 396,743 399.5,741 398,750 393.5,757 391.5,764", UN_CHIN, a=0.6, blur=1.4)                 # the chin turns away
        bloom(c, fa, "l5-f", [SK_WHITECORE, SK_FAR, SK_UNDERFR], 6, size=(3, 7), a=(0.06, 0.14), blur=2.0, F=F0)


def _dusk(c):
    """The shadow under the lip: a dusky zone that runs across the far side of the chin into the dark mass."""
    c.drawPath(Q(DUSKFAR), paint(shader=G(404, 741, 434, 743, [SK_DUSKFAR, SK_DUSKFAR2, UN_2], [0, 0.55, 1.0]), blur=D(1.2, F0)))
    W(c, DUSK, SK_LOWSH, a=0.95, blur=1.4)
    W(c, "381,740 384.5,739.5 387.2,741.5 387,745.2 384,746.2 381,744.6", C_UNDERLIP, a=0.45, blur=1.6)


def _hair(c):
    ha = Q(HAIR)
    c.drawPath(ha, paint(shader=G(332, 668, 460, 664, [H_LITL, H_LITM, H_PINKBAND, H_PINKR], [0, 0.45, 0.75, 1.0]),
                         blur=D(0.5, F0)))
    with clip(c, ha):
        W(c, "330,675 334,669 340,663 346,662 345,670 341,677 335,680", H_LEFTDARK, a=0.7, blur=2.0)
        W(c, "343.5,656 346.5,651 350.5,646 355.5,642 360.5,639.8 365.5,637.5 357.5,643 350.5,649.5", H_TUFT, a=0.8, blur=0.8)
        W(c, "434,640 444,645 453,653 459,663 453,666 445,661 437,655 431,647", H_GREY, a=0.9, blur=2.0)
        W(c, "446,654 454,658 459,666 455,668 448,664", H_GREY2, a=0.8, blur=1.5)
        W(c, "380,673 388,667.5 398,663.5 410,661 420,660.5 416,668 404,669 392,672 384,676", H_LOW, a=0.75, blur=1.6)
        for s_, col_, a_ in LIT:
            BR(c, s_, col_, a=a_, blur=0.9)
        W(c, "369,654 372.5,651 378,650.5 381.5,653.5 382,658 379,661 373.5,661.5 369.5,659", H_SALMON, a=1.0, blur=1.2)
        W(c, "374,645.5 377,644.5 379,646 378.5,648.5 375.5,649", H_LOCKB, a=0.8, blur=1.0)
        # the dark fringe, soft upper edge
        c.drawPath(Q(FR_DARK), paint(shader=G(340, 690, 462, 705, [FR_L5, FR_L3, FR_LEFT, FR_DARKEST, FR_FAR], [0, 0.2, 0.3, 0.62, 1.0]),
                                     blur=D(2.0, F0)))
        W(c, "402,690 414,686 426,688 432,694 433,704 429,709 420,707 412,706 406,703 403,698", FR_DARKEST, a=0.7, blur=2.0)
        W(c, "433,688 441,690 444,698 440,703 435,700", FR_FAR3, a=0.7, blur=1.6)
        W(c, "439,683.5 448,684 457,686 462,690.5 457,694.5 447,694 440,691", FR_FARLIT, a=0.9, blur=1.5)
        W(c, "356,699 362,696 369,698 370.5,706 368,712 364.5,714.5 360,709 356.5,704", FR_TEMPLE, a=0.6, blur=1.6)
        W(c, "352,684 360,681 368,684 369,692 363,696 356,695 352,690", FR_L2, a=0.9, blur=1.6)
        W(c, "341,683 349,681 356,686 360,692 360,700 356,706 351,707 346,699 342,691", FR_L4, a=0.8, blur=1.6)
        W(c, "372,676 384,672 396,673 400,680 394,685 384,684 375,686", FR_ABOVE, a=0.6, blur=1.6)
        # the far side: the bangs fall across the far cheek as separate locks: a dark one beside the far eye, a
        # pink-lit strand, a dark one, a long lit lock, a lit lock at the outline; the hair under the cheek dark
        W(c, "440,722 449,718 456,721 452,729 445,736 437,740 430,740.5 427,736 433,729", FR_FARDK, a=0.6, blur=1.5)
        BR(c, "430,697,2 430.2,705,4.5 429.5,713,5 428,721,4.5 426,729,3.5 423.5,735.5,1.5", FR_BANG1, a=0.9, blur=0.6)
        BR(c, "437.5,699,1.5 438.2,709,3.5 437,719,4 434,728,3.5 430,735,2.5 426.5,739,1", FR_BANG3, a=0.9, blur=0.6)
        BR(c, "442,701,0.8 440.8,707,2 438.8,712.5,2.6 436.6,717.5,2.4 434.5,722,1.4 433,725,0.6", FR_FARPINK, a=0.95, blur=0.5)
        BR(c, "444,688,2 445.8,694,4.6 446.6,701,5.6 446,708,5.2 444.6,715,4.2 442,722,2.8 438.5,730,1", FR_FARLIT, a=1.0, blur=0.7)
        BR(c, "452,688,1.5 453.4,693,4 454.3,699,4.2 454.5,705,2.6 454,709,0.8", FR_FARLIT, a=0.95, blur=0.7)
        # lighter streaks in the fringe over the brow (it is locks, not one mass)
        BR(c, "352,684,1 355.5,692,3 358,700,3 360.5,707,1.5", FR_ABOVE, a=0.5, blur=0.8)
        BR(c, "376,677,1 384,675,3 392,676.5,2.6 397.5,680,1", FR_ABOVE, a=0.5, blur=0.8)
        BR(c, "408,678,1 418,680,3 428,684.5,3 436,690,1.5", FR_ABOVE, a=0.4, blur=0.8)
        BR(c, "403,677.2,0.8 408,679.6,2 413,682,2.4 418.5,684,2.2 424.5,685.4,2 430,686,1.6 435.2,686.2,0.8", FR_S1, a=1.0, blur=0.5)
        W(c, "408,685.5 414,686 420,688.5 421,692.5 416,694 410,692 407.5,689", FR_S2, a=0.9, blur=1.5)
        BR(c, "408.5,685.8,0.8 412,687.6,2.6 415.5,689.6,3 418.5,691.4,2.2 420.5,692.6,0.8", FR_S2, a=1.0, blur=0.5)
        BR(c, "420,692.4,0.8 424,694.8,1.8 428,697.4,1.8 431.5,700,0.8", FR_S2, a=0.9, blur=0.5)
        BR(c, "406,695.5,0.6 411,697.5,1.4 416.5,700,1.6 421.5,703,1.4 425.5,706,0.6", FR_S1, a=0.9, blur=0.5)
        BR(c, "424,688.5,0.6 428.5,690.5,1.6 433,693,2 437,696.5,1.6 440,700,0.6", FR_FAR3, a=0.8, blur=0.5)
        bloom(c, ha, "l5-h", [H_LOW, H_CROWNL, H_LEFT], 12, size=(3, 8), a=(0.06, 0.16), blur=2.0, F=F0)
        scumble(c, Q("340,672 352,652 372,640 400,634 426,640 440,652 430,662 400,660 376,668 356,678"), "l5-cr", -24, 70,
                [H_GAP, H_LOW], a=0.1, length=(5, 13), width=(0.3, 0.7), jitter=10)
        scumble(c, Q(FR_DARK), "l5-fr", 68, 90, [INK_BODY, FR_DARKEST], a=0.2, length=(5, 12), width=(0.3, 0.7), jitter=16)


def _features(c):
    W(c, "390.5,693.5 396,698 402,695.5 404,699.5 402.5,705 396,707.5 391.5,707 389.5,699.5", SK_LID, a=0.6, blur=0.8)
    BR(c, "389.8,691.7,1.2 392.5,694.1,2.6 395.2,696.1,3.6 397.2,696.7,3.8 399.2,695.5,2.6 400.8,694.1,1.2", C_IRIS, a=1.0, blur=0.3)
    fill(c, Q("394.2,694.6 396.6,694.2 398.8,695.4 399,697.6 397,698.8 394.8,698"), C_IRIS, blur=D(0.4, F0))
    BR(c, "393,700.5,1 396,699.5,2.6 399.5,697.9,3 402.5,696.3,1.5", C_EYEBAND, a=0.95, blur=0.4)
    BR(c, "391,705.7,0.8 393.8,704.9,1.6 396.4,704.1,1.8 399,703.3,1.8 401.4,702.5,1.2", C_LOWLINE, a=0.75, blur=0.3)
    # the thin line beside the nose (a strand of the fringe that hangs to the nose tip), the nostril
    BR(c, "409.6,711,0.8 408.6,714,1.5 407.7,715.7,1.7 406.6,718.8,1.7 405.4,721.8,1.6 404,725.5,1.5 402.7,728.8,0.8", C_NOSELINE,
       a=1.0, blur=0.3)
    BR(c, "394.8,720.8,1.6 396.8,721.2,3.4 399,722,3.4 400.6,723,1.6", C_NOSTRIL, a=0.95, blur=0.7)
    BR(c, "424.2,717.8,0.8 425.8,718.5,1.7 427.6,718.2,0.8", C_SLITDASH, a=0.9, blur=0.3)                  # under the far eye
    for s_ in ("416,709.5,0.5 414.6,714,1.1 412.6,718.5,0.5", "421.5,709.8,0.5 420.6,714.5,1.1 419.2,718,0.5"):  # bangs across the cheek
        BR(c, s_, FR_BANG1, a=0.4, blur=0.5)
    # mouth: heavy at its near end, thinner across, the far corner turning down; the shadow under the lip
    BR(c, "375.8,728,2.4 378.5,729,3 382,730.2,2.8 386,731.4,2 390.5,732.8,1.7 394.5,734.4,1.8 397.3,737.6,2.4 398.8,740.8,2.2 "
       "399.6,743.2,1", C_MOUTH, a=0.95, blur=0.8)
    # the jaw's contour under the lit band: heavy down to the chin, faint under it
    INKL(c, "350.3,735.3 351.8,740 353.9,744.2 356.2,747.8 358.9,750.9 361,754.2 363.3,757.6 365.8,761 368.3,764.2 370.6,766.9 "
            "372.8,769.2", 2.0, C_JAWLINE, a=0.95, gap=0.1, w0=0.4, w1=0.9)
    INKL(c, "372.8,769.4 376.5,770.6 380.5,771.2 384,771 387,770.3", 1.3, C_JAWLINE, a=0.6, gap=0.15)
    # the dot on the small lobe under the chin
    BR(c, "392,774.5,1.5 393.5,775.3,2.2 394.5,776.5,1", CO_DOT, a=0.9, blur=0.3)


def _glints(c):
    """The two lights of the eyes: the brightest, crispest marks of the head."""
    fill(c, Q("388,685 392,684.2 395.4,685 397.6,691.6 395.2,693.6 391.2,690.8 388.2,688"), C_GLINT, blur=D(0.3, F0))
    fill(c, Q("423.6,710.6 425.2,709.8 427,710.6 427.8,713.5 427.4,716.4 425.8,717.4 424.2,716.6 423.4,713.6"), C_FAREYE,
         blur=D(0.3, F0))                                                   # the far eye: a small pale slit


def _ink(c):
    """Ink: the gaps between the crown's locks, the hair's outline (thin on the left, heavy over the top right,
    broken), strands, the collar's edges."""
    with clip(c, Q(HAIR)):
        for i_, s_ in enumerate(GAPS):                      # thin ink lines; the one at the left is fainter
            BR(c, s_, H_LOCK if i_ < 1 else H_GAP, a=0.6 if i_ < 1 else 0.9, blur=0.3)
        # two pale wedges in the grey of the crown's right side
        fill(c, Q("423.6,649.2 427,646.5 430.5,644.2 432.6,643.6 430.8,646.4 427.8,649 424.5,650.2"), H_STREAK, blur=D(0.4, F0))
        fill(c, Q("425.8,657 429,653.5 432.5,651 434.7,650.8 433.5,654 430,656.5"), H_STREAK, a=0.9, blur=D(0.4, F0))
    INKL(c, "329.5,674.5 333,669.5 337.5,664 343,657 350,649 357,643", 2.0, INK_BODY, a=1.0, gap=0.12, w0=0.5, w1=0.8)
    INKL(c, "357,643 366,637.5 376,633.5 387,631 398,629.8 409,629.6", 1.9, INK_OUT, a=1.0, restate=0.2, gap=0.14,
         w0=0.8, w1=0.9)
    INKL(c, "409,629.6 420,631.8 430,635.5 439,640.5 447,646.5 453.5,653 458,660 460.5,668", 2.3, INK_BODY, a=1.0, restate=0.25,
         gap=0.1, w0=0.7, w1=0.8)
    INKL(c, "460.5,668 462,677 463,688 463,700 461.8,711 458,718", 1.9, INK_BODY, a=0.95, w0=0.9, w1=0.6, peak=0.3, gap=0.14)
    BR(c, "457.5,718.5,1.5 454.3,724.7,3 450.2,729.7,3.6 445.2,734.7,3.2 439.3,738.2,1.5", H_LOCKLINE, a=0.9, blur=0.4)
    INKL(c, "450,688 451,702 450,714 447,724 442,733", 1.2, H_LOCKLINE, a=0.85)
    INKL(c, "371.2,704 371.8,699 372.4,691 374.8,686.5 381,683.5 387,684", 1.3, FR_DARKEST, a=0.8)
    INKL(c, "397,686 399,690.5 401.4,695 403,699.5 406.5,706 410.2,710.3", 1.2, FR_DARKEST, a=0.7)
    # strands of the fringe: from the crown down over the brow to the near temple; down the far side
    for s_, w_, a_ in (("430,682 415,679 400,679 386,681.5 376,686 371.5,694", 1.2, 0.6),
                       ("445,690 430,688 416,690 406,696 402,703", 1.1, 0.5),
                       ("362,680 358,690 357.5,700 361,708", 1.0, 0.7), ("352,680 349,690 349.5,700 352,707", 1.0, 0.65),
                       ("344,679 341.5,688 342.5,697", 0.9, 0.5), ("369,679 366.5,688 367,697 368.5,704", 0.9, 0.55),
                       ("433.5,696 434.2,707 433,717 430.5,726 427,733", 1.0, 0.7), ("457,686 459,698 458.5,709 455.5,718", 1.0, 0.6),
                       ("441,686 442.5,694 442.8,700", 0.9, 0.5),
                       ("401,680 407,683 413.5,686 420,688.5 427,690", 0.9, 0.6), ("404,690.5 410,693.5 416,697 421,701.5", 0.9, 0.55),
                       ("412,676 419,679 426,681.5 433,683", 0.9, 0.5)):
        INKL(c, s_, w_, FR_DARKEST, a=a_)
    INKL(c, "347,648 350.5,644.5 355,641.8 360,639.6", 1.0, INK_OUT, a=0.6)               # the loose tuft's outer edge
    for s_ in ("344,668 347.5,661.5 352,656", "392,650.5 400,648.2 408,647", "384,636.8 394,635 404,634.6", "430,663.5 438,664.5 445,666.5",
               "436,671.5 444,672 451,673.5"):                                             # short strokes inside the lit locks
        INKL(c, s_, 0.9, H_GAP, a=0.5)
    # loose ends at the nape
    for s_, w_, a_ in (("324,738 325,748 328.5,757", 1.2, 0.8), ("334,744 334.5,752 337.5,759", 1.1, 0.75),
                       ("341,742 342.5,749 346,754", 1.0, 0.7), ("320.5,716 319,728 320.5,740", 1.1, 0.65),
                       ("328,744 327.5,753 330,761", 1.0, 0.6), ("317.5,728 316,738 318.5,747", 0.9, 0.5)):
        INKL(c, s_, w_, BK_DARK, a=a_)
    # strands of the hair that hangs behind the jaw, loose ends below its ragged edge
    for s_, w_, a_ in (("402,748.5 409,750.5 416,754.5 421.5,760 425,766", 1.0, 0.6),
                       ("410,746.5 418,749.5 425.5,754.5 430.5,761.5 433,770 433.5,779", 1.1, 0.7),
                       ("421,746.5 428,750.5 433.5,756 436.5,763 437,770", 1.1, 0.7),
                       ("431,750.5 437,755 442,760.5 445.5,767", 0.9, 0.4), ("433.2,779.5 433.4,785", 0.9, 0.6),
                       ("430.5,779 430,783.5", 0.9, 0.55), ("436,776.5 436.6,781", 0.8, 0.5)):
        INKL(c, s_, w_, H_LOCKLINE, a=a_)
    # the shirt's edge: it drops from the chin, then sweeps down to the left across the neck; the wing's left edge
    INKL(c, "390,771 386,781 382.5,790 376,799 371,806 367.5,811", 1.9, INK_BODY, a=0.95, restate=0.2, gap=0.1, w0=0.5, w1=0.5)
    INKL(c, "400.8,763 401.5,772 402.5,781 406,792.5 412.5,802 420,812", 1.9, INK_BODY, a=0.95, gap=0.1, w0=0.5, w1=0.6)


def _unbeam(c):
    x0, y0 = A(300, 610, F0)
    x1, y1 = A(480, 790, F0)
    b = (x0, y0, x1, y1)
    with clip(c, union(union(Q(HAIR), Q(FACE)), union(Q(BACK), Q(HANG)))):
        with layer(c, blend="burn", bounds=b):
            c.drawPaint(paint("#ffffff"))
            with layer(c, blend="diff", bounds=b):
                c.drawPaint(paint("#000000"))
                beams(c)


def light5_head(c):
    x0, y0 = A(286, 606, F0)
    x1, y1 = A(492, 840, F0)
    with layer(c, blur=SOFTEN, bounds=(x0, y0, x1, y1)):
        _seat(c)
        _neck(c)
        _back_hair(c)
        _hang(c)
        _face(c)
        _dusk(c)
        _hair(c)
    with layer(c, blur=SOFT_INK, bounds=(x0, y0, x1, y1)):
        _features(c)
        _ink(c)
    _glints(c)
    _unbeam(c)
