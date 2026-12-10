"""light_head3 in LAYERS; the old modules stay importable). three-quarter view seen from below. The face axis runs from the crown (upper right) to the chin (lower left). CROWN: a red-brown dome whose strands sweep from the lower left up over the top to the right and down the far side: dark crimson bands, lighter bands between them, a salmon light on the left, short pale streaks at the upper right. FRINGE: a dark brown mass under the crown whose locks sweep the other way, from the far side over the brow to the near temple: three small tips on the temple, a notch with the near eye in it, a pointed lock that crosses below that eye, a pink-lit lock beside the far eye. BACK HAIR: a soft grey-brown mass behind the jaw with locks of different lengths, a grey streak of light and a pale band beside the cheek; the last lock runs along the jaw to the chin. FACE: the side plane from the ear to the pointed chin is nearly white (lit from the upper left), the front plane is peach, the far cheek pink-brown; under the far cheek and jaw a brown shadow. Near eye: a white wedge right under the fringe, a dark lash stroke. Far eye: a white dot under a dark lid. Nose from below: two dark nostril marks either side of a pale tip, the far contour of the bridge. Mouth: a slanted dark line whose far corner hooks down, a mauve shadow under the lower lip. NECK: wide, running down-left to the chest: lit on its left, in the jaw's shadow on its right. CHEST: a long flesh-coloured opening with heavy pencil edges (the right one bulges), collar-bone mark, breastbone line. COLLAR: the white V-shaped wing right of the neck, the grey inside of the collar. Lines are the kit's pencil; tones are soft washes; hatching is the kit's seeded scumble inside typed zones."""
from dn import *
import numpy as np
import skia

from .s08_adam_base import *
from .s08_adam_wc import pencil, pencils, pool, bloom, scumble
from .s08_adam_light2 import light_marks

F4 = 400
KH = dict(F=F4)
K5 = dict(F=454)
HINK = "#33242a"          # pencil in the hair
FINK = "#3a2826"          # pencil in the face
BINK = "#3a2c2c"          # pencil of the body


def Q(spec):
    return P(spec, F4)


def Q5(spec):
    return P(spec, 454)


def G(x0, y0, x1, y1, cols, pos=None, F=F4):
    return lin(A(x0, y0, F), A(x1, y1, F), cols, pos)


def W(c, spec, color, a=1.0, blur=1.5, F=F4):
    wash(c, spec, color, a=a, blur=blur, F=F)


def S(c, spec, w, color, a=1.0, blur=0.8, w0=0.3, w1=0.2, peak=0.5, F=F4):
    """A soft brush streak (wider and softer than a pencil line)."""
    L(c, spec, w, color, a=a, F=F, w0=w0, w1=w1, peak=peak, blur=blur)


ZONE = Q("186,730 190,700 205,650 250,636 300,634 345,644 372,676 376,720 372,770 352,802 330,804 330,868 300,868 "
         "272,872 270,960 262,985 244,1002 228,990 205,950 194,900 192,820 188,770")


def light4_marks(c):
    with clip(c, ZONE, diff_=True):
        light_marks(c)


# ----------------------------------------------------------------------------- neck, chest, collar (frame-454 px)
# neck and chest are one piece of skin: jaw band at the top, the shirt's edge across the neck, the chest opening
FLESH5 = ("357,742 366,738 380,737 388,750 398,762 403,766 410,762 415,758 407,772 400,786 393,797 388,803 389,815 "
          "391,826 388,838 386.5,842! 391,848 397,855 400.5,865 401,878 398.5,890 393,899 388,905 385,910! 378,899 "
          "370,890 362,880 356,868 352,855 350,838 349,820 347,805 344,790 345,775 348,762 354,752")
NECK_SH5 = "380,737 388,750 398,762 403,766 410,762 415,758 407,772 400,786 393,797 388,803 387,795 386,780 383,760 378,745"
COLLAR_IN5 = "415,758 418,755 421,770 428,783 420,792 408,800 396,800 400,786 407,772"
WING5 = "418,754 432,757 448,762 447.4,775 446,790 445,801.5! 437,793 430,785 421,770"


