"""(checked on size-normalised strips 3596-3621: same pose on every picture, feet planted, arms hanging) that the rushing camera closes in on and passes. picture that shows the whole figure, about 1000 px tall); the legs and shoes are typed on 3626, where the cel is 1.73 times larger, and carried back into the 3621 coordinates (left shoe tip 522,1045 on 3626 = 440,1015 on 3621). #d7cdd1, shaded back #877c7f, belt bulge #bbb4b6, left arm #9b9194 / #c2bbbd, right arm (in shadow) #685e61 .. #3f383a, hands #847e83, neck #aa9fa2, hair #7b1121 (lit) .. #290309, trousers #0b0706 with a red-brown lit band #351c17 .. #171111, shoes #0f0709."""
from dn import *
import skia

ANCHOR = (440.0, 1015.0)          # tip of the left shoe (the cel's placement anchor)
BOX = (300, 40, 700, 1040)        # art box
HEAD = (397.0, 97.0)              # middle of the hair (second landmark for placements)

_S26 = 1.73


def _c26(spec):
    """Point string typed in frame-3626 coordinates -> the cel's frame-3621 coordinates."""
    out = []
    for tok in spec.split():
        corner = tok.endswith("!")
        v = [float(x) for x in tok.rstrip("!").split(",")]
        x = 440.0 + (v[0] - 522.0) / _S26
        y = 1015.0 + (v[1] - 1045.0) / _S26
        s = "%.1f,%.1f" % (x, y)
        if len(v) > 2:
            s += ",%.2f" % (v[2] / _S26)
        out.append(s + ("!" if corner else ""))
    return " ".join(out)


# ------------------------------------------------------------------ trousers and shoes (typed on 3626)
TROUSERS = path(_c26(
    "398,105! 402,160 410,230 424,300 440,380 462,460 485,520 497,560 505,640 520,740 540,830 556,900 562,950 560,985! "
    "545,1005 528,1025 522,1045 530,1062 560,1072 610,1075 660,1070 695,1058 705,1035 700,1005 692,975! "
    "688,930 675,860 664,780 657,700 652,620 648,540 645,470 642,405! "
    "668,440 695,520 705,560 730,640 770,740 810,840 838,915 850,945! 858,972 880,985 915,985 935,975 940,955 932,925! "
    "918,880 905,840 870,740 835,640 805,560 790,500 770,420 745,330 720,240 700,160 685,115! "
    "660,40! 420,40!"))
BAND_L = path(_c26(
    "400,108! 405,160 413,230 427,300 443,380 465,460 488,520 500,560 508,640 523,740 543,830 558,900! "
    "572,915 588,860 590,760 588,640 575,540 545,480 515,400 500,300 490,200 480,105!"))
BAND_R = path(_c26(
    "560,195! 575,220 600,300 640,380 672,440 695,520 705,560 730,640 770,740 810,840 838,915! "
    "850,880 838,820 812,740 778,640 745,560 722,510 700,440 665,375 625,290 590,200!"))
SHOE_TOP = path(_c26("560,985 580,975 620,972 660,975 692,975 700,1005 690,1022 650,1028 600,1026 562,1018 548,1004"))
SOLE = _c26("524,1048,2 535,1064,6 562,1073,7 610,1076,7 660,1071,7 694,1060,6 705,1040,2")

# ------------------------------------------------------------------ shirt (typed on 3621)
SHIRT = path("320,190! 327,177 343,167 367,158 383,153 397,150 422,149 447,151 453,158 470,172 489,190 501,207 514,232 "
             "521,257 527,284 534,307 541,334 545,351 552,362 560,385 568,410 574,440 580,470 585,497! 552,497! "
             "549,480 546,456 540,442! 530,436 515,432 500,431 477,430 454,430 431,431 411,435 398,442 388,450! "
             "386,470 378,497! 350,496! 348,462 343,430 338,400 333,360 329,330 328,300 323,260 320,220")
ARM_R = path("496,186! 510,196 524,226 532,256 540,290 548,330 558,360 570,400 580,440 590,480 596,504! 550,504! "
             "548,478 544,458 538,448! 530,430 517,407 507,383! 505,363 503,337 500,310 498,283 500,257 503,230 500,203")
