"""Voice-less 'Manim style' short maths reel (pure black bg, step-by-step formulas, catchy code-made music + SFX).
Separate from the locked 35-55 s template. Topic module (maths/topics/short_<slug>.py) defines:
HEADING, HCOL, SUB (small line under heading), ROWS [(parts, t, size)], REVEAL (parts, t, size), QUESTION,
END ("Follow @srj_edu_app"), DURATION, BPM, ROOT (midi), SCALE, SEED, CHORDS (semitone roots), YT_TITLE, CAPTION, HASHTAGS.
Run: python3 -m maths.short <slug> <out.mp4> [--preview t1,t2]"""
import argparse, importlib, os, subprocess, sys, tempfile, wave
import numpy as np
from maths import engine, sound
from maths.engine import (W, H, WHITE, DIM, YELLOW, SANS, prog, ease, ease_out, ease_back, lerp, clamp)

SR = sound.SR


def frame(r, T, t):
    c = r.ctx
    r.set_camera()
    c.set_source_rgb(0, 0, 0); c.paint()
    # heading + subtitle
    ha = ease(prog(t, 0.0, 0.5)) if t > 0.001 else 1
    r.text(T.HEADING, W / 2, 330, 68, T.HCOL, ha, SANS, bold=True)
    r.rect(W / 2 - 110, 392, 220, 5, T.HCOL, 0.8 * ha, r=2)
    if getattr(T, "SUB", ""):
        r.text(T.SUB, W / 2, 470, 38, DIM, ha, SANS)
    # rows
    for parts, t0, size, y in T.ROWS:
        p = prog(t, t0, 0.7)
        if t < 0.001 and t0 <= 0.05:
            p = 1
        if p <= 0:
            continue
        tw = r.math_row(parts, W / 2, y, size, alpha=0)
        c.save()
        c.rectangle(W / 2 - tw / 2 - 20, y - size, (tw + 40) * ease(p), size * 2)
        c.clip()
        r.math_row(parts, W / 2, y + (1 - ease_out(p)) * 24, size, alpha=min(1, p * 2.2))
        c.restore()
    # reveal
    parts, t0, size, y = T.REVEAL
    p = prog(t, t0, 0.5)
    if p > 0:
        pop = ease_back(p)
        r.glow(W / 2, y, 520, T.HCOL, 0.22 * min(1, p * 2) * (0.7 + 0.3 * np.sin(t * 5)))
        r.math_row(parts, W / 2, y, size * (0.6 + 0.4 * pop), alpha=min(1, p * 3))
        r.flash(0.45 * (1 - ease_out(prog(t, t0, 0.45))))
    # question + end
    qa = T.Q_AT
    if t >= qa:
        a = ease(prog(t, qa, 0.5))
        r.text(T.QUESTION, W / 2, 1560, 54, YELLOW, a, SANS, bold=True)
        r.text(T.END, W / 2, 1680, 40, WHITE, ease(prog(t, qa + 0.8, 0.5)), SANS, bold=True)
    if t > T.DURATION - 0.35:
        c.set_source_rgba(0, 0, 0, prog(t, T.DURATION - 0.35, 0.35)); c.paint()


# ---------------- music ----------------
def _m(m):
    return 440 * 2 ** ((m - 69) / 12)


def _add(buf, y, t0):
    s = int(t0 * SR)
    if s < 0 or s >= len(buf):
        return
    e = min(len(buf), s + len(y)); buf[s:e] += y[:e - s]


