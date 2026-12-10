"""(FIG, HEAD, BODY in s34_misastreet_fig.py), imported unchanged: this file only redraws the shapes."""
from dn import *
import numpy as np
import skia

from .s34_misastreet_fig import FIG, HEAD, BODY          # per-key placement / lean / walk: not touched


# ------------------------------------------------------------------------------------------------ palette (3762)
INK = "#12212a"            # the dark teal line round the figure against the mist
HAIR = "#121414"
HAIR_LIT = "#444f52"
TAIL_L_LIT = "#3f4b50"
TAIL_L_DK = "#1a2122"
TAIL_R_DK = "#15191b"
TAIL_R_LIT = "#3a4046"
SKIN = "#423f43"
SKIN_LIT = "#8a898c"
JK_DEEP = "#090b0d"
JK_MID = "#0e1114"
JK_LIT = "#222a31"
SKIRT_C = "#010303"
HAND_LIT = "#5c5e65"
HAND_MID = "#323339"

PIV_L, PIV_R, ELB_R = (716, 672), (893, 672), (903, 822)
PIV_HEAD, PIV_TL, PIV_TR = (806, 640), (747, 495), (857, 494)

# ------------------------------------------------------------------------------------------------ legs
THIGH_L = path("712,1046! 797,1046! 797,1094! 713.5,1094!")
THIGH_R = path("800,1046! 879.5,1046! 880.5,1094! 800,1094!")
THIGH_L_LIT = path("712.3,1050! 719.5,1050 721.5,1065 722,1094! 713.4,1094!")
THIGH_SLIVER = path("881,1051.5 884.5,1052 885,1060 884,1066 881.6,1064")

# ------------------------------------------------------------------------------------------------ skirt + belt
SKIRT = path("744,868! 871,866! 874.4,883 878.6,905.5 882,926 886,950 888,1000 889,1040 888,1050! 880,1048.6 "
             "852,1047.8 796.6,1047.8 741,1049.4 713,1049.4 699.4,1046! 698,1041.6 699.4,1022 702.8,1000 "
             "707.8,977.8 714.7,955.5 723,933 731,911 738,891.6 743,875")
SKIRT_EDGE_L = "743,875 738,891.6 731,911 723,933 714.7,955.5 707.8,977.8 702.8,1000 699.4,1022 698,1041.6"
SKIRT_HEM = "698.5,1043,0.6 713,1048.6,1.6 741,1048.8,1.6 796.6,1047.2,1.4 852,1047.2,1.4 880,1048,1.4 888,1049.4,0.6"
PLEATS = ["762,886,0.4 757,930,1.6 750,980,1.8 744,1030,1.4 742,1046,0.4",
          "806,888,0.4 806,935,1.4 805,990,1.6 804,1046,0.4",
          "846,888,0.4 850,935,1.4 855,990,1.6 858,1044,0.4"]
BELT = path("744,865! 800,863.6 871,863.5! 871.6,880.5 800,884.5 744,880.5!")

# ------------------------------------------------------------------------------------------------ jacket
TORSO = path("750,650! 738,651 727,656 713,663 705,670 701,679 699,695 703,720 716,760 722,810 727,866! 745,869! "
             "800,867 870,865! 881,864! 884,810 890,760 904,720 913,695 915,676 909,670 897,662 883,655 871,650.5! "
             "864,647 856,641 848,635 841,630! 785,631! 780,630 772,633 764,640 758,650!")
# left sleeve (picture left, the lamp side): shoulder -> elbow bump -> cuff -> inner edge -> armpit (under the body)
SLEEVE_L = path("724,657 713,663 705,670 701,679 698,691 695,705 692,719 690,727! 692,738 692.5,752 692,769 689,786 "
                "685.5,799 682,813 678.6,827 676,841 672,852 667.5,872 662.8,894 657.8,917 653.6,939 650,958 "
                "647.5,973! 652,980 660,982 672,982.5 687,984! 696,979 700.5,973! 703.6,955.5 707.8,933 713,911 "
                "720,889 725.8,872 728.6,865! 725,840 726,800 731,762 738,722 736,690!")
SLEEVE_L_OUT = ("724,657 713,663 705,670 701,679 698,691 695,705 692,719 690,727 692,738 692.5,752 692,769 689,786 "
                "685.5,799 682,813 678.6,827 676,841 672,852 667.5,872 662.8,894 657.8,917 653.6,939 650,958 647.5,973")
SLEEVE_L_CUFF = "647.5,973 652,980 660,982 672,982.5 687,984 696,979 700.5,973"
SLEEVE_L_IN = "700.5,973 703.6,955.5 707.8,933 713,911 720,889 725.8,872 728.6,865"
SLEEVE_R = path("884,655 897,662 909,670 915,676 917.5,685.5 919,699 920,713 922,727 923.6,735.5! 921.6,749 923,769 "
                "925,788 927,808 929.4,827 931,848 932.8,878 934.7,905.5 936,933 937,961 936.6,980 936,987! "
                "930.4,991 921.6,992.8 914.9,993.9 900,994.4 888,994.4! 887,975 886.5,950 886,925 885.5,905.5 "
                "883,883 880,864! 878,840 874,800 870,762 868,722 870,690!")