HAND_R = path("552,496! 585,496! 588,512 586,524 580,531 571,534 562,531 555,523 552,510")
HAND_L = path("356,496! 378,496! 381,512 382,530 381,545 376,556 369,556 364,546 361,530 358,512")
# shaded back: under the lit shoulders, between the two arm seams.  The lit upper back ends in a round U just left of
# the spine; a tongue of shade runs up between it and the lit right shoulder blade.
BACK_SHADE = path("373,243! 381,246 390,241! 397,247 410,260 430,268 443,263 450,250 452,230 453,204! 458,196 465,197! "
                  "468,215 470,230 477,240 490,237 498,223! 501,240 500,257 498,283 500,310 503,337 505,363 507,383! "
                  "517,407 530,430 540,446! 540,465! 388,465! 385,430 383,397 382,363 380,330 375,297 371,265")
# the lighter band over the belt and the light patch below it on the left
BULGE = path("387,377! 390,364 410,360 430,363 447,370 463,375 480,383 493,393 504,404! 490,401 470,398 450,400 "
             "437,410 430,423 423,433 410,447 400,452 390,458! 386,440 384,410")
HEM_SHADE = path("437,411! 450,401 470,398 490,401 504,404! 517,407 530,430 542,446! 542,470! 420,470! 423,434 430,423")
WEDGE = path("369,229! 377,221 386,209! 389,224 390,243! 381,247 372,244!")
# left arm: a grey strip down its outer side and a grey strip along the seam; the lit shirt between them is the ridge
ARM_L_OUT = path("312,255! 326,250 338,258 341,280 342,300 342,330 343,360 346,390 350,420 354,455 358,500! 344,500! "
                 "338,440 330,380 322,320 314,285")
ARM_L_IN = path("363,268! 365,285 367,300 370,320 371,340 366,358 359,378 358,400 360,420 362,440 368,460 371,480 "
                "374,500! 386,500! 388,465 385,430 383,397 382,363 380,330 375,297 372,268")
LINES = [
    # left arm seam: dark at the shoulder, thin across the upper back, strong again from the waist down
    ("367,208,0.5 368,222,2 369,238,2.6 371,252,2 374,272,1.4 377,292,1.4 380,312,1.8 382,330,2.4 383,350,2.6 "
     "383,372,2.6 384,392,2.6 384,414,2.4 385,434,2 387,452,1", "#5a5154", 0.8),
    ("388,195,0.5 388,212,2.4 387,226,3 385,238,1", "#5a5154", 0.8),            # short fold under the left shoulder
    ("350,194,0.5 348,206,2 346,220,2.4 344,234,2 342,246,0.8", "#8a8083", 0.8),  # soft fold down the upper left arm
    ("362,348,0.6 358,360,2.4 354,372,3 351,384,1.5", "#7a7073", 0.8),           # fold across the left forearm
    # dark contour along the outside of the left forearm and wrist
    ("337,386,0.5 338,402,1.6 339,418,1.8 342,432,1.6 346,446,1.6 348,462,1.8 349,478,1.6 350,492,0.8", "#3a3436", 0.7),
    ("351,441,0.6 357,444,1.8 364,446,1.8 370,449,0.6", "#75696d", 0.7),         # crease above the left cuff
    ("383,316,0.6 389,326,2 397,335,2.2 406,342,1.8 415,347,0.5", "#75696d", 0.6),   # two diagonal folds at the waist,
    ("386,354,0.6 392,366,2.4 399,380,3 406,393,2.4 413,406,0.5", "#6a6064", 0.8),   # left of the spine
    ("462,222,0.5 460,236,2.6 458,252,3 457,268,0.8", "#5a5154", 0.8),           # fold beside the right shoulder blade
    ("498,210,0.5 498,228,2.2 497,248,2.6 495,268,2.4 492,286,2 488,301,0.6", "#4e4548", 0.85),   # right arm seam
    ("514,266,0.5 513,282,2.6 511,298,3 510,312,2.4 509,324,0.6", "#4e4548", 0.8),   # crease on the right upper arm
]
LIGHTS = [
    ("492,300,0.6 486,309,2.4 479,318,2.6 471,326,0.8", "#e6dee3", 0.8),         # the pale 'V' under the right arm seam:
    ("472,326,0.6 481,324,2 489,324,1.6 495,322,0.5", "#e6dee3", 0.7),           # its slanted stroke and its base
    ("533,326,0.6 535,334,3 537,343,2.6 538,351,0.5", "#e6dee3", 0.75),          # small highlight on the right arm
]
HAIR = path("372,58 383,53 397,50 410,52 423,57 433,67 438,80 440,97 438,113 435,130 430,142 420,146 410,145 397,145 "
            "380,146 370,143 363,137 357,127 353,113 353,97 355,80 362,67")
NECK = path("397,140! 426,140! 430,152 422,156 404,156 395,152")


