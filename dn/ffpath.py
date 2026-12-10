"""Where ffmpeg / ffprobe live. Order: the DN_FFMPEG environment variable, the project's own .bin folder,
anything on PATH. (The project used to point at another folder on the drive, which was removed on 2026-11-25.)"""
import os
import shutil

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _find(name):
    env = os.environ.get("DN_FFMPEG")
    if env and os.path.isfile(env):
        cand = env if name == "ffmpeg" else os.path.join(os.path.dirname(env), name + os.path.splitext(env)[1])
        if os.path.isfile(cand):
            return cand
    for ext in (".exe", ""):
        cand = os.path.join(_ROOT, ".bin", name + ext)
        if os.path.isfile(cand):
            return cand
    return shutil.which(name) or name


FFMPEG = _find("ffmpeg")
FFPROBE = _find("ffprobe")