def light4_chest(c):
    """Neck, chest and the collar round them (drawn before the head)."""
    # ---- the shirt beside the old chest opening (the old one sat a few px further left)
    S(c, "343,766 341.5,790 343,806 345,822 346,840 348,857 352,870 358,882", 8.0, "#a59c99", a=0.95, blur=1.2, w0=0.6, w1=0.5, F=454)
    S(c, "452,764 450.5,776 448.5,788", 4.0, "#e9e2df", a=0.95, blur=0.8, w0=0.8, w1=0.6, F=454)
    # ---- the inside of the collar: a grey wash that fades into the shirt, pencil hatching in it
    ci = Q5(COLLAR_IN5)
    c.drawPath(ci, paint(shader=G(414, 758, 404, 800, ["#b6aeac", "#8f8785", "#a39b99", "#d5cecb"], F=454), blur=1.6))
    W(c, "408,776 414,772 417,782 413,794 406,800 403,792", "#6e6664", a=0.55, blur=2.0, F=454)
    scumble(c, Q5("404,772 418,762 424,780 416,796 402,804 398,792"), "l4-ci", 118, 26, [BINK, "#5e5654"], a=0.42,
            length=(4, 10), width=(0.3, 0.7), jitter=12)
    # ---- the white wing right of the neck
    wg = Q5(WING5)
    c.drawPath(wg, paint(shader=G(420, 760, 447, 792, ["#d2c9c6", "#ece4e1", "#e3dad7"], F=454), blur=0.5))
    with clip(c, wg):
        W(c, "418,754 424,756 428,772 436,786 445,801.5 437,793 430,785 421,770", "#a79f9c", a=0.5, blur=1.6, F=454)
        W(c, "436,762 446,764 446,778 440,776", "#f6f1ee", a=0.7, blur=1.5, F=454)
    # ---- skin: pale neck running into the orange chest
    fl = Q5(FLESH5)
    c.drawPath(fl, paint(shader=G(368, 740, 384, 908, ["#e2cbc3", "#f6dfd0", "#edc0aa", "#dba08c", "#a07a74"],
                                  [0.0, 0.27, 0.5, 0.72, 1.0], F=454), blur=0.5))
    with clip(c, fl):
        # the neck's right half lies in the shadow of the jaw; the strip at its far left turns away from the light
        c.drawPath(Q5(NECK_SH5), paint(shader=G(384, 748, 408, 790, ["#8a6a62", "#7c5e58", "#72544e"], F=454), blur=1.0))
        W(c, "380,737 388,750 398,762 403,766 410,762 415,758 410,768 400,770 390,760 382,748", "#6a504a", a=0.4, blur=2.0, F=454)
        scumble(c, Q5("386,752 400,766 404,772 394,792 387,798 386,776"), "l4-nk", 62, 22, [BINK, "#5a4038"], a=0.3,
                length=(4, 10), width=(0.3, 0.6), jitter=12)
        W(c, "344,790 345,775 348,762 354,752 358,746 362,756 362,774 362,792 364,804 357,812 349,812 347,805", "#9f7a6d", a=0.95, blur=1.2, F=454)
        W(c, "365,772 376,768 384,778 386,794 379,797 369,794 364,786", "#fbe6d6", a=0.8, blur=1.8, F=454)       # light on the neck
        W(c, "364,748 372,743 379,746 382,760 383,774 374,770 366,764", "#f1e0da", a=0.7, blur=1.6, F=454)       # ... up to the jaw
        W(c, "360,746 368,742 376,744 378,756 370,762 361,758", "#dcc6c0", a=0.6, blur=1.6, F=454)
        scumble(c, Q5("358,744 378,742 384,762 380,790 362,794 358,770"), "l4-nl", 104, 14, [BINK, "#8a6a60"], a=0.2,
                length=(4, 10), width=(0.3, 0.55), jitter=14)
        # chest: the shaded left edge, the lit breast, the darker right half below the notch, the dark tip
        W(c, "347,805 353,807 355,822 356,840 359,858 366,876 378,896 385,910 376,899 362,880 352,855 350,838 349,820",
          "#c08a82", a=0.6, blur=2.2, F=454)
        W(c, "358,824 370,821 383,824 386,834 376,840 362,838", "#f8d2bc", a=0.7, blur=2.6, F=454)
        W(c, "379,850 392,850 399,862 400,878 394,892 386,904 381,890 378,870", "#b98484", a=0.55, blur=2.6, F=454)
        W(c, "356,846 368,842 374,852 372,872 366,880 358,866", "#dc9c88", a=0.4, blur=2.6, F=454)
        W(c, "372,884 382,880 392,890 388,902 385,910 378,899", "#8e6c68", a=0.5, blur=2.2, F=454)
        S(c, "348,815 358,817.6 368,819 378,818.6 389,816", 3.0, "#b47e6c", a=0.45, blur=1.0, F=454)   # under the collar bones
        W(c, "381,793 388,794 390,804 384,807", "#f6dccf", a=0.7, blur=1.2, F=454)
        bloom(c, fl, "l4-ch", ["#c98672", "#f0b89e", "#b87a70"], 10, size=(4, 9), a=(0.06, 0.16), blur=2.5)
        scumble(c, Q5("349,822 356,824 360,850 368,876 380,898 372,892 358,870 351,846"), "l4-chl", 74, 22, [BINK, "#6a4038"],
                a=0.25, length=(4, 10), width=(0.3, 0.6), jitter=12)
    # collar-bone mark, the line beside the lit neck, breastbone
    S(c, "366,795 371,796.6 376.5,799.6 380.4,800.6 383.6,797.4", 2.6, "#94705a", a=0.85, blur=0.6, F=454)
    S(c, "375,852 374.4,862 374.6,872 376.4,884 379.4,896", 2.4, "#94564e", a=0.75, blur=0.7, w0=0.4, w1=0.3, F=454)
    pencils(c, [("366,741 362.5,756 360.6,772 360.8,788 364,802", 1.6, 0.85), ("375.2,853 374.6,866 375.6,880 378.6,894", 0.9, 0.55),
                ("385.5,772 387,790 386.4,799", 0.9, 0.4)], 1.0, "#6a4038", **K5)
    # ---- outlines
    pencils(c, [("345,762 343.6,776 345,790 347,805 349,820 350,838 352,855 356,868 362,880 370,890 378,899 385,909", 2.3, 0.95),
                ("388,803 389,815 391,826 388,838 386.5,842", 1.8, 0.9),
                ("386.5,842 391,848 397,855 400.5,865 401,878 398.5,890 393,899 388,905 385,910", 2.8, 0.95),
                ("415,758 407,772 400,786 393,797 388,803", 2.6, 0.95),                       # the shirt's edge across the neck
                ("418,754 421,770 430,785 437,793 445,801.5", 2.6, 0.95),                     # wing, lower left edge
                ("448,762 447.4,775 446,790 445,801.5", 1.8, 0.9), ("418,754 432,757 448,762", 1.6, 0.8),
                ("357,742 354,752 348,762 345,775", 1.3, 0.6),
                ("327,770 335,788 345,801", 1.6, 0.7)], 1.8, BINK, restate=0.25, **K5)


