"""Frame renderer: timeline -> shot modules -> RGB frames -> PNG / MP4.

    python -m dn.render frame F [--scale 1] [--out x.png]
    python -m dn.render range F0 F1 [--scale 0.4444] [--out x.mp4] [--jobs 4]     (F1 exclusive)
    python -m dn.render sheet F0 F1 [--step 5] [--cols 6] [--w 320] [--out x.jpg]
    add --shot NAME to draw one shot module directly, ignoring the timeline.
"""
import argparse
import importlib
import os
import subprocess
import sys
import time
import traceback

import dn  # noqa: F401  (must come before numpy)
import numpy as np
import skia

from dn import core, timeline

from .ffpath import FFMPEG as FF  # noqa: E402
SCRATCH = os.environ.get("DN_SCRATCH", os.path.join(dn.ROOT, "out", "tmp"))

_mods = {}
_ctx = {}


def shot_module(name):
    if name not in _mods:
        if dn.ROOT not in sys.path:
            sys.path.insert(0, dn.ROOT)
        _mods[name] = importlib.import_module("shots." + name)
    return _mods[name]


def get_ctx(scale):
    if scale not in _ctx:
        _ctx[scale] = core.Ctx(scale)
    return _ctx[scale]


def _placeholder(c, F, name):
    c.clear(skia.Color(24, 24, 28))
    p = skia.Paint(AntiAlias=True, Color=skia.Color(90, 90, 100))
    font = skia.Font(skia.Typeface("Consolas"), 48)
    c.drawString("%s  f%d" % (name or "(no shot)", F), 60, 120, font, p)


def _draw_once(mod, name, F, ctx):
    surf = core.new_surface(ctx.w, ctx.h)
    c = surf.getCanvas()
    c.clear(skia.ColorBLACK)
    c.save()
    c.scale(ctx.w / float(core.W), ctx.h / float(core.H))
    if mod is None:
        _placeholder(c, F, name)
    else:
        mod.draw(c, F, ctx)
    c.restore()
    return core.to_np(surf)


def render_shot(name, F, ctx):
    """One shot's picture for frame F (see _render_shot1 for the hooks), with the optional hook
      tsmear(F) -> True: the frame is a 25 / 50 / 25 blend of the pictures of F - 1, F and F + 1.
    Emulates 24-to-60 fps step transitions by spreading frame jumps over three frames in 25 / 50 / 25 shares.
    Held pictures are not changed by the blend; neighbours never cross the shot's own frame range."""
    mod = None
    try:
        if not os.environ.get("DN_PLACEHOLDER"):
            mod = shot_module(name)
    except ModuleNotFoundError:
        mod = None
    if mod is None or not hasattr(mod, "tsmear") or F != int(F) or not mod.tsmear(F):
        return _render_shot1(name, F, ctx)
    try:
        s0, e0 = timeline.shot_range(name)
    except KeyError:
        s0, e0 = F, F + 1
    acc = np.zeros((ctx.h, ctx.w, 4), np.float32)
    for df, wgt in ((-1, 0.25), (0, 0.5), (1, 0.25)):
        fn = min(max(F + df, s0), max(e0 - 1, F))
        acc += _render_shot1(name, fn, ctx).astype(np.float32) * wgt
    return np.clip(acc + 0.5, 0, 255).astype(np.uint8)


def _render_shot1(name, F, ctx):
    """One shot's picture for frame F -> RGBA uint8 array (premultiplied, opaque).

    Optional hooks in a shot module:
      mblur(F) -> (n, shutter): draw n sub-frames spread over `shutter` frames around F and average
                  them (motion blur for whip pans); draw() then receives fractional frame numbers.
      post(rgb, F, ctx) -> rgb: pixel effects on the finished picture (see dn.fx)."""
    mod = None
    try:
        if not os.environ.get("DN_PLACEHOLDER"):
            mod = shot_module(name)
    except ModuleNotFoundError as e:
        if "shots." + name not in str(e) and name not in str(e):
            raise
    n, shutter = 1, 1.0
    if mod is not None and hasattr(mod, "mblur"):
        r = mod.mblur(F)
        if r:
            n, shutter = int(r[0]), float(r[1])
    if n <= 1:
        a = _draw_once(mod, name, F, ctx)
    else:
        acc = np.zeros((ctx.h, ctx.w, 4), np.float32)
        for i in range(n):
            fs = F + ((i + 0.5) / n - 0.5) * shutter
            acc += _draw_once(mod, name, fs, ctx)
        a = np.clip(acc / n + 0.5, 0, 255).astype(np.uint8)
    if mod is not None and hasattr(mod, "post"):
        out = mod.post(a[:, :, :3].copy(), F, ctx)
        if out is not None:
            a = np.dstack([out, np.full(out.shape[:2], 255, np.uint8)])
    return a