SLEEVE_R_OUT = ("884,655 897,662 909,670 915,676 917.5,685.5 919,699 920,713 922,727 923.6,735.5 921.6,749 923,769 "
                "925,788 927,808 929.4,827 931,848 932.8,878 934.7,905.5 936,933 937,961 936.6,980 936,987")
FOREARM_R = path("929,822! 931,848 932.8,878 934.7,905.5 936,933 937,961 936.6,980 936,987! 930.4,991 921.6,992.8 "
                 "914.9,993.9 900,994.4 888,994.4! 887,975 886.5,950 886,925 885.5,905.5 883,883 880,864 878,842 877,822!")
FOREARM_R_OUT = "929,822 931,848 932.8,878 934.7,905.5 936,933 937,961 936.6,980 936,987"
FOREARM_R_CUFF = "936,987 930.4,991 921.6,992.8 914.9,993.9 900,994.4 888,994.4"
# collar: two lit bands that climb from the shoulders to the neck; lapels below them with a notch on the outside
COLLAR_L = path("757,651 760,645 764,640 772,633 780,630 785.5,631! 786,636.5! 779,637 772,641 766,648 762,657!")
COLLAR_R = path("839,631! 841,630 848,635 856,641 864,647 871,650.5! 868,656! 860,651 852,645.5 845,640.5 839.5,637.5!")
LAPEL_L = path("762,657! 766,648 772,641 779,637 780,646! 779.5,680 778.5,700 776,722 772,748! 764,735 752,715 "
               "744,699! 750,688 756,672")
LAPEL_R = path("868,656! 860,651 852,645.5 845,640.5 840,646! 840.5,680 842,700 843.5,722 846,748! 855,735 866,715 "
               "874,698! 870,686 866,670")
LAPEL_L_EDGE = "762,657,0.5 756,672,1.6 750,688,1.8 744,699,2.2 752,715,2 764,735,1.8 772,748,0.6"
LAPEL_R_EDGE = "868,656,0.5 866,670,1.6 870,686,1.8 874,698,2.2 866,715,2 855,735,1.8 846,748,0.6"
FRONT_L = "779.5,680,0.6 778.8,700,1.6 778,722,1.8 776.5,748,1.8 775,770,1.8 773,800,1.8 771.5,830,1.6 770,856,0.6"
FRONT_R = "840.5,680,0.6 842,700,1.6 843,722,1.8 844,748,1.8 846,770,1.8 848,800,1.8 849.5,830,1.6 850.5,856,0.6"
# the maroon top between the jacket fronts (square neckline) and the chest above it
TOP = path("779.5,679.5! 840.5,679.5! 842,700 843,722 844,748 846,770 848,800 849.5,830 850.5,866! 769,868! 770,856 "
           "771.5,830 773,800 775,770 776.5,748 778,722 778.8,700")
CHEST = path("778.5,644! 840,644! 840.5,676 838,679.5! 781.5,679.5! 779,676")
CHEST_LIT = path("781,643.5 788,647 793,652 792.4,658 788,659.6 784,654 781.6,648")
CORD_R = "833,650,0.5 830.5,658,1.3 828,666,1.3 823,679,1"
CORD_R2 = "823,679,0.8 816,698,1 808.5,713,0.5"
CORD_L = "784,660,0.5 786.5,669,1.2 790,679,1"
CORD_L2 = "790,679,0.8 797,698,1 804,713,0.5"
# her long hair falls in front of both shoulders: two soft dark masses with pointed ends, darker than the jacket
HAIR_FRONT_L = path("772,640 778,660 777,700 772,740 766,766! 760,750 752,769! 745,746 738,722 736,700 742,680 750,660 758,648")
HAIR_FRONT_R = path("840,640 842,680 846,720 852,750 858,768! 864,750 872,766! 880,745 884,720 882,698 872,676 862,658 852,646")
PENDANT = path("806,712.5! 807.6,716! 810.6,717.2! 807.6,719! 806.6,724.5! 804.6,719.2! 801.8,717.6! 804.8,716!")

# ------------------------------------------------------------------------------------------------ hands
# left hand (lamp side): back of the hand, the four fingers bunched to one pointed tip, the thumb on the right
HAND_L = path("656,983! 654.2,995.5 652,1006.7 649.8,1017.8 647.5,1027.8 646.4,1032! 647.5,1037.8 649.8,1044.4 "
              "654.2,1050 660.9,1056.7 668.7,1062.8 675.3,1066.7 678,1067.5! 680.9,1065.5 681.4,1063.3 679.8,1057.8 "
              "677.5,1051 675.9,1045.5 674.8,1043.9! 679.8,1048.9 682,1053.3 685.3,1055! 687.5,1053.3 687.8,1048.9 "
              "687.5,1037.8 687,1026.7 686.4,1015.5 685.9,1004.4 685.3,993.3 685,983!")
HAND_L_LIT = path("658.7,984! 664.2,984.5! 663.7,993.3 662.5,1004.4 660.3,1015.5 658,1024.4 657,1029.5! 665.3,1029.4 "
                  "674.2,1030 679.8,1029.4! 679.8,1031 665.3,1032.4 654.2,1034.6 648.7,1034.4! 647.6,1031 649.8,1022 "
                  "652.5,1011 655.3,1000 657.8,989")
