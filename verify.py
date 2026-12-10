"""Independent verification script for DeathNoteOP.

Audits the codebase and runs a live pure-code render piped directly into ffmpeg
to verify that the animation is generated purely from Python code (Skia + NumPy + SciPy)
with no image, video, or pre-baked frame assets.

Usage:
    python verify.py                                    # audit + 10-frame cross-film render + ffmpeg check
    python verify.py --all-shots                        # audit + render 1 frame from all 39 shots & 3 dissolves
    python verify.py --clip 114 142                     # audit + compile continuous 60fps clip via ffmpeg
    python verify.py --compare path/to/recreation.mp4   # compare freshly rendered frames against an existing MP4
"""
import argparse
import ast
import os
import shutil
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

# Must import dn before numpy/scipy (preloads MSVC runtime for skia on Windows if .pylibs is present)
import dn  # noqa: E402
import numpy as np  # noqa: E402
import scipy.ndimage as ndi  # noqa: E402
import skia  # noqa: E402

from dn import render, timeline  # noqa: E402
from dn.ffpath import FFMPEG, FFPROBE  # noqa: E402

ALLOWED_STDLIB = {
    "argparse", "cmath", "contextlib", "ctypes", "glob", "hashlib", "importlib",
    "json", "math", "multiprocessing", "os", "shutil", "subprocess", "sys",
    "time", "traceback",
}
ALLOWED_THIRDPARTY = {"skia", "numpy", "PIL", "scipy"}
ALLOWED_LOCAL = {"dn", "shots"}

FORBIDDEN_SHOT_IMPORTS = {
    "subprocess", "ctypes", "urllib", "requests", "http", "socket", "cv2",
    "io", "pathlib", "shutil", "glob",
}
FORBIDDEN_CALL_SUBSTRS = (
    "open", "MakeFromEncoded", "MakeFromFileName", "MakeFromData",
    "np.load", "numpy.load", "fromfile", "loadtxt", "genfromtxt",
    "imread", "VideoCapture", "eval", "exec", "compile", "__import__",
    "os.system", "os.popen", "urllib",
)

DEFAULT_FRAMES = [85, 134, 200, 500, 740, 1200, 1951, 2129, 3152, 4400]


def _check_ffmpeg():
    ff_ok = os.path.isfile(FFMPEG) or shutil.which(FFMPEG) is not None
    fp_ok = os.path.isfile(FFPROBE) or shutil.which(FFPROBE) is not None
    if not ff_ok or not fp_ok:
        raise SystemExit(
            f"ffmpeg/ffprobe not found (FFMPEG={FFMPEG!r}, FFPROBE={FFPROBE!r}). "
            "Install ffmpeg on PATH or set DN_FFMPEG."
        )


