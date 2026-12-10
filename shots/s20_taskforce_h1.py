"""s20 head H1: large pale older face cut by the left edge, the closest head, strongly out of focus and nearly desaturated (pink-grey). The whole head sits in one blurred layer (depth of field)."""
from dn import *
import skia

# ---------------------------------------------------------------------------------------------- masses
# top hair: fills the upper left of the frame; its lower edge runs from the left edge up to the forehead gap
BACK = path("-40,-40! 520,-40! 508,5 495,40 478,68 462,85 458,105 460,135 455,165 446,195 432,222 412,248 385,268 "
            "350,288 315,305 280,322 245,337 212,350 185,365 160,385 135,410 105,438 60,462 -40,485!")
# hair lock right of the forehead gap, with the strand that hangs beside the far eye
LOCK = path("470,-40! 600,-40! 612,30 622,80 619,110 610,140 607,173 610,213 614,247 621,273 629,294 614,300 596,306 "
            "570,322 563,350 560,390 557,420 552,445 547,458 541,448 536,432 533,410 532,370 536,335 540,318 556,305 "
            "558,275 553,250 548,225 542,200 534,177 524,162 505,158 480,160 462,150 456,120 456,98 458,70")
# thin strand crossing the lit gap
GAP_STRAND = "502,110,10 510,132,11 517,157,9 523,182,7 527,202,4 529,219,0"
# thin lock hanging from the hairline over the temple
TEMPLE_STRAND = "338,272,8 325,290,10 308,308,9 294,322,7 284,336,2"
# hair hanging at the temple and side (brown, in shadow), neck under the jaw, then the black collar
SIDE = path("-80,430! 60,420 93,400 120,360 175,320 255,282 330,280! 300,400 200,560 240,900 320,1000 "
            "400,1000 420,1050 440,1140! -80,1140!")
COLLAR = path("-80,860! 0,872 60,896 100,920 165,960 200,973 260,1003 320,1004 372,992 400,1000 420,1050 "
              "440,1140! -80,1140!")

# skin: forehead gap (pale spike between two hair locks), far brow, nose, lips, chin, jaw, temple
FACE = path("455,78 461,95 467,112 476,126 490,129 504,122 516,117 526,129 534,146 540,165 546,185 550,203 "
            "556,228 560,253 564,275 571,297 566,309 551,316 542,326 539,345 536,373 538,400 540,423 540,457 "
            "539,480 535,502 529,522 523,542 516,561 507,580 502,600 504,620 512,633 519,645 513,658 500,665 484,668 472,672 "
            "467,684 465,700 457,720 447,737 442,753 440,766 437,781 428,794 421,810 417,827 410,846 404,870 402,910 "
            "397,937 387,960 370,980 350,992 322,999 294,1000 273,995 "
            "260,980 247,957 233,927 220,900 207,873 193,847 182,822 172,795 163,767 157,740 150,707 140,673 "
            "130,645 122,625 115,605 107,580 103,550 112,523 133,503 158,465 163,430 167,397 172,368 "
            "178,345 196,333 230,319 265,304 300,288 335,275 365,262 385,250 400,238 412,222 421,203 428,180 "
            "439,155 444,128 447,106 450,92")

# ---------------------------------------------------------------------------------------------- tones
# lit forehead and gap, down to the brows (soft left edge)
LIT_FORE = path("455,90 462,103 468,118 472,136 478,150 492,152 503,140 512,132 522,138 532,158 543,182 548,205 553,230 557,255 "
                "561,277 567,297 550,313 530,323 513,333 497,343 489,362 484,386 468,392 448,384 425,370 400,357 372,346 345,340 "
                "318,338 300,325 306,304 328,288 360,272 385,262 405,243 420,218 430,190 436,160 441,128 447,104")