HAND_L_FING = path("646,1035.6! 680.5,1031.5! 682,1070! 646,1070!")
HAND_L_THUMB = path("680.5,1031! 687.6,1030.5! 687.8,1049 687.5,1053.3 685.3,1055 682,1053.3 679.8,1048.9 676.5,1044.6 677.5,1038")
HAND_L_EDGE = ("656,984 654.2,995.5 652,1006.7 649.8,1017.8 647.5,1027.8 646.4,1032 647.5,1037.8 649.8,1044.4 654.2,1050 "
               "660.9,1056.7 668.7,1062.8 675.3,1066.7 678,1067.5")
HAND_L_FLINES = ["655,1038,0.4 661.5,1047,1.2 668.5,1056.5,0.4", "663,1036,0.4 668.5,1045,1.2 674.5,1055,0.4",
                 "671,1035,0.4 673.5,1040,1 675,1044,0.4"]
INDEX_LIT = "674.8,1044.5,0.6 677,1049,2.2 679.5,1054.5,1"
# right hand (shade side): a block with a bulge at the knuckles, fingers folded to a tip at the lower left
HAND_R = path("888,993! 888,1020.5 888,1042.8 887,1049.4 884.3,1052.8! 885.4,1062.8 887.7,1067.8 888.2,1068.9! "
              "892.7,1067.8 899.3,1065 904.9,1061.7 910.4,1057.2 914.9,1050.5 917.7,1042.8 918.2,1036! 916.5,1030.5 "
              "914.9,1020.5 914,1009.4 913.2,1000.5 913.8,993!")
HAND_R_FING = path("883,1040! 919,1034! 920,1072! 883,1072!")
HAND_R_EDGE = ("888.2,1068.9 892.7,1067.8 899.3,1065 904.9,1061.7 910.4,1057.2 914.9,1050.5 917.7,1042.8 918.2,1036 "
               "916.5,1030.5 914.9,1020.5 914,1009.4 913.2,1000.5")
HAND_R_FLINES = ["896,1042,0.4 895,1052,1.2 893.5,1062,0.4", "904,1040.5,0.4 903.5,1049,1.2 902,1058,0.4",
                 "911,1039,0.4 910.5,1046,1 909.5,1052,0.4"]

# ------------------------------------------------------------------------------------------------ head: hair
# hair: the cap with its two sides hanging to the shoulders
CAP = path("759,489 765,482 772,476 780,471.6 790,469 802,468 814,468.4 826,470 836,473.6 845,479.6 852,486 857,491! "
           "860,505 864,518 867,526 866.5,545 867,560 871,572 874.5,585 872,597 869,612 868,630 870,648! 868,664! 746,664! "
           "741.5,648! 742,630 742.4,610 742.4,590 742,570 741.5,540 745,530 750,516 756,500")
CAP_TOP = "759,489 765,482 772,476 780,471.6 790,469 802,468 814,468.4 826,470 836,473.6 845,479.6 852,486 857,491"
CAP_SIDE_L = "741.5,540 742,570 742.4,590 742.4,610 742,630 741.5,648"
CAP_SIDE_R = "867,526 866.5,545 867,560 871,572"
CAP_SIDE_R2 = "872,597 869,612 868,630 870,648"
# the light on the hair: a soft band just inside the top outline and a strip down the lamp side
CAP_BAND = "762,493,2 767,486,6 774,480.5,8 782,476.5,9 791,474,9.5 802,473,9.5 814,473,8.5 825,474.5,7 835,477.5,5.5 843,482.5,4 850,489,3 855,496,1.5"
CAP_STRIP = taper_path("757,497,3 752,512,6 748,528,7 746.5,545,7 746,565,6 745.5,590,5 745.2,615,4.5 745,640,4 745,654,3")
TIE_L, TIE_R = (759, 489), (857, 491)
TAIL_L_K = {
    3724: "733,482! 726,480 718,480 711,481 702,492 697,508 694.4,537 698,566 704,594 708.4,616! 711,606! 712.5,612 "
          "714,618 715,623! 718.5,610 720.5,590 722,560 724,532! 727,512 731,492",
    3740: "750,487! 744,486 735,484 728,486 722,494 717,508 712.4,538 716,568 721.6,594 723,610! 726,602! 729,612 "
          "731.5,626 733,640! 737,622 739.5,600 740.5,575 742,545! 746,525 749,505",
    3762: "759,489! 750,487 738,483 730,484 721,495 713.6,512 708.2,540 710,570 714,596 713.6,620! 720,598! 724,611 "
          "730,628 735.6,643! 736.2,620 737,590 739.5,560 741,538! 748,522 755,503",
    3772: "749,485! 744,484 733,480 723,483 716,492 710,506 704.4,536 708.5,562 713.5,590 713.6,608! 718,598! 722,606 "
          "728,620 737,642! 738,630 737.6,610 737,580 738,562! 744,535 748,505",
    3788: "744,480! 738,480 730,479 722,480 715,487 709,498 702.4,532 707,562 714.5,590 715.6,600! 720,590! 723,602 "
          "727.5,622 733,648! 734.4,630 735,610 735,580 734.4,562! 738,530 742,500",
}
TAIL_R_K = {
    3724: "836,482! 843,481 850,480.4 856,485 862,497 867.5,516 871.6,552 869.5,584 865,604 860,618! 858.5,613! "
          "856.5,621 854.4,628! 852.5,612 851,590 849,568 845,550 842,544! 839.5,525 837,500",
    3740: "851,486! 857,485.6 868,484.4 875,489 880,498 885,510 892.4,548 891.5,582 888,602 886,612! 884.5,609! "
          "882,620 879,628! 878,618 875,602 871,586 868,570 866,557! 862,530 855,505",
    3762: "857,491! 866,488.5 879,484.4 887,489.5 894,503 900.4,528 903,560 901,588 896,608 892,618! 890,614! "
          "887,626 882,634! 880,618 877,596 874.5,572 873,546 867,524! 862.5,512 858.5,500",
    3772: "848,484! 854,483 864.5,480 872,484 878,492 884,504 891,550 892,578 890.5,592 893,614! 888,608! 887,622 "
          "889,634! 884,626 879,610 873,594 868,578 862,545! 857,520 851,498",
    3788: "840,479! 846,479 857,478 866,483 872,492 876,502 881,534 885,570 889.5,592 895.6,611! 890,606! 892,618 "
          "897,631! 890,622 882,606 874,590 866,574 857,554! 850,520 844,495",
}
TAIL_FRAMES = (3724, 3740, 3762, 3772, 3788)
# which key drawing shows when (0..4 = the five keys in order, halves = an in-between); same holds as the placement
_TP = [(3716, 0), (3726, 0), (3729, 0.5), (3733, 0.5), (3736, 1), (3741, 1), (3744, 1.3), (3747, 1.3), (3749, 1.6),
       (3752, 1.6), (3754, 1.85), (3757, 1.85), (3760, 2), (3763, 2), (3766, 3), (3771, 3), (3774, 3.5), (3779, 3.5),
       (3781, 4), (3797, 4)]