def audit_code():
    """Verify no hidden binary/media assets and no forbidden imports or file reads in engine/shots."""
    issues = []
    non_py = []
    py_files = []

    for sub in ("dn", "shots"):
        base = os.path.join(ROOT, sub)
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d != "__pycache__"]
            for fn in sorted(filenames):
                full = os.path.join(dirpath, fn)
                rel = os.path.relpath(full, ROOT)
                if not fn.endswith(".py"):
                    non_py.append(rel)
                else:
                    py_files.append((sub, rel, full))

    make_film = os.path.join(ROOT, "make_film.py")
    if os.path.isfile(make_film):
        py_files.append(("root", "make_film.py", make_film))

    if non_py:
        issues.append(f"Unexpected non-.py files in dn/ or shots/: {non_py}")

    total_lines = 0
    seen_imports = set()

    for area, rel, full in py_files:
        with open(full, encoding="utf-8") as fh:
            src = fh.read()
        total_lines += src.count("\n") + 1
        tree = ast.parse(src, filename=rel)

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    top = alias.name.split(".")[0]
                    seen_imports.add(top)
                    if top not in (ALLOWED_STDLIB | ALLOWED_THIRDPARTY | ALLOWED_LOCAL):
                        issues.append(f"{rel}:{node.lineno}: disallowed import '{alias.name}'")
                    if area == "shots" and top in FORBIDDEN_SHOT_IMPORTS:
                        issues.append(f"{rel}:{node.lineno}: forbidden import in shot '{alias.name}'")
            elif isinstance(node, ast.ImportFrom):
                if node.level == 0 and node.module:
                    top = node.module.split(".")[0]
                    seen_imports.add(top)
                    if top not in (ALLOWED_STDLIB | ALLOWED_THIRDPARTY | ALLOWED_LOCAL):
                        issues.append(f"{rel}:{node.lineno}: disallowed from-import '{node.module}'")
                    if area == "shots" and top in FORBIDDEN_SHOT_IMPORTS:
                        issues.append(f"{rel}:{node.lineno}: forbidden from-import in shot '{node.module}'")
            elif isinstance(node, ast.Call):
                fn = ast.unparse(node.func)
                # Engine draw/core/anim/fx/timeline + all shots must never open files, load data, or run commands
                if area == "shots" or (area == "dn" and os.path.basename(full) != "render.py"):
                    for bad in FORBIDDEN_CALL_SUBSTRS:
                        if fn == bad or fn.endswith("." + bad) or bad in fn:
                            # Allow harmless method names like _open_edge or draw_mouth_open
                            if bad == "open" and fn != "open" and not fn.endswith(".open"):
                                continue
                            issues.append(f"{rel}:{node.lineno}: forbidden call '{fn}'")
                    if "subprocess" in fn:
                        issues.append(f"{rel}:{node.lineno}: forbidden subprocess call '{fn}'")

    # Verify timeline completeness (0 .. NFRAMES-1) and shot file presence
    missing_shots = [
        name for name, _, _ in timeline.SHOTS
        if not os.path.isfile(os.path.join(ROOT, "shots", name + ".py"))
    ]
    if missing_shots:
        issues.append(f"Missing shot files from timeline: {missing_shots}")

    uncovered = []
    for f in range(timeline.NFRAMES):
        act = timeline.active(f)
        if not act or abs(sum(w for _, w in act) - 1.0) > 1e-6:
            uncovered.append(f)
    if uncovered:
        issues.append(f"Timeline coverage gaps/weight errors on {len(uncovered)} frame(s): {uncovered[:5]}")

    shot_files = sum(1 for a, _, _ in py_files if a == "shots")
    print("=== Static Code & Asset Audit ===")
    print(f"  Python files scanned : {len(py_files)} ({shot_files} in shots/, {total_lines:,} lines)")
    print(f"  Non-.py assets       : {len(non_py)}")
    print(f"  External imports     : {sorted(seen_imports & ALLOWED_THIRDPARTY)}")
    print(f"  Timeline frames      : {timeline.NFRAMES} frames across {len(timeline.SHOTS)} shots, {len(timeline.DISSOLVES)} dissolves")

    if issues:
        for msg in issues:
            print(f"  FAIL: {msg}")
        raise SystemExit("Audit failed with %d issue(s)." % len(issues))
    print("  Result               : PASS (pure code only; zero media/data assets)")


def _probe_video(path):
    out = subprocess.run(
        [
            FFPROBE, "-v", "error", "-select_streams", "v:0", "-count_frames",
            "-show_entries", "stream=codec_name,width,height,nb_read_frames,r_frame_rate",
            "-of", "default=noprint_wrappers=1:nokey=0", path,
        ],
        stdout=subprocess.PIPE, text=True, check=True,
    ).stdout.strip()
    return dict(line.split("=", 1) for line in out.splitlines() if "=" in line)


