"""Shot 9, second half (frames 560..697): a dispatcher only. shots/s09_rooftop_b1.py   frames 560..631   L from behind on his block, both blocks wide, the swing round to L shots/s09_rooftop_b2.py   frames 632..697   L walks toward the camera, bust, face, into his eye, fade to black Each defines draw(c, f, ctx) and optionally mblur(f) and post(rgb, f, ctx). A missing or broken module gives black shots/s09_rooftop.py calls draw_b / mblur_b / post_b for every frame f >= 559.5."""
import importlib
import sys

from dn import *

SPLIT = 630.5
_MODS = {}


def _mod(name):
    if name not in _MODS:
        try:
            _MODS[name] = importlib.import_module("shots." + name)
        except ModuleNotFoundError as e:
            if name not in str(e):
                print("%s failed to import: %r" % (name, e), file=sys.stderr)
            _MODS[name] = None
        except Exception as e:                                   # a half-saved module must not break the film
            print("%s failed to import: %r" % (name, e), file=sys.stderr)
            _MODS[name] = None
    return _MODS[name]


def _for(f):
    return _mod("s09_rooftop_b1" if f < SPLIT else "s09_rooftop_b2")


def draw_b(c, f, ctx):
    m = _for(f)
    if m is None:
        c.clear(0xFF000000)
        return
    m.draw(c, f, ctx)


def mblur_b(f):
    m = _for(f)
    return m.mblur(f) if m is not None and hasattr(m, "mblur") else None


def post_b(rgb, f, ctx):
    m = _for(f)
    return m.post(rgb, f, ctx) if m is not None and hasattr(m, "post") else None