TAILP = Track(_TP)


def _fig_matrix(f):
    """the figure's and the head's transform at frame f (the same xf calls as draw_misa / figure), as 3x3 numbers"""
    c_ = new_surface(8, 8).getCanvas()
    dx, lean, sx, sy, dy = FIG(f)
    with xf(c_, tx=dx, ty=dy, rot=lean, sx=sx, sy=sy, about=(800, 1250)):
        with xf(c_, ty=BODY(f)[4], rot=HEAD(f)[0], about=PIV_HEAD):
            return np.array(c_.getTotalMatrix().get9(), dtype=float).reshape(3, 3)


def _to_design(spec, f, tie):
    """a key typed in screen pixels of frame f -> design frame, its first point (the tie) put on the design's tie"""
    m = _fig_matrix(f)
    mi = np.linalg.inv(m)
    toks = spec.split()
    x0, y0 = [float(v) for v in toks[0].rstrip("!").split(",")]
    t = m @ np.array([tie[0], tie[1], 1.0])
    out = []
    for tok in toks:
        x, y = [float(v) for v in tok.rstrip("!").split(",")]
        p = mi @ np.array([x - x0 + t[0], y - y0 + t[1], 1.0])
        out.append("%.2f,%.2f%s" % (p[0], p[1], "!" if tok.endswith("!") else ""))
    assert len(out) == 20
    return " ".join(out)


TAIL_L_D = [_to_design(TAIL_L_K[f_], f_, TIE_L) for f_ in TAIL_FRAMES]
TAIL_R_D = [_to_design(TAIL_R_K[f_], f_, TIE_R) for f_ in TAIL_FRAMES]


def tail_specs(u):
    """the two tail outlines (design frame) for key position u (0..4)"""
    i = int(min(max(u, 0.0), 3.999))
    t = min(max(u - i, 0.0), 1.0)
    if t < 1e-3:
        return TAIL_L_D[i], TAIL_R_D[i]
    return tween(TAIL_L_D[i], TAIL_L_D[i + 1], t), tween(TAIL_R_D[i], TAIL_R_D[i + 1], t)


# ------------------------------------------------------------------------------------------------ head: face
FACE_DN = ("768,566! 844,566! 844,578 843.5,584 842.5,590 840,599 835.5,608 830,616 823,622.5 816,628 809,631 802,629.5 "
           "795,625 786,619 779,612 773,604 769.5,596 768.5,584")
FACE_UP = ("768,557! 844,557! 844,574 843.5,580 842.5,587 840,596 835.5,605 830,613 823,619.5 816,625 809,628.2 802,627 "
           "795,622.5 786,616.5 779,610 773,602.5 769.5,594 768.5,580")