def render_frame(F, scale=1.0, shot=None):
    """Final picture for frame F -> RGB uint8 array (h, w, 3)."""
    ctx = get_ctx(scale)
    if shot:
        return render_shot(shot, F, ctx)[:, :, :3]
    act = timeline.active(F)
    if not act:
        return np.zeros((ctx.h, ctx.w, 3), np.uint8)
    if len(act) == 1:
        return render_shot(act[0][0], F, ctx)[:, :, :3]
    acc = np.zeros((ctx.h, ctx.w, 3), np.float32)
    for name, wgt in act:
        acc += render_shot(name, F, ctx)[:, :, :3].astype(np.float32) * wgt
    return np.clip(acc + 0.5, 0, 255).astype(np.uint8)


def _work(args):
    F, scale, shot = args
    try:
        return F, render_frame(F, scale, shot).tobytes(), None
    except Exception:
        return F, None, traceback.format_exc()


def encoder(out, w, h, crf=16, preset="medium", fps=60):
    cmd = [FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (w, h), "-r", str(fps),
           "-i", "-", "-vf", "scale=in_range=pc:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int",
           "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
           "-movflags", "+faststart", out]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)


def render_range(F0, F1, scale, out, jobs=4, shot=None, crf=16, preset="medium", quiet=False, max_seconds=None):
    """Render frames F0..F1-1 to an MP4. Returns the number of frames written."""
    ctx = get_ctx(scale)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    enc = encoder(out, ctx.w, ctx.h, crf, preset)
    t0 = time.time()
    n = 0
    tasks = [(F, scale, shot) for F in range(F0, F1)]
    try:
        if jobs <= 1:
            it = map(_work, tasks)
            pool = None
        else:
            import multiprocessing as mp
            pool = mp.Pool(jobs)
            it = pool.imap(_work, tasks, chunksize=4)
        for F, buf, err in it:
            if err:
                raise RuntimeError("frame %d failed:\n%s" % (F, err))
            enc.stdin.write(buf)
            n += 1
            if not quiet and n % 60 == 0:
                el = time.time() - t0
                print("  %d/%d frames  %.1f fps" % (n, len(tasks), n / el), flush=True)
            if max_seconds and time.time() - t0 > max_seconds:
                print("  stopped at the time limit after frame", F, flush=True)
                break
    finally:
        if jobs > 1 and pool is not None:
            pool.terminate()
        enc.stdin.close()
        enc.wait()
    if not quiet:
        print("wrote %s  (%d frames, %.1fs)" % (out, n, time.time() - t0))
    return n


def label(img, text):
    from PIL import ImageDraw, ImageFont
    d = ImageDraw.Draw(img)
    try:
        f = ImageFont.truetype("consolab.ttf", 15)
    except Exception:
        f = ImageFont.load_default()
    tw = d.textlength(text, font=f)
    d.rectangle([0, 0, tw + 8, 20], fill=(0, 0, 0))
    d.text((4, 2), text, fill=(0, 255, 120), font=f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["frame", "range", "sheet"])
    ap.add_argument("a", type=int)
    ap.add_argument("b", type=int, nargs="?")
    ap.add_argument("--scale", type=float, default=None)
    ap.add_argument("--out")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--shot")
    ap.add_argument("--step", type=int, default=5)
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--w", type=int, default=320)
    ap.add_argument("--crf", type=int, default=16)
    ap.add_argument("--preset", default="medium")
    args = ap.parse_args()
    os.makedirs(SCRATCH, exist_ok=True)
    from PIL import Image
    if args.cmd == "frame":
        sc = args.scale or 1.0
        a = render_frame(args.a, sc, args.shot)
        out = args.out or os.path.join(SCRATCH, "my_%d.png" % args.a)
        Image.fromarray(a).save(out)
        print(out)
    elif args.cmd == "range":
        sc = args.scale or (854 / 1920.0)
        out = args.out or os.path.join(SCRATCH, "range_%d_%d.mp4" % (args.a, args.b))
        render_range(args.a, args.b, sc, out, args.jobs, args.shot, args.crf, args.preset)
    elif args.cmd == "sheet":
        sc = args.w / 1920.0
        idx = list(range(args.a, args.b, args.step))
        frs = [render_frame(F, sc, args.shot) for F in idx]
        h, w = frs[0].shape[:2]
        rows = (len(frs) + args.cols - 1) // args.cols
        S = Image.new("RGB", (args.cols * w, rows * h), (30, 30, 30))
        for i, (F, fr) in enumerate(zip(idx, frs)):
            im = Image.fromarray(fr)
            label(im, str(F))
            S.paste(im, ((i % args.cols) * w, (i // args.cols) * h))
        out = args.out or os.path.join(SCRATCH, "mysheet_%d_%d_%d.jpg" % (args.a, args.b, args.step))
        S.save(out, quality=92)
        print(out)


if __name__ == "__main__":
    main()
