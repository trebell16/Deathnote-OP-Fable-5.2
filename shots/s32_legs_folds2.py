"""In s32_legs_poses2 the lit cloth is typed as shapes whose edges already carry the big zigzag shadow boundaries. The shapes here are the dark folds that lie INSIDE the lit cloth or along an outline (slashes across a thigh, the They cross-dissolve between drawings. FOLD_TONE: default colour ('*') and colours by shape name; a pose may override single ones (`fold_tone`). FOLD_A: opacity of single shapes per drawing (default 1). LIT_A: opacity of single lit shapes per drawing."""

FOLD_TONE = {"*": "#305144"}

FOLDS = {
    0: dict(
        # dark strip down the far side of the screen-left leg
        LS=("560,425! 568,440 548,475 535,520 515,570 480,612 450,650 410,690 372,722 350,760 330,820 300,870 "
            "280,910! 270,890 300,840 322,790 345,735 380,690 420,650 462,610 500,565 525,515 540,470"),
        # crease on the inner side of that knee
        LK="548,728 572,735 556,790 530,838 512,840 530,790",
    ),
    2: dict(
        # slash across the screen-left thigh
        SL="695,387! 745,362 795,328! 798,340! 750,375",
    ),
    3: dict(
        # slash under the hip lobe of the screen-left thigh
        SL="768,393! 810,376 845,362! 848,378! 812,388",
    ),
    4: dict(
        # crease under the hip lobe of the screen-left thigh, a nick on its inner edge
        SL="870,302! 910,296 946,296! 946,306! 905,306",
        NK="900,338! 940,326! 942,336!",
    ),
    6: dict(
        # slash across the top of the screen-left thigh
        SL="975,262! 1010,254 1046,254! 1042,268! 1005,266",
    ),
    7: dict(
        # the dark hollow behind the right knee
        KB="1105,625 1150,605 1160,640 1158,690 1145,720 1118,742 1095,720 1090,670",
    ),
    8: dict(
        # darker band down the lit shin
        LD="1105,892 1085,930 1060,970 1040,1005 1025,1050 1040,1060 1060,1010 1085,965 1110,925 1125,895",
    ),
    9: dict(
        # slashes across the lit pelvis
        F1="1045,128! 1090,133 1132,150! 1090,142",
        F2="1040,160! 1100,170 1137,186! 1095,178",
        F5="1150,150! 1168,160 1186,188! 1165,172",
    ),
    10: dict(
        S1="1075,124! 1130,132 1180,148 1216,172! 1178,156 1128,142",
        S3="1125,207! 1170,213 1215,228 1246,241! 1212,236 1168,222",
        S4="1185,128! 1205,150 1232,188 1252,226! 1238,215 1215,185 1195,158",
    ),
    11: dict(
        S1="1140,221! 1172,226 1202,236! 1170,232",
        S3="1150,172! 1190,188 1236,214! 1192,196",
    ),
}

FOLD_A = {
    0: dict(LK=0.8),
}

LIT_A = {}