# ----------------------------------------------------------------------------- the head (frame-400 px)
TOP = ("208.5,701 213.5,696 218.5,689.5 226.5,679 233,670.5 243,662.5 254.5,656 267,651 281.5,648 293,646.7 301.5,646.3 "
       "311.5,647.7 321.5,650.3 331.5,654.6 341.5,660.3 350,666.7 357,674.6 361.4,683 363.8,691 365.2,703")
FAR_OUT = "365.2,703 366.2,716 366.4,729 365.4,742 363,753 359.4,764 354,775 347.5,785 340,794 333,802"
# the lower edge of the hair over the face, from the tip of the far lock to the near temple: the pointed lock that
# crosses below the near eye (tip at 282,737.5), the notch with the eye in it, three small tips on the temple
FR_EDGE = ("336,756.5! 332,750 328,746 322,743.5 316,742 310,741.5 305,742 300,741.5 294,740.5 287,739 282,737.5! 285,736 "
           "290,733 296,729 299,727! 294,724.5 290.5,720.5 285,711.5 277.5,711 268,713 262,718 260,728 261.5,739 "
           "258,742.5! 255,740 250.5,748! 247.5,741 244,746! 240.5,738.5 237,742! 234,737 233,730 234,718")
HAIRTOP = TOP + " " + FAR_OUT + " 322,805.5 326,790 332,772 " + FR_EDGE + " 230,706 220,703.5"
# the dark of the fringe (soft upper edge, drawn inside HAIRTOP)
FR_DARK = ("238,709 258,704 280,701.5 304,700.5 326,702 342,707 347,718 344,734 338,752 330,749 316,744.5 303,743.5 "
           "290,741 284,738.5 291,731 298,726 290,721 284,712 270,713 263,719 261,730 260,741 250,746 240,741 235,728")
