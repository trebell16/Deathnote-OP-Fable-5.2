"""Build the film: render every frame from code via Skia -> raw RGB -> ffmpeg.

    python make_film.py                       480p preview  -> out/preview_480p.mp4
    python make_film.py --final               1080p final   -> out/deathnote_recreation.mp4
    options: --jobs N   --only s01_eye,s11_title   --force   --max-seconds S
             --no-audio   --audio PATH   --single-pass   --list   --no-join   --out PATH

By default, frames are rendered per cut segment to out/chunks/<height>/ and reused until
the shot's source (shots/<name>*.py), the engine (dn/*.py) or the frame range changes.
Pass --single-pass to render all 4809 frames straight into a single ffmpeg pipe with no
intermediate chunk files.

Audio is optional: if deathnote_intro_song.mp3 is present (or --audio PATH / DN_AUDIO is set),
it is muxed into the output MP4; otherwise the build produces a video-only MP4 (4809 frames
at 60 fps, 80.150 s).
"""
import argparse
import glob
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

import dn  # noqa: F401
from dn import render, timeline

ROOT = dn.ROOT
DEFAULT_AUDIO = os.path.join(ROOT, "deathnote_intro_song.mp3")
FF = render.FF


def _require_bin(exe, name):
    if os.path.isfile(exe) or shutil.which(exe):
        return exe
    raise SystemExit("%s not found (%r). Install ffmpeg on PATH or set DN_FFMPEG." % (name, exe))


def resolve_audio(args):
    if args.no_audio:
        return None
    if args.audio:
        if not os.path.isfile(args.audio):
            raise SystemExit("Audio source not found: %s" % args.audio)
        return args.audio
    for var in ("DN_AUDIO", "DN_REF"):
        env_path = os.environ.get(var)
        if env_path:
            if not os.path.isfile(env_path):
                raise SystemExit("%s file not found: %s" % (var, env_path))
            return env_path
    for cand in (DEFAULT_AUDIO, "deathnote_intro_song.mp3"):
        if os.path.isfile(cand):
            return cand
    print("Note: deathnote_intro_song.mp3 not found; building video-only. Place deathnote_intro_song.mp3 "
          "in the repo root or pass --audio <file> to include audio.", flush=True)
    return None


def audio_codec_args(audio_src):
    if os.path.splitext(audio_src)[1].lower() in (".mp4", ".m4a", ".mov", ".aac"):
        return ["-c:a", "copy"]
    return ["-c:a", "aac", "-b:a", "192k"]


def segments():
    """Non-overlapping consecutive frame ranges [(f0, f1, [shot names])] covering the film."""
    cuts = {0, timeline.NFRAMES}
    for _, s, e in timeline.SHOTS:
        cuts.add(s)
        cuts.add(e)
    for f0, f1, _, _ in timeline.DISSOLVES:
        cuts.add(f0)
        cuts.add(f1)
    cs = sorted(c for c in cuts if 0 <= c <= timeline.NFRAMES)
    segs = []
    for a, b in zip(cs[:-1], cs[1:]):
        names = [n for n, _ in timeline.active(a)]
        segs.append((a, b, names))
    return segs


