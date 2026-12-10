"""dn: a small 2D drawing + animation toolkit (Skia raster canvas) for the Death Note opening recreation.

Everything here is flat 2D: paths, fills, strokes, gradients, blurs, layers and 2D transforms.
Import `dn` before numpy/scipy in any script (it preloads a current C++ runtime for Skia on Windows).
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_LIB = os.path.join(ROOT, ".pylibs")
if sys.platform == "win32" and os.path.isdir(_LIB):
    import ctypes
    for _d in ("msvcp140.dll", "msvcp140_1.dll", "msvcp140_2.dll"):
        _p = os.path.join(_LIB, _d)
        if os.path.exists(_p):
            try:
                ctypes.WinDLL(_p)
            except OSError:
                pass
    if _LIB not in sys.path:
        sys.path.insert(0, _LIB)
import skia  # noqa: E402,F401

from .core import *  # noqa: E402,F401,F403
from .anim import *  # noqa: E402,F401,F403
from . import fx  # noqa: E402,F401