# back hair: a soft mass (no outline) and four locks of different lengths; the last one runs along the jaw
BACK = ("210,703 205,714 201,722! 203,727 198,737 195,748! 197.5,753 193.5,764 194.5,776! 198,779 199,789! 204,793 210,795 219,789 228,784 236,783 244,790 254,802 "
        "262,809 268,800 255,780 246,756 242,736 246,716 252,703 238,699 224,699")
BACK_LOCKS = (
    # the outer lock (dark), the lit lock under the crown's tip (grey), the lock between it and the temple
    ("209,704 203,718 199,734 197,752 198,768 201,783! 205,770 207,752 209,734 212,718", "#524446", 0.6),
    ("215,708 220,705 224,712 224.5,724 222.5,734 220,739! 218,730 216.5,720", "#988e8c", 0.6),
    ("226,704 236,700 244,703 240,716 236,730 232,742! 229,730 228,716", "#7c6a68", 0.9),
    # the dark lock under the lit one: it hangs behind the ear and ends where the jaw line begins
    ("212,742 222,744 228,752 230,766 234,778 239,785! 230,782 222,776 216,766 213,756", "#544648", 0.8),
    ("196,744 192,760 190.5,776 193,790! 195.5,776 196.5,760", "#5a4a4c", 0.7),
    ("203,762 200,778 201,793 206,805! 206,790 205,776", "#4e4044", 0.75),
    ("208,772 208,787 212,800 219,810! 216,797 212.5,783", "#564648", 0.7),
    ("215,752 216.5,770 221,785 228,795! 225,783 221,768", "#5e4e4e", 0.6),
    ("200,770 203,784 210,794 218,790! 213,784 209,776 206,766", "#5a4a4a", 0.7),
)
PALE_BAND = "226,746 233,744 237,752 239,764 243,777 247,788 240,783 233,774 228,762"
UNDERJAW = "296,779 300,772.5 311,773 321,769.5 326,760 329,752 336,756.5 334,772 328,790 322,805.5 308,804 296,805.5 284,808 287,799 291,789"
FACE = ("233,742 240,736 259.5,736 261,725 262.5,717 270,712.8 278,711 285,711.5 290,720.5 296,724.5 299.5,727 302,736.5 "
        "305,741.8 310,741 316,742 322,743.5 328,746 329.5,752 326,760 321,769.5 311,773 300,772.5 296,779 291,789 "
        "287,799 284,807 277,813.5 269,811 261,806 253,798 246,788 240,775 236,760 233.5,750")
# the lit side plane (ear to chin) and the lower face
FACE_PALE = ("233,742 248,744 258,748 263,756 264,763 274,767 285,771.5 293,780 291,789 287,799 284,807 277,813.5 "
             "269,811 261,806 253,798 246,788 240,775 236,760 233.5,750")
FACE_SIDE = "233,742 246,744 255,750 259,764 262,782 268,798 277,813.5 269,811 261,806 253,798 246,788 240,775 236,760 233.5,750"
CHEEK_FAR = "300,746 306,744 316,745 324,748 327,754 324,762 319,769 311,772 301,771.5 298,765 300,756"

