# Death Note Opening ("the WORLD") in Pure Code

A full recreation of the first *Death Note* anime opening (**80.15 s**, **4809 frames** at **1920×1080 / 60 fps**) drawn and animated entirely in Python (`skia-python`, `numpy`, `Pillow`, `scipy`) and compiled into video with `ffmpeg`.

[![Death Note Opening Preview](preview.gif)](deathnote_recreation.mp4)

**[Watch / Download the full 1080p60 video (`deathnote_recreation.mp4`, 61.6 MB)](deathnote_recreation.mp4)**

---

## Overview

Every frame of the opening is rendered programmatically on a 2D Skia canvas from Python code:

- **2D vector & cel-style art (`shots/`):** 39 shots (plus 3 cross-dissolves) built from Bezier splines, tapered ink strokes (`dn.taper`), layered clipping/blending, and gradients.
- **2D animation & timing (`dn/anim.py`, `dn/timeline.py`):** Frame-indexed 2D similarity cameras (`dn.Cam`), spline in-betweening (`dn.tween`), and 24-to-60 fps camera cadence (`dn.judder`).
- **Procedural effects (`dn/fx.py`):** Bloom, directional/radial motion blur, Perlin-noise clouds, film grain, rain, shattered glass, and light rays.
- **FFmpeg compilation (`make_film.py`):** Renders raw RGB24 frames and pipes them straight into `ffmpeg` (`libx264`, YUV420p, BT.709).

## Build Cost

Total session cost and compute time to generate the codebase:

![Total build cost ($5,051.75)](cost.png)

---

## Building from Source

### Prerequisites

- **Python 3.9–3.13** (built with Python 3.11)
- **FFmpeg & FFprobe** available on `PATH` (or set `DN_FFMPEG=/path/to/ffmpeg`)
- Install Python dependencies:

```bash
pip install -r requirements.txt
```

*(On Linux, `skia-python` may require system libraries such as `libegl1`, `libfontconfig1`, and `libgl1-mesa-glx`.)*

### Render the Film

```bash
# 480p preview -> out/preview_480p.mp4
python make_film.py

# 1080p full render -> out/deathnote_recreation.mp4
python make_film.py --final

# Single-pass compile (streams all 4809 frames directly to ffmpeg without chunk files)
python make_film.py --final --single-pass
```

To include audio in a fresh build, place `deathnote_intro_song.mp3` in the project root or pass `--audio`:

```bash
python make_film.py --final --audio path/to/deathnote_intro_song.mp3
```

### Render Single Frames, Clips, or Contact Sheets

```bash
python -m dn.render frame 2129 --shot s16_misaeye --out frame.png
python -m dn.render range 114 167 --scale 1.0 --out clip.mp4
python -m dn.render sheet 455 559 --step 10 --out sheet.jpg
```

### Run Code & Render Checks

```bash
python verify.py
python verify.py --all-shots
python verify.py --compare deathnote_recreation.mp4
```

---

## Project Structure

| Path | Description |
|---|---|
| `deathnote_recreation.mp4` | Final compiled 1080p60 output (`80.15 s`, `4809` frames) |
| `preview.gif` | Highlight preview rendered from `deathnote_recreation.mp4` |
| `cost.png` | Total session cost & duration summary |
| `make_film.py` | Full-film build script (chunked or single-pass `ffmpeg` pipeline) |
| `dn/` | Core 2D engine (`core.py`, `anim.py`, `fx.py`, `timeline.py`, `render.py`, `ffpath.py`) |
| `shots/` | Per-shot Python drawing & animation modules (`s01_eye.py` – `s40_desk.py`) |
| `verify.py` | Static code check, sample `ffmpeg` compile, and video comparison tool |
| `requirements.txt` | Python package requirements |
| `docs/` | Shot timeline table (`SHOTS.md`) |