def back(c, fog=0.0, glow=1.0):
    """Light from behind, frame-3621 coordinates.  fog = how much the floor haze swallows the legs (0..1);
    glow = strength of the bloom round the shirt."""
    # ---- trousers and shoes
    fill(c, TROUSERS, "#0b0706", blur=2.2)
    with clip(c, TROUSERS):
        fill(c, BAND_L, shader=lin((0, 470), (0, 950), ["#371d18", "#2e1a15", "#1f1312", "#150f0f"], [0.0, 0.3, 0.7, 1.0]), blur=3.5)
        fill(c, BAND_R, shader=lin((0, 520), (0, 940), ["#1d0e0d", "#1b0d0c", "#120805"], [0.0, 0.5, 1.0]), blur=3.0)
        fill(c, SHOE_TOP, "#1c0d10", a=0.7, blur=5)
        taper(c, SOLE, color="#050303", a=0.9, blur=1.5)
    if fog > 0.0:
        with clip(c, TROUSERS):
            fill(c, rect(300, 560, 420, 520), shader=lin((0, 600), (0, 1000), [col("#8d9086", 0.0), col("#8d9086", 0.5 * fog), col("#8d9086", 0.92 * fog)],
                                                         [0.0, 0.5, 1.0]))
    # ---- bloom of the white shirt on the dark tunnel
    if glow > 0.0:
        with glow_layer(c, 11.0, 0.32 * glow):
            fill(c, SHIRT, "#d9cfd4")
    # ---- hands
    fill(c, HAND_L, shader=lin((358, 0), (382, 0), ["#9a959b", "#8d888e", "#5a5558", "#484346"], [0.0, 0.5, 0.75, 1.0]), blur=1.6)
    taper(c, "368,512,0.6 370,530,1.6 372,548,0.6", color="#4a4548", a=0.6, blur=0.8)
    taper(c, "375,514,0.6 376,530,1.4 377,546,0.6", color="#4a4548", a=0.5, blur=0.8)
    fill(c, HAND_R, shader=lin((0, 496), (0, 534), ["#443d3f", "#3c3537", "#2e282a"]), blur=1.8)
    # ---- shirt: lit base and shading drawn as one group, then cut out by the soft silhouette (no pale rim)
    with layer(c, bounds=(280, 120, 630, 530)):
        fill(c, rect(280, 120, 350, 410), shader=lin((0, 165), (0, 330), ["#eee3e6", "#e6dee3", "#c5b6bf"], [0.0, 0.24, 1.0]))
        fill(c, BACK_SHADE, "#84797c", blur=3.2)
        fill(c, BULGE, shader=lin((390, 0), (505, 0), ["#a69ca0", "#bdb5b5", "#b1a7a7"], [0.0, 0.45, 1.0]), blur=3.4)
        fill(c, HEM_SHADE, shader=lin((0, 402), (0, 436), ["#6e6466", "#554e50"]), blur=2.6)
        fill(c, ARM_R, shader=lin((0, 200), (0, 500), ["#6a6263", "#72686a", "#575052", "#423c3d"], [0.0, 0.55, 0.85, 1.0]), blur=1.6)
        fill(c, WEDGE, "#8e8386", blur=2.5)
        # left arm: grey outer strip, grey inner strip along the seam
        fill(c, ARM_L_OUT, shader=lin((0, 260), (0, 480), ["#948a8d", "#a5a3a3"]), blur=3.2)
        fill(c, ARM_L_IN, "#82797c", blur=3.0)
        for spec, colr, a in LIGHTS:
            taper(c, spec, color=colr, a=a, blur=1.6)
        for spec, colr, a in LINES:
            taper(c, spec, color=colr, a=a, blur=1.4)
        with layer(c, blend="dstin", bounds=(280, 120, 630, 530)):
            fill(c, SHIRT, "#ffffff", blur=2.0)
    # ---- neck and hair
    fill(c, NECK, "#aa9fa2", blur=1.6)
    fill(c, HAIR, shader=lin((357, 0), (425, 0), ["#6a0c1b", "#7b1121", "#5d0714", "#30020c", "#27030a"], [0.0, 0.25, 0.5, 0.72, 1.0]), blur=2.4)
    with clip(c, HAIR):
        fill(c, ellipse(376, 82, 14, 22, -8), "#8c1627", a=0.55, blur=7)
        fill(c, "353,118 372,128 400,132 438,118 440,150 350,150", "#2a0a12", a=0.75, blur=7)
        fill(c, "405,48 442,60 444,120 420,138 412,100", "#22020a", a=0.7, blur=8)
