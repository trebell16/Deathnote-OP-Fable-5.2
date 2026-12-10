"""Shot 19 part A art (2397..2420): the red apple and the grey hand holding it, typed in the screen"""
from dn import *
import skia

# ---------------------------------------------------------------------------------------- apple
APPLE = path("261,333 328,294 406,261 483,250 572,244 639,236 694,228 745,229 794,231 861,217 928,211 "
             "994,217 1061,239 1128,289 1183,367 1222,467 1250,589 1261,722 1256,867 1233,978 1200,1090 "
             "1140,1210 950,1320 600,1330 330,1240 230,1060 202,860 203,660 220,480")
STEM = "712,226,14 706,190,12 699,150,11 692,110,11 686,80,12 682,62,10"
STEM_LIGHT = "710,222,6 704,190,6 697,150,5 690,110,5 685,82,6 682,66,4"


def draw_apple(c, wrap=0.0):
    """wrap: 1 on the first, diffused frames (pale light wraps round the apple's left edge), 0 once the picture is crisp"""
    kw = 0.75 + 0.25 * wrap
    # base: deep red body, lit from the upper left (palette of 2418: #a93f4d by the highlight, #740020 / #640015
    # across the top, #280001 low and right)
    fill(c, APPLE, shader=rad((520, 330), 800, ["#a93f4d", "#740020", "#640015", "#280001"], [0, 0.17, 0.47, 0.7]))
    with clip(c, APPLE):
        # dark core towards the right
        fill(c, ellipse(1080, 740, 200, 300, -10), "#0a0000", a=0.65, blur=90)
        # warmer lit cap at the top
        fill(c, ellipse(640, 300, 330, 90, -6), "#8c0a28", a=0.4, blur=50)
        # soft orange specular spot
        fill(c, ellipse(440, 320, 110, 70, -20), "#a93f4d", a=0.6, blur=40)
        fill(c, ellipse(556, 402, 40, 58, 20), "#af594b", a=0.8, blur=22)
        fill(c, ellipse(556, 402, 16, 26, 20), "#c87860", a=0.5, blur=10)
        # strong pale-pink back light on the left side (seen between the fingers)
        fill(c, ellipse(170, 560, 120, 330, 12), "#ddceb2", a=0.95 * kw, blur=45)
        fill(c, ellipse(250, 600, 110, 360, 12), "#b7706c", a=0.6 * kw, blur=50)
        # pale backlit rim on the left / top (moonlight)
        stroke(c, APPLE, "#ddceb2", 46, a=0.55 * kw, closed=True, blur=26)
        # red rim on the right edge
        stroke(c, APPLE, "#9a0a26", 18, a=0.6, closed=True, blur=8)
    stroke(c, APPLE, "#2a0a10", 2.2, a=0.8, closed=True)
    # stalk: thin, leaning left, a knob at the top; dark olive with a paler side
    taper(c, STEM, color="#3a3c2a")
    taper(c, STEM_LIGHT, color="#84846a", a=0.9, blur=0.6)


# ---------------------------------------------------------------------------------------- hand
# three fingers (back to front: F1 at the far left, F2 with the nail at the top, F3 pointing at the apple centre)
F1 = path("225,327 237,328 250,327 263,332 275,342 282,353 263,383 250,410 240,440 223,473 210,507 203,540 "
          "200,573 199,600 205,656 208,711 199,744 180,806 163,850 158,878 161,911 169,956 186,1011 194,1080 "
          "200,1250! 120,1250! 169,1080 152,1044 136,1000 116,961 108,933 108,850 108,767 103,690 98,630 "
          "100,593 107,577 120,553 133,533 148,513 160,497 165,477 167,460 173,450 183,433 197,400 207,373 217,347")
F1_TIP = path("232,334 250,331 263,336 272,346 268,360 255,352 240,348 230,352")
F2 = path("357,320 367,318 380,323 397,328 410,337 418,350 420,367 418,400 415,433 410,467 407,500 403,533 "
          "397,567 384,600 369,630 361,656 352,739 341,822 324,867 313,900 319,944 341,1000 358,1080 370,1250! "
          "200,1250! 194,1080 186,1011 169,956 161,911 158,878 163,850 180,806 199,744 213,694 230,656 247,600 "
          "253,560 263,533 277,507 290,487 297,467 300,457 313,447 323,427 330,403 337,373 347,340")
F2_NAIL = path("362,324 377,322 379,350 378,380 377,400 372,420 365,433 357,443 343,451 328,451 335,430 "
               "342,400 348,370 354,345")
F3 = path("631,479 646,493 656,536 653,580 636,600 619,683 591,728 569,750 558,783 552,850 541,906 524,961 "
          "524,1017 530,1080 540,1250! 375,1250! 369,1080 363,989 358,956 358,922 374,889 397,833 419,783 "
          "436,739 447,694 480,650 524,600 553,564 574,514 603,482")
F3_NAIL = path("603,482 631,479 646,493 656,536 653,580 640,598 615,600 590,598 560,590 574,550 590,505")

HAND = "#404c59"
HAND_LINE = "#1a2128"
HAND_RIM = "#93a0aa"


def _wide(spec, k):
    return " ".join("%s,%s,%.1f" % (p.split(",")[0], p.split(",")[1], float(p.split(",")[2]) * k) for p in spec.split())


def _finger(c, shp, rim_spec=None):
    fill(c, shp, HAND)
    if rim_spec:
        # broad soft light from the left, then the crisp pale rim band just inside the outline
        soft(c, shp, taper_path(_wide(rim_spec, 4.0)), "#7d8586", blur=14, a=0.9)
        soft(c, shp, taper_path(_wide(rim_spec, 2.0)), "#a3a8a4", blur=5, a=0.9)
        with clip(c, shp):
            taper(c, rim_spec, color="#c2c6bf", a=0.95, blur=1.0)
    stroke(c, shp, HAND_LINE, 2.4, a=0.85, closed=True)


def draw_hand(c):
    # fingers cast a dark band onto the apple just right of F2 and F3
    with clip(c, APPLE):
        with xf(c, 16, 4):
            fill(c, F2, "#120002", a=0.75, blur=10)
            fill(c, F3, "#120002", a=0.75, blur=10)
    _finger(c, F1, "226,330,6 214,360,12 198,405,13 178,450,12 160,500,13 128,540,14 106,590,15 104,650,15 "
                   "110,750,14 112,850,12 113,930,10 130,990,6 150,1040,2")
    fill(c, F1_TIP, HAND_RIM, a=0.8, blur=1.0)
    _finger(c, F2, "358,324,4 348,350,9 338,390,10 326,430,10 304,470,11 290,500,12 270,540,13 257,580,13 "
                   "245,620,16 222,690,17 195,770,17 168,850,16 164,920,13 178,990,8 192,1060,2")
    fill(c, F2_NAIL, "#4b5865")
    stroke(c, F2_NAIL, HAND_LINE, 1.8, a=0.7, closed=True)
    _finger(c, F3, "600,486,2 572,520,7 548,570,10 510,620,14 470,670,15 442,720,15 425,780,14 400,835,14 375,890,12 362,940,6 364,990,1")
    fill(c, F3_NAIL, "#4b5865")
    stroke(c, F3_NAIL, HAND_LINE, 1.8, a=0.7, closed=True)
