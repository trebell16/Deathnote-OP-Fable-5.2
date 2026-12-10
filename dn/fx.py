"""Finishing effects. Two kinds:
  * canvas effects, called inside draw(c, f, ctx): vignette, grain, flash, rays
  * pixel effects for a shot's optional post(rgb, f, ctx): bloom, dir_blur, zoom_blur, tint
All flat 2D image operations."""
import math

import numpy as np
import skia
from scipy import ndimage as ndi

from . import core
from .anim import rng_for

__all__ = ["vignette", "grain", "flash", "rays", "bloom", "dir_blur", "zoom_blur", "soften", "levels"]


# ----------------------------------------------------------------------------- canvas effects
def vignette(c, strength=0.5, color="#000", inner=0.45, outer=1.05, center=(960, 540)):
    """Darken (or tint) towards the frame corners."""
    r = math.hypot(960, 540)
    sh = skia.GradientShader.MakeRadial(skia.Point(*center), r * outer,
                                        [core.col(color, 0.0), core.col(color, 0.0), core.col(color, strength)],
                                        [0.0, inner / outer, 1.0])
    c.drawPaint(core.paint(shader=sh))


def grain(c, ctx, f, amount=0.06, size=1.0):
    """Film grain that changes every frame. amount ~0.03 (subtle) .. 0.12 (strong)."""
    tile = core.grain_image(480, 270, seed=int(f) % 17, sigma=1.0)
    p = skia.Paint()
    p.setAlphaf(min(1.0, amount * 4))
    p.setBlendMode(skia.BlendMode.kOverlay)
    rg = rng_for("grain", int(f))
    ox, oy = rg.randint(0, 200), rg.randint(0, 200)
    s = 1.0 / max(ctx.scale, 1e-6) * size
    c.save()
    c.scale(s, s)
    sh = tile.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear))
    p.setShader(sh)
    c.translate(-ox, -oy)
    c.drawPaint(p)
    c.restore()


def flash(c, a, color="#fff", blend=None):
    """Cover the frame with a colour at opacity a (white flash, fade to black, tint...)."""
    if a > 0.001:
        c.drawPaint(core.paint(color, a=min(1.0, a), blend=blend))


def rays(c, origin, n=24, length=1600, width=0.04, color="#fff", a=0.25, seed="rays", spread=(0.0, 360.0), blur=6.0,
         blend="screen", rot=0.0):
    """Soft light rays fanning out of `origin`. width = angular half-width in radians (randomised)."""
    rg = rng_for(seed)
    ox, oy = origin
    with core.layer(c, blend=blend, blur=blur):
        for i in range(n):
            ang = math.radians(rg.uniform(*spread) + rot)
            w = width * rg.uniform(0.4, 1.6)
            L = length * rg.uniform(0.6, 1.0)
            p = skia.Path()
            p.moveTo(ox, oy)
            p.lineTo(ox + math.cos(ang - w) * L, oy + math.sin(ang - w) * L)
            p.lineTo(ox + math.cos(ang + w) * L, oy + math.sin(ang + w) * L)
            p.close()
            sh = skia.GradientShader.MakeRadial(skia.Point(ox, oy), L, [core.col(color, a * rg.uniform(0.5, 1.0)), core.col(color, 0.0)])
            c.drawPath(p, core.paint(shader=sh))


# ----------------------------------------------------------------------------- pixel effects (post)
def bloom(rgb, ctx, threshold=200, sigma=18.0, strength=0.6):
    """Glow around bright areas. sigma in canvas pixels."""
    a = rgb.astype(np.float32)
    hi = np.clip(a - threshold, 0, None) * (255.0 / max(1.0, 255.0 - threshold))
    g = ndi.gaussian_filter(hi, (sigma * ctx.scale, sigma * ctx.scale, 0))
    return np.clip(a + g * strength, 0, 255).astype(np.uint8)


def soften(rgb, ctx, sigma=1.0, mix=1.0):
    """Slight overall blur (sigma in canvas pixels)."""
    a = rgb.astype(np.float32)
    g = ndi.gaussian_filter(a, (sigma * ctx.scale, sigma * ctx.scale, 0))
    return np.clip(a + (g - a) * mix, 0, 255).astype(np.uint8)


def dir_blur(rgb, ctx, dx, dy, n=12):
    """Straight motion blur along (dx, dy) canvas pixels (total streak length)."""
    a = rgb.astype(np.float32)
    acc = np.zeros_like(a)
    for i in range(n):
        t = (i / (n - 1.0) - 0.5) if n > 1 else 0.0
        acc += ndi.shift(a, (dy * t * ctx.scale, dx * t * ctx.scale, 0), order=1, mode="nearest")
    return np.clip(acc / n, 0, 255).astype(np.uint8)


def zoom_blur(rgb, ctx, center=(960, 540), amount=0.08, n=12):
    """Radial (zoom) blur about `center` (canvas pixels). amount = fractional scale spread."""
    a = rgb.astype(np.float32)
    h, w = a.shape[:2]
    cx, cy = center[0] * ctx.scale, center[1] * ctx.scale
    acc = np.zeros_like(a)
    for i in range(n):
        s = 1.0 + amount * ((i / (n - 1.0) - 0.5) if n > 1 else 0.0)
        M = np.array([[1 / s, 0, 0], [0, 1 / s, 0], [0, 0, 1]])
        off = np.array([cy - cy / s, cx - cx / s, 0])
        acc += ndi.affine_transform(a, M, offset=off, order=1, mode="nearest")
    return np.clip(acc / n, 0, 255).astype(np.uint8)


def levels(rgb, black=0.0, white=255.0, gamma=1.0):
    a = (rgb.astype(np.float32) - black) / max(1e-6, (white - black))
    a = np.clip(a, 0, 1) ** (1.0 / gamma)
    return (a * 255.0 + 0.5).astype(np.uint8)