# crown: dark crimson bands (soft), then pencil strands; they sweep from the lower left over the dome to the right
BANDS = (
    ("232.9,698.9 237.1,686 245.7,676 257.1,667.4 270,661.7", 6.0, "#6e4a56", 0.7),
    ("244.3,701 247.1,690.3 252.9,680.3 261.4,671.7 271.4,665.3 284.3,661 298.6,658.9 312.9,659.6", 8.0, "#72363e", 0.85),
    ("264.3,695.3 270,689.6 278.6,683.9 290,678.9 302.9,674.6 314.3,671.7 322.9,669.6", 7.0, "#6a323a", 0.85),
    ("267.1,698.4 278.6,692.7 292.9,687.7 307.1,684.9 318.6,683.4 330,682.4", 5.0, "#68343a", 0.8),
    ("277.1,700 290,695.6 304.3,692.7 318.6,691.3 332.9,692 344.3,693.4", 3.6, "#603438", 0.75),
    ("281.4,657.4 295.7,656 310,657.4 321.4,661 327.1,664.6", 5.0, "#7a404a", 0.7),
    ("334.3,668.9 342.9,676 348.6,683.1 352.9,691.7", 4.4, "#5e3e3c", 0.7),
    ("218,698 223,686 232,676 243,668", 3.4, "#6e525a", 0.5),
)
STRANDS = (
    ("247.1,690.3 252.9,680.3 261.4,671.7 271.4,665.3 284.3,661", 1.5, 0.6),
    ("264.3,695.3 270,689.6 278.6,683.9 290,678.9 302.9,674.6 314.3,671.7 322.9,669.6", 2.2, 0.9),
    ("278.6,691.7 292.9,686.7 307.1,683.9 318.6,682.4 330,681.4", 1.8, 0.8),
    ("290,694.6 304.3,691.7 318.6,690.3 332.9,691", 1.5, 0.7),
    ("295.7,656 310,657.4 321.4,661 327.1,664.6", 1.5, 0.7),
    ("334.3,668.9 342.9,676 348.6,683.1 352.9,691.7", 1.6, 0.75),
    ("222,685 231,675 242,667", 1.1, 0.45),
    ("237.1,687.4 244.3,677.4 252.9,669.6", 1.2, 0.5),
    # down the far side
    ("357,692 361,708 362,726 360,744 355,761 348,777", 1.5, 0.65), ("354,712 355,730 352,748", 1.2, 0.5),
)
# fringe: the locks sweep from the far side over the brow to the near temple and turn down there
FR_LOCKS = (
    ("344,712 326,709 306,707 288,706 272,706 261,710 255,720 251.5,734 250.5,747", 1.5, 0.6),
    ("342,730 328,723 314,718 300,716 292,718", 1.3, 0.5),
    ("258,706 252,716 248,728 246,742", 1.0, 0.45),
)


