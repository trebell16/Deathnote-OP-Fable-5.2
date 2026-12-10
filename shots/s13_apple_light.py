"""The parts live in s13_apple_coat.py and s13_apple_head.py."""
from dn import *

from .s13_apple_coat import draw_coat, draw_collar, draw_hand_apple
from .s13_apple_head import draw_neck, draw_head


def draw_body(c):
    """everything but the head (static drawing; cached by the shot)"""
    draw_coat(c)
    draw_neck(c)
    draw_collar(c)
    draw_hand_apple(c)


def draw_light(c, red=False, w=1.0):
    draw_coat(c)
    draw_neck(c)
    draw_collar(c)
    draw_head(c, red, w)
    draw_hand_apple(c)
