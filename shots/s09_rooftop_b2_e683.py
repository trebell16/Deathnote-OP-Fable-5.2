"""Shot 9, drawing 683 (one sharp frame between the both-eyes drawing 679 and the eye drawing 688). ROUND 3: 683 is shown as the 688 drawing under the push-in camera (the eye itself is the same drawing, smaller) PLUS the skin gaps between its locks, its blue bands, and at the far left the lid, the white and the lash line of the other eye (only x < 230 of it is in the picture). draw_683_over(c)      call after draw_688 under CAM688 on frame 683"""
from dn import *
import skia

from .s09_rooftop_b2_cel import P_, F_, T_, L_, cut

__all__ = ["draw_683_over"]

HAIR = "#0a0d17"
# the fringe mass: its right edge runs from the top (1129) down past the inner corner of the eye to the bottom (661)
MASS = "1129,-10! 1048,177 952,355 871,484 806,581 740,690! 620,760 470,900 330,1090! -10,1090! -10,-10!"
# skin seen between the locks (lavender grey, darker low)
GAPS = [("697,484! 688,560 676,640 660,720! 600,740! 630,640 668,548", "#5d6278"),
        ("150,820! 260,800 330,900 300,1090! 120,1090! 130,950", "#555a6c"),
        ("-10,690! 60,700 110,760 100,900 60,1090! -10,1090!", "#4f5464")]
SKIN_W = "200,180! 154,250 115,304 77,335 31,373 -10,404! -10,712! 60,706 140,700 146,640 138,581! 158,481 173,404 192,304 208,173!"
LIDSH = "-10,450! 40,440 92,470 100,520 70,560 54,581! 46,550 23,519 -10,511!"
WHITE_L = "-10,511! 23,519 46,550 54,581 38,627 -10,650!"
LASH_L = ["46,342,1 90,350,3 138,373,1", "-10,404,1 60,420,3 119,442,1", "-10,508,2 23,516,3.5 47,548,3.5 56,581,2"]
TIPS = ["192,511! 146,565 135,592! 173,611 146,642! 200,650 230,560"]
RING_L = "-10,827,20 60,812,26 138,773,10"
# blue bands (closed shapes) and strands
BANDS = [("903,-10! 1100,-10! 1030,180 940,350 860,480 790,600 740,740! 760,600 800,470 850,330 880,180", "#17468c"),
         ("323,-10! 532,-10! 440,160 330,330 230,480 150,640! 120,600 200,440 280,270 320,120", "#103a7e"),
         ("-10,-10! 190,-10! 100,120 -10,200!", "#17468c"),
         ("600,-10! 740,-10! 640,170 540,330 460,470 400,600! 410,480 470,330 540,170", "#0f3474")]
STRANDS = [("1040,20,1 960,200,7 870,380,6 800,520,1", "#3f6cb4"), ("1000,-10,1 930,150,5 850,320,1", "#4672b8"),
           ("470,0,1 400,150,6 300,320,5 210,480,1", "#3f6cb4"), ("690,10,1 600,180,5 510,340,1", "#2f5ca0"),
           ("120,10,1 60,90,5 0,160,1", "#5a82c0")]
PART = ["820,-10,4 760,160,16 690,330,14 620,500,4", "250,-10,3 210,150,12 150,300,10 80,430,3"]


def draw_683_over(c):
    F_(c, MASS, HAIR)
    with cut(c, MASS):
        for spec, colr in BANDS:
            F_(c, spec, colr, blur=1.2)
        L_(c, PART, HAIR, blur=1.5)
        for spec, colr in STRANDS:
            T_(c, spec, colr, blur=1.0)
        for spec, colr in GAPS:
            F_(c, spec, colr, blur=0.8)
        c.drawPath(P_(SKIN_W), paint(shader=lin((100, 200), (60, 700), ["#8c90ae", "#7c809a", "#545562"]), blur=0.8))
        with cut(c, SKIN_W):
            F_(c, LIDSH, "#4a5068", blur=5.0)
            F_(c, WHITE_L, "#cdd6e3", blur=0.8)
            for s_ in TIPS:
                F_(c, s_, HAIR, blur=0.6)
        T_(c, RING_L, "#333550", blur=3.0)
        L_(c, LASH_L, "#1a1c30", blur=0.4)
