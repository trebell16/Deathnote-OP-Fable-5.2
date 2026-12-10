"""Shot 7 (frames 255..326): Light stands facing us, head tilted back, tinted red, in front of a dark-red winged shape under the black shadow of Ryuk (arms raised); pale stone floor in perspective fading to black. ONE still"""
from dn import *
import skia

from .s07_wings_dark import draw_dark, draw_feathers
from .s07_wings_floor import draw_floor
from .s07_wings_fig import draw_figure


# (frame, tx, ty): where the key picture sits on each frame
SHAKE = [
    (255, -1.85, 4.50), (256, -1.90, 4.45), (257, -2.15, 4.30), (258, -2.85, 4.45), (259, -3.35, 4.60), (260, -4.40, 4.95),
    (261, -4.70, 5.10), (262, -5.40, 5.35), (263, -5.45, 5.20), (264, -5.15, 4.95), (265, -4.55, 4.45), (266, -4.35, 4.25),
    (267, -3.90, 3.95), (268, -3.20, 3.50), (269, -2.75, 3.15), (270, -1.90, 2.60), (271, -1.55, 3.00), (272, -0.80, 4.15),
    (273, -0.15, 5.10), (274, 0.15, 5.70), (275, 0.80, 6.85), (276, 0.55, 6.95), (277, 0.00, 7.30), (278, -1.15, 7.10),
    (279, -2.00, 6.70), (280, -3.70, 6.00), (281, -4.05, 5.70), (282, -4.75, 5.10), (283, -4.95, 4.85), (284, -4.70, 4.85),
    (285, -4.35, 4.85), (286, -3.80, 4.65), (287, -2.75, 4.15), (288, -1.90, 3.45), (289, -1.55, 2.90), (290, -0.85, 2.10),
    (291, -0.75, 1.90), (292, -0.55, 1.30), (293, -0.20, 0.35), (294, 0.00, 0.00), (295, 0.45, -0.90), (296, 0.45, -1.05),
    (297, 0.50, -1.45), (298, 0.50, -1.95), (299, 0.45, -2.20), (300, 0.45, -2.75), (301, 0.10, -2.50), (302, -0.50, -2.00),
    (303, -1.25, -1.25), (304, -1.60, -0.60), (305, -2.25, -0.10), (306, -1.85, 0.25), (307, -0.95, 2.00), (308, -0.65, 2.45),
    (309, -0.70, 2.45), (310, -0.80, 2.40), (311, -1.30, 2.10), (312, -2.15, 0.70), (313, -1.90, 0.45), (314, -1.15, 0.50),
    (315, 0.30, 0.70), (316, 0.95, 0.90), (317, 2.40, 1.55), (318, 3.45, 1.95), (319, 3.70, 2.05), (320, 4.40, 2.30),
    (321, 4.15, 2.40), (322, 3.60, 2.65), (323, 3.15, 2.90), (324, 3.00, 3.00), (325, 2.75, 3.15), (326, 2.75, 3.15),
]
CAM = Cam([(f, 1.0, 0.0, tx, ty) for f, tx, ty in SHAKE], smooth=False)

MARGIN = 12             # the art is drawn this much beyond the frame so the shake never shows an edge


def _art(cv):
    cv.translate(MARGIN, MARGIN)
    draw_floor(cv)
    draw_dark(cv)
    draw_figure(cv)
    draw_feathers(cv)


def draw(c, f, ctx):
    c.drawPaint(paint("#0a0c0a"))
    img, ppa = ctx.cache("s07_wings_art", 1920 + 2 * MARGIN, 1080 + 2 * MARGIN, _art, res=1.0)
    with xf(c, m=CAM.matrix(f)):
        draw_image(c, img, -MARGIN, -MARGIN, 1920 + 2 * MARGIN, 1080 + 2 * MARGIN)