def music(T):
    n = int(T.DURATION * SR)
    rng = np.random.default_rng(T.SEED)
    beat = 60 / T.BPM
    bars = int(T.DURATION / (4 * beat)) + 1
    kick, hat, bass, pluck, lead = (np.zeros(n) for _ in range(5))
    scale = T.SCALE
    for b in range(bars * 4):
        t0 = b * beat
        if t0 >= T.DURATION: break
        # kick on every beat
        L = int(0.28 * SR); x = np.arange(L) / SR
        f = 45 + 110 * np.exp(-x / 0.03)
        _add(kick, 0.9 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x / 0.12), t0)
        for h in (0.5, ):  # off-beat hat + 16th ticks
            L = int(0.05 * SR)
            nz = sound._bp(rng.standard_normal(L), 6000, 12000) * np.exp(-np.arange(L) / (0.012 * SR))
            _add(hat, 0.35 * nz, t0 + h * beat)
        L = int(0.03 * SR)
        nz = sound._bp(rng.standard_normal(L), 7000, 12000) * np.exp(-np.arange(L) / (0.006 * SR))
        _add(hat, 0.15 * nz, t0 + 0.25 * beat); _add(hat, 0.15 * nz, t0 + 0.75 * beat)
    for i in range(bars):
        root = T.ROOT + T.CHORDS[i % len(T.CHORDS)]
        minor = T.MINOR[i % len(T.CHORDS)]
        third = 3 if minor else 4
        t0 = i * 4 * beat
        # bass: 8th-note groove
        for k, off in enumerate([0, 0.5, 1.5, 2, 2.5, 3.5]):
            L = int(0.3 * SR); x = np.arange(L) / SR
            f = _m(root - 12 + (12 if k in (2, 5) else 0))
            y = np.sign(np.sin(2 * np.pi * f * x)) * 0.5 + np.sin(2 * np.pi * f * x)
            y = sound._lp(y, 500) * np.exp(-x / 0.2)
            _add(bass, 0.5 * y, t0 + off * beat)
        # chord pluck on off-beats
        for off in (0.5, 1.5, 2.5, 3.0):
            L = int(0.35 * SR); x = np.arange(L) / SR
            y = sum(np.sin(2 * np.pi * _m(root + iv) * x) + 0.4 * np.sign(np.sin(2 * np.pi * _m(root + iv) * x))
                    for iv in (0, third, 7, 12)) * np.exp(-x / 0.1)
            _add(pluck, 0.06 * sound._lp(y, 3500), t0 + off * beat)
    # lead melody: 8th notes from the scale, seeded pattern repeating every 2 bars
    pat = rng.integers(0, len(scale), 16)
    pat[0] = 0; pat[8] = 2
    k = 0; t0 = beat * 4  # lead enters after one bar
    while t0 < T.DURATION - 1:
        if k % 8 not in (3, 7) or k % 16 == 15:
            deg = scale[pat[k % 16]]
            L = int(0.42 * SR); x = np.arange(L) / SR
            f = _m(T.ROOT + 12 + deg)
            vib = 1 + 0.003 * np.sin(2 * np.pi * 5.5 * x)
            y = (np.sin(2 * np.pi * f * vib * x) + 0.35 * np.sin(4 * np.pi * f * x) + 0.2 * np.sign(np.sin(2 * np.pi * f * x))) * np.exp(-x / 0.22)
            _add(lead, 0.10 * sound._lp(y, 5000), t0)
        t0 += beat / 2; k += 1
    lead = lead + 0.35 * np.roll(lead, int(0.75 * beat * SR))  # echo
    m = kick * 0.9 + hat + bass + pluck + sound._reverb(lead, 1.6, 0.3)
    t = np.arange(n) / SR
    return m * np.minimum(1, t / 0.15) * np.minimum(1, (T.DURATION - t) / 0.8)


def events(T):
    ev = []
    for i, (parts, t0, size, y) in enumerate(T.ROWS):
        ev.append(("pop", t0, 0.55, i * 1.0 - 2))
        ev.append(("click", t0 + 0.35, 0.5, i))
    rt = T.REVEAL[1]
    ev += [("riser", rt, 0.7), ("boom", rt, 0.85), ("chime", rt, 0.9), ("sparkle", rt + 0.1, 0.8, 5), ("whoosh", T.Q_AT, 0.5)]
    return ev


def mix(T, path):
    n = int(T.DURATION * SR)
    m = music(T)
    fx = np.zeros(n)
    for e in events(T):
        s = sound.sfx(e[0], e[3] if len(e) > 3 else 0.0)
        at = e[1] - (len(s) / SR if e[0] == "riser" else 0)
        i = int(max(0, at) * SR); j = min(n, i + len(s))
        if j > i: fx[i:j] += e[2] * s[:j - i]
    env = np.convolve(np.abs(fx), np.ones(2205) / 2205, mode="same")
    y = 0.75 * m * (1 - 0.3 * np.clip(env * 6, 0, 1)) + 1.1 * fx
    y = np.tanh(1.3 * y) / np.tanh(1.3)
    y *= 0.89 / (np.abs(y).max() + 1e-9)
    st = np.stack([y, np.roll(y, 160) * 0.98], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("slug"); ap.add_argument("out"); ap.add_argument("--preview")
    a = ap.parse_args()
    T = importlib.import_module(f"maths.topics.{a.slug}")
    r = engine.Reel()
    if a.preview:
        for tt in [float(x) for x in a.preview.split(",")]:
            frame(r, T, tt); r.bloom(0.35); r.surf.write_to_png(f"{a.out}_{tt:05.1f}.png")
        return
    with tempfile.TemporaryDirectory() as td:
        wav = os.path.join(td, "a.wav"); mix(T, wav)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                               "-r", "30", "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                               "-maxrate", "3500k", "-bufsize", "7000k", "-profile:v", "high", "-pix_fmt", "yuv420p",
                               "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                               "-movflags", "+faststart", "-t", str(T.DURATION), a.out], stdin=subprocess.PIPE)
        for i in range(int(T.DURATION * 30)):
            frame(r, T, i / 30); r.bloom(0.35); r.surf.flush(); ff.stdin.write(bytes(r.surf.get_data()))
        ff.stdin.close()
        if ff.wait(): raise SystemExit("ffmpeg failed")
    print("wrote", a.out)


if __name__ == "__main__":
    main()