# red shadow of the hair on the temple and along the hairline
TEMPLE_SH = path("174,385! 178,360 200,335 230,315 262,300 285,282 305,272 322,276! 332,290! 326,306 300,312 "
                 "272,322 240,334 214,350 196,372")
FORE_SH = path("332,290! 346,280! 380,240 427,200! 432,222 410,252 384,282 356,302 338,306")
BROW_SOFT = path("455,362 500,335 492,362 470,392")
# lit top plane of the nose from the brows to the tip, with the lit strip under the far eye
NOSE_LIT = union(path("484,398 508,392 530,395 544,410 546,440 546,480 541,502 534,522 528,542 521,562 512,580 "
                      "505,590 500,572 495,545 489,515 483,485 478,455 474,430 475,410"),
                 path("470,600 488,592 503,598 507,612 516,630 523,645 516,660 500,668 480,668 464,660 458,645 "
                      "460,620"))
WING_LIT = path("425,640! 440,650 456,668 478,680! 440,690 400,682 368,680 340,688! 360,670 390,658")
# hard shadow on the near side of the nose: a wedge from between the brows down to the nostril wing
NOSE_SH = path("430,462! 438,500 447,545 455,585 448,615 425,640! 390,658 360,670 343,680! 349,650 362,612 "
               "379,572 398,530 416,492")
UPLIP_LIT = path("410,700 440,698 458,699! 453,716 445,738 436,756! 405,745 395,722")

# ---------------------------------------------------------------------------------------------- features
# near eye: heavy upper lid, a narrow pale leaf, dark inner corner, thick lower lid and the bag fold under it
N_LID = "163,490,4 180,483,13 215,463,16 250,451,16 290,439,15 325,430,13 352,426,10 380,420,9 400,410,7 412,400,3"
N_OUTER = path("158,491 174,475 194,465 208,462 212,472 204,482 208,494 214,504 196,504 176,499")
N_INBLOB = path("312,425 330,419 352,421 359,440 351,462 333,468 318,452")
N_INNER = path("314,458 350,442 361,468 352,494 330,512 306,516 318,494 322,474")
N_WHITE = path("220,481! 234,468 252,459 272,452 292,447 314,449! 308,462 292,474 270,484 246,490 230,489")
N_GLINT = path("266,462 288,454 304,454 300,464 284,474 268,476")
N_LOW = "170,488,6 190,494,14 215,500,13 250,500,9 290,486,7 312,468,3"
N_BAG = "158,508,3 182,520,10 222,527,8 262,524,5 298,517,6 326,505,3"
N_BROW = "300,322,2 335,338,5 356,346,12 380,360,11 400,380,9 412,400,5"
# far eye: small white squeezed between the brow, the nose root and the hanging lock
F_SOCKET = path("458,414! 468,390 486,364 512,343 540,330! 544,348 540,404! 512,396 496,402 482,424")
F_SOFT = path("462,404 500,404 496,430 470,436")
F_WHITE = path("501,376 507,364 518,358 528,361 531,372 525,382 513,386 504,383")
F_UNDER = "494,388,3 515,393,9 536,398,4"
CREASE = "468,398,3 465,425,9 462,455,8 459,490,2"
# nose and mouth
UNDER_NOSE = "398,674,2 430,683,9 456,691,11 472,691,4"
WING = "340,680,3 335,696,6 332,710,2"
MOUTH_UP = "276,819,10 300,810,16 338,784,14 380,764,13 410,755,11 435,758,3"
MOUTH_IN = path("326,796 382,771 398,766! 394,778 380,792 340,807 310,818")
MOUTH_DK = path("398,764 420,758 434,762! 428,774 410,782 396,780")
LOWLIP_LIT = path("335,826 380,812 412,798 432,786! 434,800 428,818 410,830 380,838 345,842")
MOUTH_LO = "305,820,3 340,809,10 380,795,11 408,782,7 428,770,2"
LIP_SH = "294,872,4 340,863,14 380,854,16 410,838,12 424,826,3"