NECK = path("783,614! 838,612! 840.5,636! 782.5,636!")
NECK_LIT = path("783,619.5 785,620.5 790,626 794,630.5 793,632.5 790,631.5 786,627.5 783.6,623")
RIM_CHEEK = "769,582,0.8 770,590,2.4 772,597,2.8 775.3,603.5,2.6 779.5,609.5,2.2 784.5,615,1.2"
CHOKER = path("784,632! 795,636.5 810,638 825,636.5 840,631! 841,644! 826,648.5 810,649.5 795,648.5 782,645!")
# fringe: the dark mass over the forehead with its row of pointed lock tips (left to right), then the six thin gaps
# of forehead between the locks (each pointed at the top) and the long lock that falls between the eyes
FRINGE = path("764,530! 848,530! 846,570! 842,574.5 838.8,569! 830.6,569! 829,574 826.8,570.5! 820.2,570.5! 817,577 "
              "814.4,575.5! 810.2,575.5! 808,578.5 806.5,576! 803.5,584! 799,580 794,576.5 788,574.5 785.9,568.5! "
              "781.2,568! 779,574.5 777.4,569.5! 772.6,569! 770,575 768,574!")
GAPS = [(path(s_), t_) for s_, t_ in [
        ("775,557.5! 778,564 777.6,569.6! 772.4,569! 773,562.5", "#323336"),
        ("782.8,548! 785,554.5 786.2,561.5 786.2,568.6! 780.8,568! 780.6,561 781.4,554", "#35363a"),
        ("798,546! 800.2,553 802,560 804.8,570 806.8,576.4! 803.6,584! 801.4,580 798.6,570 796.8,560 796.6,553", "#313136"),
        ("811.8,557! 814,563.5 815,570 814.6,575.6! 810,575.6! 809.6,569 810.4,563", "#2c2b2f"),
        ("822.4,550! 825,556.5 826.8,564 827,570.6! 820,570.6! 819.6,563.5 820.6,556", "#303135"),
        ("835.2,551.5! 837.8,558.5 839,569! 830.4,569! 831.4,562 833.4,556", "#3c3c40")]]
LOCK_MID = path("786,566! 797,548! 797,560 799,570 801.6,580 803.6,584.4! 799,580.5 794,577 789,575")
EYE = {
    "lid_l": ("771.5,580.5,1.6 774.5,577,4 780,575.2,5 787,575.6,5 792.5,577.6,4 797,581,1.6",
              "770.5,579,1.6 773.5,575,4 779.5,573,5 786,573.2,5 791.5,575,4 796,579.5,1.6"),
    "iris_l": ("777,579.6 778.7,576.5 783,575.2 787.3,576.5 789,579.6 787.3,582.8 783,584 778.7,582.8",
               "777.1,577.6 778.7,574.5 782.5,573.2 786.3,574.5 787.9,577.6 786.3,580.7 782.5,582 778.7,580.7"),
    "white_l": ("772.8,578.6 774.5,576.6 777.5,576.4 778.8,578.2 777.8,580.2 775,580.6",
                "771.6,578 773.4,575.4 776.4,575 777.4,577.8 776.4,580.6 773.6,581"),
    "lid_r": ("820,574.6,1.6 824.5,573.2,4 830,574,5 835.5,575.2,5 840,577,4 842.4,581,1.6",
              "819,575.4,1.6 823,572.2,4 829,571,5 835.5,571.6,5 840,574,4 843,578.6,1.6"),
    "iris_r": ("823,580.6 824.6,577.2 828.6,575.8 832.6,577.2 834.2,580.6 832.6,584.1 828.6,585.4 824.6,584.1",
               "823.6,577.4 825.2,574.3 829,573 832.8,574.3 834.4,577.4 832.8,580.5 829,581.8 825.2,580.5"),
    "white_r": ("834.2,581.8 835.4,580 838,579.8 839.8,581.6 839,584 836,584.4",
                "835,578 836.2,575.4 839,575 840.8,577.6 839.8,580.8 836.8,581.2"),
    "low_l": ("775,582.6,0.3 782,584,0.8 790,582.4,0.3", "774,583,0.3 782,584.2,1 790,582.6,0.3"),
    "low_r": ("824,586,0.3 830,586.6,0.8 838,585,0.3", "823,582.8,0.3 830,584,1 838.5,582.4,0.3"),
}
_E = [(3716, 1.0), (3741, 1.0), (3744, 0.6), (3747, 0.6), (3749, 0.3), (3752, 0.3), (3754, 0.1), (3757, 0.1),
      (3760, 0.0), (3764, 0.0), (3767, 0.8), (3772, 0.8), (3774, 0.9), (3779, 0.9), (3781, 1.0), (3797, 1.0)]
EYES = Track(_E)

_WEAVE = noise(0.11, 0.045, 3, seed=7, gain=1.5)


def _ink(c, spec, w=1.7, a=0.75):
    stroke(c, path(spec, closed=False), INK, w, a=min(1.0, a * 1.2), blur=0.15)


def _legs(c):
    fill(c, THIGH_L, "#232225", blur=0.5)
    fill(c, THIGH_R, "#262528", blur=0.5)
    fill(c, rect(700, 1042, 190, 14), "#141518", a=0.75, blur=4)          # the skirt's shadow on the thighs
    fill(c, THIGH_L_LIT, "#4b4b53", a=0.95, blur=0.8)
    fill(c, rect(796.8, 1046, 3.2, 50), "#17181b", blur=0.7)               # the gap between the thighs
    fill(c, THIGH_SLIVER, "#4a5253", blur=0.6)