def _ssim_y(a_rgb, b_rgb):
    a = (0.2126 * a_rgb[..., 0] + 0.7152 * a_rgb[..., 1] + 0.0722 * a_rgb[..., 2]).astype(np.float64)
    b = (0.2126 * b_rgb[..., 0] + 0.7152 * b_rgb[..., 1] + 0.0722 * b_rgb[..., 2]).astype(np.float64)
    c1 = (0.01 * 255.0) ** 2
    c2 = (0.03 * 255.0) ** 2
    mu1 = ndi.gaussian_filter(a, 1.5)
    mu2 = ndi.gaussian_filter(b, 1.5)
    mu1_sq, mu2_sq, mu1_mu2 = mu1 * mu1, mu2 * mu2, mu1 * mu2
    s1_sq = ndi.gaussian_filter(a * a, 1.5) - mu1_sq
    s2_sq = ndi.gaussian_filter(b * b, 1.5) - mu2_sq
    s12 = ndi.gaussian_filter(a * b, 1.5) - mu1_mu2
    num = (2.0 * mu1_mu2 + c1) * (2.0 * s12 + c2)
    den = (mu1_sq + mu2_sq + c1) * (s1_sq + s2_sq + c2)
    return float(np.mean(num / den))


def verify_render(frames, scale, out_mp4, fps=60):
    """Render frames directly from code into raw RGB24 arrays and pipe to ffmpeg."""
    ctx = render.get_ctx(scale)
    os.makedirs(os.path.dirname(os.path.abspath(out_mp4)), exist_ok=True)
    print(f"\n=== Live Pure-Code Render -> FFmpeg ({ctx.w}x{ctx.h}, {len(frames)} frame(s)) ===")
    enc = render.encoder(out_mp4, ctx.w, ctx.h, crf=16, preset="veryfast", fps=fps)
    t0 = time.time()
    try:
        for i, f in enumerate(frames):
            tf = time.time()
            rgb = render.render_frame(f, scale)
            assert rgb.shape == (ctx.h, ctx.w, 3) and rgb.dtype == np.uint8
            # Frames >= 55 should have visible non-black content (0..54 is the opening black fade-in)
            if f >= 55 and rgb.max() == 0:
                raise RuntimeError(f"Frame {f} rendered completely black unexpectedly")
            enc.stdin.write(rgb.tobytes())
            dt = time.time() - tf
            names = "+".join(n for n, _ in timeline.active(f))
            print(f"  [{i + 1:2d}/{len(frames)}] frame {f:4d} ({names}) -> {dt:.2f}s (mean={rgb.mean():.1f})",
                  flush=True)
    finally:
        enc.stdin.close()
        rc = enc.wait()
        if rc != 0:
            raise SystemExit(f"ffmpeg exited with status {rc}")

    info = _probe_video(out_mp4)
    got_n = int(info.get("nb_read_frames", -1))
    print(f"  Compiled MP4 : {out_mp4}")
    print(f"  FFprobe      : {info.get('codec_name')} {info.get('width')}x{info.get('height')} "
          f"{got_n} frames @ {info.get('r_frame_rate')} fps ({time.time() - t0:.1f}s)")
    if got_n != len(frames):
        raise SystemExit(f"Expected {len(frames)} encoded frames, got {got_n}")


