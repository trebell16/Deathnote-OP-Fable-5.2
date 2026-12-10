"""Shot 1, the skin under the eye: forehead and near brow, seen through the gaps between the hair strands. Used by s01_eye.py. The face is upside down, so the brow lies BELOW the eye on screen: a dark band running from about (447,618) down to the right, under the hair. When the eye snaps open the brow moves (outer half ~11 px down on screen, inner end ~4 px up), so the bright wedges of skin between the static hair strands change shape: their edges made by hair stay put, their edges made by the brow travel. Pose E (frame 110) continues the same move: weight 1.22. over frames 92..109."""
from dn import *

# how far each pose has moved from the closed drawing (0) to the open one (1)
UE_W = {"Z": 0.0, "A": 0.65, "B": 0.83, "C": 0.90, "D": 1.0, "E": 1.22}

USK_R = ("490,642! 492,625! 501,570! 530,588! 562,608! 611,632! 655,644! 672,646! 647,656! 622,665! 598,675! 590,684! 532,663! 508,651!",
         "486,650! 491,628! 501,570! 530,588! 562,608! 611,632! 655,644! 672,646! 645,664! 620,671! 595,680! 572,687! 540,674! 502,657.5!")
# the same skin left of the spike (a column between the hair strands); only its bottom edge (the brow) moves
USK_L = ("449,402! 458,402! 474,442! 505,502! 487,560! 482,596! 470,629! 450,620! 448,520!",
         "449,402! 458,402! 474,442! 505,502! 482,560! 480,596! 469,636! 446,625! 448,520!")
# small bright blob and the triangle: skin below the brow, above the hair mass
BLOB = ("434,660! 440,651! 452,660! 449,677! 435,677!",
        "435,661! 441,652! 449,668! 445,677! 435,676!")
TRI = ("478,673! 503,685! 529,698! 500,707! 476,708! 469,703!",
       "475,682! 495,692! 514,702! 495,707! 476,708! 469,703!")
# pale wedge between the two ribbons further down, and the small leaf right of it
W2 = ("583,752! 596,741 610,731 626,732 643,736 660,741! 645,747 620,750 600,752",
      "584,752! 596,743 607,737 620,737 635,741 650,746! 632,750 612,752 598,753")
LEAF = ("660,704! 672,700 690,703 710,712! 700,720 678,715",
        "651,713! 667,704 690,708 708,713! 700,725 677,721")
# grey prong right of the eye's outer corner, pointing left (it grows out of the lock G0 in s01_eye_hair.py): a thin
# spike with its tip at (815,588) while the eye is closed; when open it is shorter and broader, tip at (839,577)
P3 = ("815,588! 840,584 860,581 888,576! 890,592! 862,591 840,590",
      "839,577! 855,570 872,565 888,561! 890,585! 872,583 855,580")


def draw_under(c, w):
    """skin under the eye for pose weight w (0 closed .. 1 open, 1.22 = final pose)"""
    fill(c, poly(tween(USK_L[0], USK_L[1], w)), shader=lin((470, 440), (470, 625), ["#7c7779", "#767173", "#716c6e"]))
    fill(c, poly(tween(USK_R[0], USK_R[1], w)), shader=lin((495, 650), (650, 640), ["#787173", "#7b7375", "#807a78"]))
    fill(c, poly(tween(BLOB[0], BLOB[1], w)), "#665f61", blur=0.8)
    fill(c, poly(tween(TRI[0], TRI[1], w)), "#6f6d6e", blur=0.6)
    fill(c, path(tween(W2[0], W2[1], w)), "#797473", blur=0.7)
    fill(c, path(tween(LEAF[0], LEAF[1], w)), "#787374", blur=0.9)
    fill(c, path(tween(P3[0], P3[1], min(w, 1.0))), "#8d878a", blur=0.7)