def _skirt(c):
    fill(c, SKIRT, SKIRT_C, blur=0.3)
    with clip(c, SKIRT):
        stroke(c, path(SKIRT_EDGE_L, closed=False), "#131a1d", 12, a=0.9, blur=3.5)       # the lamp-side edge
        fill(c, rect(690, 1036, 210, 16), "#0b0d0b", a=0.8, blur=4)
        for p_ in PLEATS:
            taper(c, p_, color="#080c0e", a=0.22, blur=1.6)
    _ink(c, SKIRT_EDGE_L, 1.9, 0.75)
    taper(c, SKIRT_HEM, color="#0a1114", a=0.8, blur=0.5)


def _belt(c):
    fill(c, BELT, "#0f1013", blur=0.4)
    with clip(c, BELT):
        for i in range(17):
            x = 747 + i * 7.6
            sag = 2.2 * (1 - ((x - 808) / 64.0) ** 2)
            fill(c, rect(x, 867.4 + sag, 3.6, 3.4), "#1b1e20", a=0.8, blur=0.5)
            fill(c, rect(x + 3.8, 874.6 + sag, 3.6, 3.4), "#181b1d", a=0.8, blur=0.5)


def _torso(c):
    fill(c, TORSO, JK_DEEP, blur=0.3)
    with clip(c, TORSO):
        # upper chest and shoulders are a little lighter than the body below the lapels
        fill(c, path("700,668 730,654 762,652 774,690 760,722 730,726 700,715"), "#15191c", a=0.75, blur=7)
        fill(c, path("866,652 900,664 914,690 908,722 880,724 850,715 846,680"), "#0f1114", a=0.7, blur=7)
        fill(c, LAPEL_L, "#0d0f11", a=0.6, blur=2.5)
        fill(c, LAPEL_R, "#0b0c0e", a=0.6, blur=2.5)
        taper(c, LAPEL_L_EDGE, color="#020303", a=0.3, blur=1.0)
        taper(c, LAPEL_R_EDGE, color="#020303", a=0.3, blur=1.0)
        fill(c, HAIR_FRONT_L, "#040505", a=0.9, blur=2.5)
        fill(c, HAIR_FRONT_R, "#040505", a=0.9, blur=2.5)
        fill(c, COLLAR_L, "#191b1d", blur=2.2)
        fill(c, COLLAR_R, "#131417", blur=2.2)
        tex_fill(c, TORSO, _WEAVE, a=0.14, blend="soft")
    # chest, top, necklace
    fill(c, CHEST, "#3d3c43", blur=0.4)
    fill(c, CHEST_LIT, "#a09fa3", blur=0.5)
    taper(c, CORD_R, color="#17151a", a=0.85)
    taper(c, CORD_L, color="#1d1b20", a=0.6)
    fill(c, TOP, shader=lin((0, 680), (0, 866), ["#1a0e17", "#1d1019", "#190e16", "#090508", "#060406"],
                            [0, 0.11, 0.25, 0.37, 1.0]), blur=0.5)
    taper(c, CORD_R2, color="#2c1c28", a=0.6)
    taper(c, CORD_L2, color="#2c1c28", a=0.6)
    fill(c, PENDANT, "#6a6068", blur=0.5)
    # the jacket fronts' edges against the top
    taper(c, FRONT_L, color="#050506", a=0.9, blur=0.6)
    taper(c, FRONT_R, color="#050506", a=0.9, blur=0.6)
    _ink(c, "750,650 738,651 727,656 713,663", 2.0, 0.8)
    _ink(c, "871,650.5 883,655 897,662", 2.0, 0.8)


def _sleeve_l(c):
    fill(c, HAND_L, HAND_MID, blur=0.5)
    with clip(c, HAND_L):
        fill(c, HAND_L_FING, "#252b32", a=0.9, blur=1.0)
        fill(c, HAND_L_LIT, "#53555c", a=0.85, blur=0.9)
        fill(c, HAND_L_THUMB, "#242c32", blur=0.7)
        for s_ in HAND_L_FLINES:
            taper(c, s_, color="#151b22", a=0.55)
        taper(c, INDEX_LIT, color="#4a4f55", blur=0.4)
    _ink(c, HAND_L_EDGE, 1.6, 0.7)
    fill(c, SLEEVE_L, "#0b0d10", blur=0.3)
    with clip(c, SLEEVE_L):
        stroke(c, path(SLEEVE_L_OUT, closed=False), JK_LIT, 22, blur=4.5)             # lit by the lamp
        taper(c, "734,700,0.4 728,760,1.6 720,820,1.8 710,880,1.6 700,930,1.2 692,968,0.4", color="#06080a", a=0.35, blur=1.6)
        taper(c, "691,730,0.5 696,734,1.6 703,737,1.2 708,737,0.4", color="#050607", a=0.35, blur=1.0)   # elbow crease
        tex_fill(c, SLEEVE_L, _WEAVE, a=0.14, blend="soft")
    _ink(c, SLEEVE_L_OUT, 2.1, 0.85)
    _ink(c, SLEEVE_L_CUFF, 2.0, 0.8)
    _ink(c, SLEEVE_L_IN, 1.4, 0.5)


