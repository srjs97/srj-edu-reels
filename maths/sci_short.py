"""Voice-less science short (Malayalam on-screen text, code-made music, low SFX), reuses maths/short.py audio mix.
Run: python3 -m maths.sci_short <slug> <out.mp4> [--preview t1,t2]"""
import argparse, importlib, os, subprocess, tempfile
import numpy as np
from maths import engine, short
from maths.engine import W, H, WHITE, DIM, YELLOW, CYAN, ORANGE, PINK, prog, ease, ease_out, ease_back
from maths.mltext import mtext


def frame(r, T, t):
    c = r.ctx
    r.set_camera(); c.set_source_rgb(0.01, 0.01, 0.03); c.paint()
    r.background(t, 0.05) if False else None
    T.draw(r, t, mtext)
    r.text("@srj_edu_app", W / 2, 90, 34, DIM, 1, engine.SANS, bold=True)
    if t > T.DURATION - 0.35:
        c.set_source_rgba(0, 0, 0, prog(t, T.DURATION - 0.35, 0.35)); c.paint()


def events(T):
    ev = []
    for t0, name, g in T.SFX:
        ev.append((name, t0, g))
    return ev


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("slug"); ap.add_argument("out"); ap.add_argument("--preview")
    a = ap.parse_args()
    T = importlib.import_module(f"maths.topics.{a.slug}")
    short.events = events
    r = engine.Reel()
    if a.preview:
        for tt in [float(x) for x in a.preview.split(",")]:
            frame(r, T, tt); r.bloom(0.3); r.surf.write_to_png(f"{a.out}_{tt:05.1f}.png")
        return
    with tempfile.TemporaryDirectory() as td:
        wav = os.path.join(td, "a.wav"); short.mix(T, wav)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                               "-r", "30", "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "21",
                               "-maxrate", "3500k", "-bufsize", "7000k", "-profile:v", "high", "-pix_fmt", "yuv420p",
                               "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11",
                               "-movflags", "+faststart", "-t", str(T.DURATION), a.out], stdin=subprocess.PIPE)
        for i in range(int(T.DURATION * 30)):
            frame(r, T, i / 30); r.bloom(0.3); r.surf.flush(); ff.stdin.write(bytes(r.surf.get_data()))
        ff.stdin.close()
        if ff.wait(): raise SystemExit("ffmpeg failed")
    print("wrote", a.out)


if __name__ == "__main__":
    main()