def light4_head(c):
    # ---- a soft shadow behind the back hair: it sinks into the masses there, it has no clean edge
    W(c, "166,718 190,709 208,704 214,720 210,750 206,780 212,798 196,806 176,800 162,782 158,752 160,732", "#856566", a=0.8, blur=3.0)
    scumble(c, Q("166,718 208,706 212,750 208,796 176,800 160,760"), "l4-sh", 64, 26, [HINK, "#5e4648"], a=0.22, length=(6, 16),
            width=(0.3, 0.7), jitter=16)
    # ... and on the far side, where the head lies against the dark red mass
    W(c, "364,698 378,702 390,716 394,740 386,766 370,792 352,808 336,808 350,790 360,772 366,750 368,726", "#78605e", a=0.8, blur=3.5)
    # ---- back hair: a dark band that runs from the crown's left tip down behind the ear and along the jaw to the
    # chin; inside it (towards the face) a broad grey-white band of light that joins the white side of the face
    bk = Q(BACK)
    c.drawPath(bk, paint(shader=G(212, 702, 250, 818, ["#6e5c5c", "#645252", "#5c4a4a"]), blur=1.2))
    for s_, col_, a_ in BACK_LOCKS:
        fill(c, Q(s_), col_, a=a_, blur=0.6)
    W(c, PALE_BAND, "#d2c8c6", a=0.9, blur=1.6)
    scumble(c, Q("224,744 238,746 248,790 240,786 228,768"), "l4-pb", 66, 12, [HINK, "#6a5a5a"], a=0.3, length=(4, 10), width=(0.3, 0.6),
            jitter=14)
    with clip(c, bk):
        W(c, "216.5,711 221,709 223,718 222,728 219,731 217,722", "#c8c0be", a=0.6, blur=1.6)        # the lit lock's core
        for s_ in ("219,712 220,724 219.5,734", "222.5,714 223,726 221.5,737", "211,722 209.5,738 209,752"):
            S(c, s_, 1.2, "#b4aaa8", a=0.5, blur=0.5)
        bloom(c, bk, "l4-bkb", ["#4e4044", "#948886", "#5e4c4c"], 10, size=(3, 7), a=(0.1, 0.22), blur=1.6, F=F4)
        scumble(c, bk, "l4-bk", 70, 20, [HINK, "#3e3032"], a=0.3, length=(5, 13), width=(0.3, 0.7), jitter=16)
    pencils(c, [("203,780 200,795 202,808", 1.0, 0.5), ("210,790 211,803", 0.9, 0.45), ("197,758 192,774 190,789", 1.0, 0.45),
                ("199,738 195,752 193,764", 0.9, 0.4), ("206,720 202,738 201,756 203,772", 1.1, 0.5),
                ("212,718 209,734 207,752 205,770", 1.0, 0.45), ("227,714 226,730 224,746 222,760", 1.0, 0.4),
                ("213,756 216,766 222,776 230,782 239,785", 1.3, 0.6),
                ("244,703 240,716 236,730 232,742", 1.1, 0.5)], 1.2, HINK, **KH)
    # ---- the hair over the skull: crown, fringe and far side as one red-brown mass
    ht = Q(HAIRTOP)
    c.drawPath(ht, paint(shader=G(212, 700, 364, 690, ["#8b666b", "#a0666a", "#a26864", "#8a5a56", "#74524e"],
                                  [0, 0.26, 0.56, 0.84, 1.0]), blur=0.6))
    with clip(c, ht):
        W(c, "256,672 264,669 271,674 270,682 262,688 254,692 250,686 252,678", "#d6958e", a=0.75, blur=2.2)     # salmon light
        W(c, "246,690 254,684 258,690 252,698 244,699", "#c88e8a", a=0.45, blur=2.0)
        S(c, "272,672 286,667 302,664.6 318,665", 5.0, "#bc8682", a=0.4, blur=1.2)
        S(c, "268,655 284,651.5 300,650.5 316,652.5 330,658", 4.2, "#b68686", a=0.35, blur=1.2)
        S(c, "288,683.5 302,679.6 316,677.6 328,677", 3.4, "#b8827c", a=0.4, blur=1.0)
        S(c, "296,689.6 308,687.6 320,686.6 332,687", 2.6, "#b07c78", a=0.35, blur=0.9)
        W(c, "346,668 356,676 362,690 364,704 352,706 350,690 344,678", "#735851", a=0.6, blur=2.2)              # grey far end
        W(c, "210,702 216,690 224,680 232,682 226,694 224,704", "#7a6066", a=0.5, blur=2.5)
        # the far side: mauve-brown, darker behind the cheek
        W(c, "350,706 366,704 366,730 363,752 354,774 342,792 330,804 322,805 328,786 336,762 344,738 348,720", "#644a46", a=0.78, blur=2.5)
        W(c, "340,752 348,748 348,764 342,780 334,794 324,804 328,786 334,766", "#5a4644", a=0.6, blur=2.0)
        S(c, "361,712 361.5,730 358.5,748 352.5,766", 4.5, "#9a7074", a=0.6, blur=0.9)
        S(c, "357,704 358.5,722 356.5,740 351,758 344,774", 3.6, "#5e4244", a=0.6, blur=0.8)
        S(c, "364,706 364.5,726 362,746 356.5,764 349,780", 2.6, "#5a4042", a=0.5, blur=0.8)
        for s_, w_, col_, a_ in BANDS:
            S(c, s_, w_, col_, a=a_, blur=0.6, w0=0.7, w1=0.0, peak=0.22)   # a lock's shadow: broad root, pointed tip
        S(c, "335.7,697.5 343,699 351.4,702", 4.4, "#cf9c94", a=0.8, blur=0.8)                                    # pink bands
        S(c, "333,705 342,706.5 351,708", 2.8, "#c09490", a=0.6, blur=0.8)
        S(c, "337,691 344,692 350,694", 2.2, "#c09088", a=0.5, blur=0.7)
        S(c, "316,684.6 324,685.5 333,687", 2.6, "#c8a498", a=0.6, blur=0.7)
        # ---- the dark fringe under the crown
        fill(c, Q(FR_DARK), "#56403e", a=0.92, blur=D(2.4, F4))
        W(c, "266,703 282,702 290,706 282,710 270,710", "#3e3230", a=0.6, blur=1.6)                               # darkest, over the eye
        W(c, "292,712 306,712 322,718 330,730 328,744 312,742 302,738 300,728 296,720", "#463432", a=0.55, blur=2.0)
        W(c, "234,708 250,703 262,705 260,722 258,741 246,746 236,741 233,724", "#6e5254", a=0.6, blur=1.8)      # temple locks
        # the pointed lock that crosses below the near eye
        fill(c, Q("299,727 296,729 290,733 285,736 282,737.5 287,739 294,740.5 300,741.5 305,742 304,734 302,729"), "#7a5c50", a=0.9,
             blur=0.6)
        # the pink-lit lock beside the far eye
        S(c, "350,712 347,726 343,740 337.5,752 334.5,756.5", 3.4, "#d0a0a2", a=0.85, blur=0.6, w0=0.4, w1=0.5)
        S(c, "357,709 356,720 355,729", 2.8, "#c89698", a=0.75, blur=0.6)
        S(c, "353.5,716 352,726 350.5,735", 1.8, "#b88488", a=0.6, blur=0.5)
        scumble(c, Q(FR_DARK), "l4-fr", 172, 18, [HINK, "#3e2c2c"], a=0.26, length=(5, 13), width=(0.3, 0.7), jitter=18)
        bloom(c, ht, "l4-cr", ["#7e4a50", "#c28a88", "#8e5a5a", "#5e4040"], 22, size=(3, 9), a=(0.1, 0.24), blur=2.0, F=F4)
    pencils(c, list(STRANDS), 1.4, "#42222a", **KH)
    pencils(c, list(FR_LOCKS), 1.3, HINK, **KH)
    S(c, "320,671.2 325,668.2 330,665.6", 2.6, "#e8cec8", a=0.75, blur=0.6)                                       # pale streaks
    S(c, "324.3,676.6 329,674.6 334.3,673.6", 2.4, "#e0c4b8", a=0.7, blur=0.6)
    S(c, "338,664 343,667.5 347,672", 1.8, "#d8b8b4", a=0.5, blur=0.5)
    fa = Q(FACE)
    c.drawPath(fa, paint(shader=G(262, 716, 296, 770, ["#d8b5aa", "#e3c2b1", "#e7c9b9"]), blur=0.6))
    with clip(c, fa):
        W(c, FACE_PALE, "#ebd6d0", a=1.0, blur=1.4)
        W(c, FACE_SIDE, "#f3e6e2", a=0.9, blur=1.8)
        bloom(c, Q(FACE_PALE), "l4-fp", ["#e0ccc6", "#f8eeea", "#dcc6c0"], 7, size=(3, 7), a=(0.08, 0.2), blur=2.0, F=F4)
        W(c, CHEEK_FAR, "#d3a59f", a=0.7, blur=2.2)
        W(c, "262.5,717 270,713 278,712 280,716 272,718 266,722 263,728", "#c29c90", a=0.5, blur=1.4)              # cast by the fringe
        W(c, "303.5,742 307,742 306,751 303.5,759 300.5,763 301.5,754", "#ac8b86", a=0.6, blur=1.0)                # shadow along the nose
        W(c, "271.6,780 277,778.6 282,780.6 282.6,784 278,786 273.4,785.4", "#a88680", a=0.6, blur=1.2)            # under the lip
        W(c, "256,796 262,794 268,798 270,806 266,811 259,809 255,803", "#cfb8ac", a=0.6, blur=1.6)                # the chin's tip turns under
        W(c, "286,772 293,778 292,790 288,800 285,806 282,796 284,784", "#c9aaa0", a=0.5, blur=1.6)                # far side of the chin
        W(c, "300,768 312,771 322,767 328,756 331,762 326,773 312,778 299,777", "#a8857a", a=0.4, blur=2.2)        # the cheek turns under
        scumble(c, Q("300,750 326,752 324,766 312,772 300,771"), "l4-fc", 62, 6, [FINK, "#6a4840"], a=0.12, length=(3, 7),
                width=(0.3, 0.5), jitter=12)
        scumble(c, Q("262,716 280,712 282,720 266,728 262,736"), "l4-fh", 150, 5, [FINK, "#6a4840"], a=0.15, length=(3, 7),
                width=(0.3, 0.5), jitter=12)
        scumble(c, Q("234,744 250,746 258,760 262,790 270,810 256,800 244,784 236,764"), "l4-fs", 62, 8, ["#9a8682", "#b8a6a2"],
                a=0.18, length=(4, 10), width=(0.3, 0.6), jitter=14)
    # the shadow under the far cheek and jaw (soft: it swallows the lower edge of the cheek)
    c.drawPath(Q(UNDERJAW), paint(shader=G(322, 764, 304, 806, ["#70564e", "#66504a", "#584440"]), blur=1.5))
    scumble(c, Q(UNDERJAW), "l4-uj", 28, 22, [FINK, "#4a3430"], a=0.3, length=(4, 11), width=(0.3, 0.7), jitter=14)
    # eyes: the near one a small dark almond with the pale glint above it (in the notch of the fringe), the far one a
    # white dot under its lid
    fill(c, Q("277.2,710.8 285,711.2 290.6,720.4 287.2,722.2 281,718.6"), "#fffaf6", blur=0.3)
    fill(c, Q("281,719.4 286,721.4 291,722.4 295.4,724.4 291,726.2 286,725.2 282.2,722.8"), "#2c1c1a", a=0.92, blur=0.4)
    fill(c, Q("320.8,744.6 324.5,743.8 328,746.2 328,750.8 324.6,752.4 321.2,751"), "#fbf3ee", blur=0.3)
    # nose from below: a short bridge line, the near nostril (a comma), a pale tip, a touch for the far nostril
    fill(c, Q("294.8,752.4 297.6,751.8 298.8,755 297,757.4 295,756.4"), "#f8e6dc", a=0.75, blur=0.6)
    pencils(c, [("289,755 290.8,753.4 292.8,754.8 293,757.4 291.6,759", 1.5, 0.8),              # near nostril
                ("321,752.8 325,753.8 328.6,753", 1.0, 0.65),
                ("304.6,743.6 303,749.6 301,756.4", 1.2, 0.75),                                  # short nose line
                ("294.8,760.8 296.8,763.4 298.6,765.6", 1.4, 0.6),
                ("267,764 271,765.6 276,767.4 281,769 285.6,770.6", 1.8, 0.85),                  # small mouth
                ("285,770.4 288,774 290.6,777.6", 1.5, 0.65),
                ("296,779 291,789 287,799 284,807 278,815", 1.1, 0.6)], 1.3, "#4a302c", **KH)
    # the jaw's edge from the ear to the chin: ONE firm pencil line
    pencil(c, "233,752 236,764 240.5,777 246,790 252.5,801 260.5,810 270,816 278,817.5", 2.1, FINK, a=0.92, w0=0.5, w1=0.6, **KH)
    # ---- the fringe's lower edge, lock by lock; hair outlines
    pencils(c, [("233,730 234,737 237,742", 1.2, 0.7), ("240.5,738.5 244,746", 1.2, 0.7), ("247.5,741 250.5,748", 1.2, 0.7),
                ("255,740 258,742.5 261.5,739 260,728 262,718 268,713 277.5,711 285,711.5 290.5,720.5", 1.6, 0.9),
                ("299,727 296,729 290,733 285,736 282,737.5", 1.1, 0.5),
                ("294,740.5 300,741.5 305,742 310,741.5 316,742 322,743.5 328,746 332,750 336,756.5", 1.6, 0.85),
                ("336,756.5 340,748 345,736 349,722", 1.1, 0.55)], 1.3, HINK, **KH)
    pencil(c, TOP, 2.5, HINK, a=0.95, restate=0.3, **KH)
    pencil(c, FAR_OUT, 2.0, HINK, a=0.85, **KH)