def _hand_r(c):
    fill(c, HAND_R, "#2a2c31", blur=0.5)
    with clip(c, HAND_R):
        fill(c, rect(887, 990, 8, 60), "#252629", a=0.8, blur=2)
        fill(c, HAND_R_FING, "#222c33", a=0.9, blur=1.2)
        for s_ in HAND_R_FLINES:
            taper(c, s_, color="#141b21", a=0.5)
    _ink(c, HAND_R_EDGE, 1.7, 0.75)


def _forearm_r(c):
    fill(c, FOREARM_R, "#0b0d0f", blur=0.3)
    with clip(c, FOREARM_R):
        stroke(c, path(FOREARM_R_OUT, closed=False), "#121a1f", 16, a=0.9, blur=3.5)
        tex_fill(c, FOREARM_R, _WEAVE, a=0.14, blend="soft")
    _ink(c, FOREARM_R_OUT, 2.1, 0.8)
    _ink(c, FOREARM_R_CUFF, 2.0, 0.75)


def _sleeve_r(c):
    fill(c, SLEEVE_R, "#0b0d0f", blur=0.3)
    with clip(c, SLEEVE_R):
        stroke(c, path(SLEEVE_R_OUT, closed=False), "#121a1f", 16, a=0.9, blur=3.5)
        taper(c, "923,738,0.5 918,741,1.6 911,744,1.2 906,744,0.4", color="#040506", a=0.35, blur=1.0)   # elbow crease
        tex_fill(c, SLEEVE_R, _WEAVE, a=0.14, blend="soft")
    _ink(c, SLEEVE_R_OUT, 2.1, 0.8)


def _pp(spec):
    return [(float(p[0]), float(p[1])) for p in pts(spec)[0]]      # a typed string or a tween() result


def _fmt(points, corners=(), widths=None):
    out = []
    for i, p in enumerate(points):
        s_ = "%.2f,%.2f" % (p[0], p[1])
        if widths is not None:
            s_ += ",%.2f" % widths[i]
        out.append(s_ + ("!" if i in corners else ""))
    return " ".join(out)


# outer-edge point <-> the inner-edge point across the tail (left tail / right tail): the lit band and the strand
# lines are constructed between them
_PAIR_L = [(1, 19), (2, 19), (3, 18), (4, 18), (5, 17), (6, 16), (7, 15), (8, 14)]
_PAIR_R = [(1, 19), (2, 19), (3, 18), (4, 18), (5, 17), (6, 16), (7, 14), (8, 13)]
_SW = [0.4, 1.0, 1.3, 1.5, 1.5, 1.4, 1.3, 1.0, 0.4]


def _across(P, t, pairs):
    return [(P[a][0] + (P[b][0] - P[a][0]) * t, P[a][1] + (P[b][1] - P[a][1]) * t) for a, b in pairs]


def _tail(c, spec, left):
    P = _pp(spec)
    shape = path(spec)
    fill(c, shape, TAIL_L_DK if left else TAIL_R_DK, blur=0.3)
    with clip(c, shape):
        if left:
            # lit by the lamp: a band along the top and the outer edge, a third of the way across
            band = [P[i] for i in range(0, 10)] + _across(P, 0.27, _PAIR_L)[::-1]
            fill(c, path(_fmt(band, corners=(0, 9))), blur=1.2, shader=lin((0, P[2][1]), (0, P[9][1]),
                 ["#526365", "#44555a", "#3a494b"], [0, 0.25, 1.0]))
            taper(c, _fmt(_across(P, 0.52, _PAIR_L) + [P[10]], widths=_SW), color="#0d1315", a=0.6, blur=0.5)
            taper(c, _fmt(_across(P, 0.8, _PAIR_L) + [P[13]], widths=_SW), color="#0d1315", a=0.5, blur=0.5)
        else:
            top = [P[i] for i in range(0, 5)] + _across(P, 0.22, _PAIR_R[:4])[::-1]
            fill(c, path(_fmt(top, corners=(0, 4))), TAIL_R_LIT, blur=1.4)
            taper(c, _fmt(_across(P, 0.1, _PAIR_R[3:]) + [P[9]], widths=[1, 3, 3.5, 3, 2.2, 0.5]), color="#262f33", blur=1.0)
            taper(c, _fmt(_across(P, 0.45, _PAIR_R) + [P[10]], widths=_SW), color="#0a0e0f", a=0.6, blur=0.5)
            taper(c, _fmt(_across(P, 0.75, _PAIR_R) + [P[12]], widths=_SW), color="#0a0e0f", a=0.5, blur=0.5)
    n_in = 17
    _ink(c, _fmt(P[0:10]), 2.4, 0.9)
    _ink(c, _fmt(P[10:n_in + 1]), 1.6, 0.7)


def _hair_back(c):
    fill(c, CAP, HAIR, blur=0.3)
    with clip(c, CAP):
        taper(c, CAP_BAND, color="#45484a", a=0.85, blur=1.8)
        fill(c, CAP_STRIP, shader=lin((0, 497), (0, 654), ["#45484a", "#3a3c3c", "#242929", "#1a1f1f"],
                                      [0, 0.38, 0.66, 1.0]), blur=1.2)
    _ink(c, CAP_TOP, 2.4, 0.9)
    _ink(c, CAP_SIDE_L, 1.5, 0.6)
    _ink(c, CAP_SIDE_R, 1.5, 0.6)
    _ink(c, CAP_SIDE_R2, 1.5, 0.6)