def verify_compare(video_path, frames):
    """Decode frames from an existing compiled MP4 and compare against live code renders."""
    if not os.path.isfile(video_path):
        raise SystemExit(f"Comparison video not found: {video_path}")
    info = _probe_video(video_path)
    vw, vh = int(info["width"]), int(info["height"])
    scale = vh / 1080.0
    ctx = render.get_ctx(scale)
    if (ctx.w, ctx.h) != (vw, vh):
        raise SystemExit(f"Video size {vw}x{vh} does not match render context {ctx.w}x{ctx.h}")

    print(f"\n=== Comparing Pure-Code Render vs {video_path} ({vw}x{vh}) ===")
    sel = "+".join(f"eq(n\\,{f})" for f in sorted(frames))
    cmd = [
        FFMPEG, "-v", "error", "-i", video_path,
        "-vf", f"select='{sel}'", "-fps_mode", "passthrough",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
    ]
    raw = subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout
    decoded = np.frombuffer(raw, np.uint8).reshape(-1, vh, vw, 3)
    if len(decoded) != len(frames):
        raise SystemExit(f"Decoded {len(decoded)} frames from {video_path}, expected {len(frames)}")

    mads, ssims, psnrs = [], [], []
    for f, vid_rgb in zip(sorted(frames), decoded):
        code_rgb = render.render_frame(f, scale)
        diff = np.abs(code_rgb.astype(np.float32) - vid_rgb.astype(np.float32))
        mad = float(diff.mean())
        mse = float((diff ** 2).mean())
        psnr = 99.0 if mse < 1e-9 else 10.0 * np.log10((255.0 ** 2) / mse)
        ssim = _ssim_y(code_rgb, vid_rgb)
        mads.append(mad)
        ssims.append(ssim)
        psnrs.append(psnr)
        names = "+".join(n for n, _ in timeline.active(f))
        print(f"  frame {f:4d} ({names:24s})  MAD={mad:5.2f}  PSNR={psnr:5.2f} dB  SSIM={ssim:.4f}", flush=True)

    mean_mad = float(np.mean(mads))
    mean_ssim = float(np.mean(ssims))
    print(f"  Mean across {len(frames)} frames: MAD={mean_mad:.2f}/255, PSNR={np.mean(psnrs):.2f} dB, SSIM={mean_ssim:.4f}")
    if mean_mad > 3.0 or mean_ssim < 0.97:
        raise SystemExit("Comparison mismatch: rendered frames differ significantly from video.")
    print("  Result               : PASS (video matches pure-code renders)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--audit-only", action="store_true", help="run static code & asset audit only")
    ap.add_argument("--all-shots", action="store_true", help="render midpoint of all 39 shots + 3 dissolves")
    ap.add_argument("--frames", help="comma-separated frame indices to render/compare")
    ap.add_argument("--clip", nargs=2, type=int, metavar=("F0", "F1"),
                    help="compile continuous frame range F0..F1-1 at 60fps via ffmpeg")
    ap.add_argument("--scale", type=float, default=854 / 1920.0,
                    help="render scale for verification clip (default: 480p = 854/1920)")
    ap.add_argument("--out", help="output MP4 path for live render verification")
    ap.add_argument("--compare", metavar="VIDEO",
                    help="verify freshly rendered frames match an existing compiled MP4")
    args = ap.parse_args()

    audit_code()
    if args.audit_only:
        return

    _check_ffmpeg()
    out_dir = os.path.join(ROOT, "out", "verify")

    if args.clip:
        f0, f1 = args.clip
        out_mp4 = args.out or os.path.join(out_dir, f"verify_clip_{f0}_{f1}.mp4")
        print(f"\n=== Continuous 60fps Compile ({f0}..{f1 - 1}) -> FFmpeg ===")
        n = render.render_range(f0, f1, args.scale, out_mp4, jobs=4, crf=16, preset="veryfast")
        info = _probe_video(out_mp4)
        print(f"  FFprobe: {info.get('codec_name')} {info.get('width')}x{info.get('height')} "
              f"{info.get('nb_read_frames')} frames (expected {n})")
    else:
        if args.frames:
            frames = [int(x) for x in args.frames.split(",")]
        elif args.all_shots:
            frames = sorted({(s + e) // 2 for _, s, e in timeline.SHOTS}
                            | {(a + b) // 2 for a, b, _, _ in timeline.DISSOLVES})
        else:
            frames = list(DEFAULT_FRAMES)

        out_mp4 = args.out or os.path.join(out_dir, "verify_all_shots.mp4" if args.all_shots else "verify_sample.mp4")
        verify_render(frames, args.scale, out_mp4, fps=2 if len(frames) <= 60 else 60)

        if args.compare:
            verify_compare(args.compare, frames)

    print("\nALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