HAIR_SH = lin((260, -30), (200, 430), ["#bc480f", "#b3441e", "#891e0c", "#5d0601", "#3c0303"], [0, 0.20, 0.43, 0.66, 1.0])
SIDE_SH = lin((0, 400), (0, 935), ["#380000", "#522b27", "#442d2a", "#3f2421"], [0, 0.36, 0.73, 1.0])
FACE_SH = lin((128, 0), (400, 0), ["#6b4742", "#956c64", "#a88176", "#bc9b91", "#c9a89e"], [0, 0.11, 0.36, 0.63, 1.0])
# the lower face darkens gently towards the chin
LOW_SH = lin((0, 810), (0, 1000), ["#6a443c00", "#6a443c22", "#6a443c66"], [0, 0.5, 1.0])
# lighter streaks in the lit top of the hair (soft)
STREAKS = ["-20,150,10 120,100,26 260,62,30 380,30,22 470,-10,8", "60,250,6 180,200,18 300,150,22 400,96,10",
           "140,40,6 260,10,18 360,-20,8"]


def draw_h1_art(c):
    fill(c, BACK, shader=HAIR_SH)
    for s in STREAKS:
        taper(c, s, color="#d0622a", a=0.30, blur=9)
    fill(c, LOCK, shader=lin((500, 0), (575, 520), ["#b44512", "#a23315", "#85291c", "#742c24", "#5e2620"],
                             [0, 0.2, 0.42, 0.7, 1.0]))
    fill(c, SIDE, shader=SIDE_SH)
    fill(c, COLLAR, "#170703", blur=3)
    # skin
    fill(c, FACE, shader=FACE_SH)
    with clip(c, FACE):
        c.drawPaint(paint(shader=LOW_SH))
        fill(c, TEMPLE_SH, "#7c3a34", a=0.75, blur=9)
        fill(c, LIT_FORE, "#e8c8be", blur=5)
        fill(c, FORE_SH, "#b2645a", a=0.7, blur=9)
        fill(c, NOSE_LIT, "#e6c8be")
        fill(c, WING_LIT, "#dcbcb1")
        fill(c, NOSE_SH, shader=lin((0, 470), (0, 570), ["#b17d72", "#946058"]))
        fill(c, UPLIP_LIT, "#dcbdb2", blur=3)
        # features
        fill(c, BROW_SOFT, "#c0958b", blur=7)
        fill(c, F_SOFT, "#b08076", blur=6)
        fill(c, F_SOCKET, "#7c453d")
        fill(c, F_WHITE, "#f0d8d0")
        taper(c, F_UNDER, color="#5a302a")
        taper(c, CREASE, color="#8a5048")
        taper(c, N_BROW, color="#6a3a32")
        taper(c, N_LID, color="#4a2520")
        fill(c, N_OUTER, "#40201c")
        fill(c, N_INBLOB, "#4a2520")
        fill(c, N_INNER, "#7a4a42", blur=3)
        fill(c, N_WHITE, "#c2a29c")
        fill(c, N_GLINT, "#d2b6b0", blur=3)
        taper(c, N_LOW, color="#4a2520")
        taper(c, N_BAG, color="#8a5a52")
        taper(c, WING, color="#8a5a52")
        taper(c, UNDER_NOSE, color="#4a2520")
        taper(c, MOUTH_UP, color="#40201c")
        fill(c, LOWLIP_LIT, "#cdaea4", blur=3)
        fill(c, MOUTH_IN, "#c4a69c")
        fill(c, MOUTH_DK, "#6a443c")
        taper(c, MOUTH_LO, color="#5a342e")
        taper(c, LIP_SH, color="#6a443c")
    taper(c, GAP_STRAND, color="#93301a")
    taper(c, TEMPLE_STRAND, color="#5a1a14")


def draw_h1(c, blur=7.5):
    with layer(c, blur=blur):
        draw_h1_art(c)