def _eyes(c, op):
    def k(name):
        a, b = EYE[name]
        return tween(a, b, op)
    for side, cw in (("l", "#86888e"), ("r", "#646268")):
        fill(c, path(k("white_" + side)), cw, blur=0.5)
        fill(c, path(k("iris_" + side)), "#15161c", blur=0.4)
        taper(c, k("lid_" + side), color="#0d0e11", blur=0.3)
        taper(c, k("low_" + side), color="#201e23", a=0.35 + 0.35 * op)


def _face(c, up):
    """up: 0 = head lowered as on 3762 (the typed drawing), 1 = head up and eyes open (3724 3740 3772 3788): the
    fringe sits 9 px higher in the head, the eyes 6.5, the nostrils 5, the chin 2.5 (rows read against the cap top)"""
    fill(c, NECK, "#1c1a1c")
    with xf(c, ty=-2.0 * up):
        fill(c, NECK_LIT, "#9a979b", blur=0.5)
    fill(c, CHOKER, "#121113", blur=0.4)
    face = path(tween(FACE_DN, FACE_UP, up))
    fill(c, face, SKIN, blur=0.4)
    with clip(c, face):
        fill(c, rect(764, 562 - 9.0 * up, 86, 20), "#302d33", a=0.7, blur=4)   # the fringe's shadow over the eyes
        with xf(c, ty=-2.0 * up):
            taper(c, RIM_CHEEK, color="#a2a3a7", blur=0.4)
    with xf(c, ty=-9.0 * up):
        fill(c, FRINGE, "#131515", blur=0.4)
        for g, tone in GAPS:
            fill(c, g, tone, blur=0.5)
    with xf(c, ty=-4.0 * up):
        _eyes(c, up)
    with xf(c, ty=-9.0 * up):
        fill(c, LOCK_MID, "#131515", blur=0.4)
    with xf(c, ty=-5.0 * up):
        fill(c, ellipse(801.5, 614.5, 1.8, 1.3), "#29282a")
        fill(c, ellipse(813, 614.2, 1.7, 1.3), "#2f2e31")


# everything above the shoulder and collar line (body frame): the hair is drawn only here, so its lower end
# disappears behind the jacket however the head moves
ABOVE = path("600,380! 1010,380! 1010,720! 925,720! 916,676 909,670 897,662 883,655 871,650.5! 864,647 856,641 848,635 "
             "841,630! 785,631! 780,630 772,633 764,640 758,650! 750,650 738,651 727,656 713,663 705,670 700,680! "
             "690,720! 600,720!")


def figure(c, tail_l=0.0, tail_r=0.0, head_rot=0.0, arm_l=0.0, arm_r=0.0, fore_r=0.0, hem=0.0, head_dy=0.0, eyes=0.0,
           tails=None):
    """Same parameters as the first design (arm_l / arm_r: sleeve rotation about the shoulder in degrees, fore_r: extra
    bend of the right forearm, hem: sideways sway of the skirt hem in px, head_dy: head bob in px) plus eyes (0..1:
    head up / eyes open) and tails (the two keyed tail outlines; None = the 3762 tails with the old swing angles)."""
    with clip(c, ABOVE):
        with xf(c, ty=head_dy, rot=head_rot, about=PIV_HEAD):
            _hair_back(c)
    _legs(c)
    sk = skia.Matrix.MakeAll(1, hem / 185.0, -872 * hem / 185.0, 0, 1, 0, 0, 0, 1)
    with xf(c, m=sk):
        _skirt(c)
    _belt(c)
    _torso(c)
    # right arm (picture right): sleeve from the shoulder, forearm and hand from the elbow
    with xf(c, rot=arm_r, about=PIV_R):
        _sleeve_r(c)
        with xf(c, rot=fore_r, about=ELB_R):
            _hand_r(c)
            _forearm_r(c)
    # left arm (picture left, lit by the lamp)
    with xf(c, rot=arm_l, about=PIV_L):
        _sleeve_l(c)
    # head (rotates a little about the neck and bobs against the shoulders)
    with xf(c, ty=head_dy, rot=head_rot, about=PIV_HEAD):
        if tails is None:                       # the 3762 drawing with the old swing angles
            with xf(c, rot=tail_l, about=PIV_TL):
                _tail(c, TAIL_L_D[2], True)
            with xf(c, rot=tail_r, about=PIV_TR):
                _tail(c, TAIL_R_D[2], False)
        else:
            _tail(c, tails[0], True)
            _tail(c, tails[1], False)
        _face(c, eyes)


def draw_misa(c, f):
    dx, lean, sx, sy, dy = FIG(f)
    with xf(c, tx=dx, ty=dy, rot=lean, sx=sx, sy=sy, about=(800, 1250)):
        hr, tl, tr = HEAD(f)
        al, ar, fr, hem, hdy = BODY(f)
        figure(c, tail_l=tl, tail_r=tr, head_rot=hr, arm_l=al, arm_r=ar, fore_r=fr, hem=hem, head_dy=hdy,
               eyes=float(EYES(f)), tails=tail_specs(float(TAILP(f))))