def signature(f0, f1, names, scale, crf):
    h = hashlib.sha1()
    h.update(("%d %d %s %.6f %d" % (f0, f1, ",".join(names), scale, crf)).encode())
    files = sorted(glob.glob(os.path.join(ROOT, "dn", "*.py")))
    for n in names:
        files += sorted(glob.glob(os.path.join(ROOT, "shots", n + "*.py")))
        for dep in getattr(timeline, "DEPS", {}).get(n, []):
            files += sorted(glob.glob(os.path.join(ROOT, "shots", dep + "*.py")))
    for p in files:
        h.update(os.path.basename(p).encode())
        with open(p, "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()


def probe_frames(path):
    from dn.ffpath import FFPROBE as probe
    out = subprocess.run([probe, "-v", "error", "-select_streams", "v:0", "-count_frames",
                          "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", path],
                         stdout=subprocess.PIPE, text=True).stdout.strip()
    try:
        return int(out)
    except ValueError:
        return -1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--scale", type=float)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--only")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--max-seconds", type=float, default=0)
    ap.add_argument("--no-audio", action="store_true")
    ap.add_argument("--audio", help="optional path to audio file (defaults to deathnote_intro_song.mp3 if present)")
    ap.add_argument("--single-pass", action="store_true",
                    help="render all frames directly into one ffmpeg encode without intermediate chunks")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--no-join", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()
    scale = a.scale or (1.0 if a.final else 854 / 1920.0)
    ctx = render.get_ctx(scale)
    out = a.out or os.path.join(ROOT, "out", "deathnote_recreation.mp4" if scale >= 0.99 else "preview_%dp.mp4" % ctx.h)
    crf = 15 if scale >= 0.99 else 18
    preset = "slow" if scale >= 0.99 else "veryfast"
    t0 = time.time()

    if a.single_pass:
        from dn.ffpath import FFPROBE
        _require_bin(FF, "ffmpeg")
        _require_bin(FFPROBE, "ffprobe")
        audio_src = resolve_audio(a)
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        vid_out = out if audio_src is None else out + ".video.mp4"
        n = render.render_range(0, timeline.NFRAMES, scale, vid_out, jobs=a.jobs, crf=crf, preset=preset)
        if n != timeline.NFRAMES:
            raise SystemExit("incomplete render (%d of %d frames)" % (n, timeline.NFRAMES))
        if audio_src is not None:
            cmd = [FF, "-v", "error", "-y", "-i", vid_out, "-i", audio_src,
                   "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy"] + audio_codec_args(audio_src) + [
                   "-movflags", "+faststart", out]
            subprocess.run(cmd, check=True)
            os.remove(vid_out)
        n_out = probe_frames(out)
        print("wrote %s  (%d frames, %.1f s of work)" % (out, n_out, time.time() - t0))
        if n_out != timeline.NFRAMES:
            print("WARNING: expected %d frames" % timeline.NFRAMES)
        return

    chunk_crf = 10 if scale >= 0.99 else 14
    cdir = os.path.join(ROOT, "out", "chunks", str(ctx.h))
    only = set(a.only.split(",")) if a.only else None
    segs = segments()
    todo = []
    for f0, f1, names in segs:
        mp4 = os.path.join(cdir, "%04d_%04d.mp4" % (f0, f1))
        sig = signature(f0, f1, names, scale, chunk_crf)
        meta = mp4 + ".json"
        ok = False
        if os.path.exists(mp4) and os.path.exists(meta) and not a.force:
            try:
                with open(meta) as fh:
                    ok = json.load(fh).get("sig") == sig
            except Exception:
                ok = False
        if only is not None and not (set(names) & only):
            state = "kept" if os.path.exists(mp4) else "MISSING"
        else:
            state = "ok" if ok else "render"
        todo.append((f0, f1, names, mp4, meta, sig, state))
    if a.list:
        for f0, f1, names, mp4, meta, sig, state in todo:
            print("%5d..%-5d %-7s %s" % (f0, f1 - 1, state, "+".join(names)))
        return

    from dn.ffpath import FFPROBE
    _require_bin(FF, "ffmpeg")
    _require_bin(FFPROBE, "ffprobe")
    audio_src = None if a.no_join else resolve_audio(a)
    os.makedirs(cdir, exist_ok=True)

    stopped = False
    for f0, f1, names, mp4, meta, sig, state in todo:
        if state != "render":
            continue
        if a.max_seconds and time.time() - t0 > a.max_seconds:
            stopped = True
            break
        print("render %d..%d  %s" % (f0, f1 - 1, "+".join(names)), flush=True)
        tmp = mp4 + ".part.mp4"
        left = (a.max_seconds - (time.time() - t0)) if a.max_seconds else None
        n = render.render_range(f0, f1, scale, tmp, jobs=a.jobs, crf=chunk_crf, preset="veryfast", quiet=True,
                                max_seconds=left)
        if n != f1 - f0:
            print("  incomplete chunk (%d of %d frames); run again to continue" % (n, f1 - f0))
            stopped = True
            break
        os.replace(tmp, mp4)
        with open(meta, "w") as fh:
            json.dump({"sig": sig, "frames": n, "shots": names}, fh)
    if stopped:
        print("time limit reached; run again to continue")
        return
    missing = [t for t in todo if not os.path.exists(t[3])]
    if missing or a.no_join:
        if missing:
            print("%d chunk(s) missing; not joining" % len(missing))
        return
    lst = os.path.join(cdir, "list.txt")
    with open(lst, "w") as fh:
        for f0, f1, names, mp4, meta, sig, state in todo:
            fh.write("file '%s'\n" % mp4.replace("\\", "/"))
            fh.write("duration %.6f\n" % ((f1 - f0) / 60.0))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    cmd = [FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-r", "60", "-i", lst]
    if audio_src is not None:
        cmd += ["-i", audio_src]
    cmd += ["-map", "0:v:0"]
    if audio_src is not None:
        cmd += ["-map", "1:a:0"] + audio_codec_args(audio_src)
    cmd += ["-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p", "-r", "60",
            "-video_track_timescale", "15360",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    n = probe_frames(out)
    print("wrote %s  (%d frames, %.1f s of work)" % (out, n, time.time() - t0))
    if n != timeline.NFRAMES:
        print("WARNING: expected %d frames" % timeline.NFRAMES)


if __name__ == "__main__":
    main()
