"""Science voice reel (Suraj's Malayalam voice, 43.9 s): baby ~300 bones vs adult 206; fusion; skull fontanelle.
Facts: newborn ~300 (approx, sources say 270-300+) bones/cartilage pieces; adult 206; skull plates unfused (fontanelles), flex at birth.
Scene cuts from silencedetect, +-0.3 s."""
import math, random
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, YELLOW, GREEN, PINK, VIOLET, clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

TAG = "എല്ലുകളുടെ കണക്ക്"
DURATION = 43.9
WOW_AT = 14.65
MUSIC_SEED = 11
QUESTION_AT = 34.9
QUESTION = "ഏറ്റവും ചെറിയ എല്ലിന്റെ പേര്?"

CAPTIONS = [
    ("ജനിക്കുമ്പോൾ നിങ്ങൾക്ക് 206 എല്ലുകൾ ഇല്ലായിരുന്നു!", 0.0, 3.4),
    ("പിന്നെ എത്ര?", 4.05, 4.65),
    ("കുഞ്ഞിന് ഏകദേശം 300 എല്ലുകൾ", 5.15, 7.95),
    ("മുതിർന്നവർക്ക് 206 മാത്രം", 8.45, 11.0),
    ("ബാക്കി 94 എല്ലുകൾ എവിടെ പോയി?", 11.8, 13.9),
    ("അവ കാണാതായതല്ല!", 14.65, 15.5),
    ("വളരുമ്പോൾ ചെറിയ എല്ലുകൾ ഒട്ടിച്ചേരുന്നു", 16.15, 19.2),
    ("ഉദാഹരണം: തലയോട്ടി", 19.6, 20.5),
    ("കുഞ്ഞിന്റെ തലയോട്ടി വേറെ വേറെ എല്ലുകൾ", 21.05, 26.0),
    ("എന്തിന് അങ്ങനെ?", 26.65, 27.55),
    ("ജനന സമയത്ത് തല ഇടുങ്ങിയ വഴിയിലൂടെ കടക്കണം", 28.4, 32.6),
    ("ഇനി ഒരു ചോദ്യം", 33.35, 34.2),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 38.15, 38.85),
    ("206 ഉറപ്പിച്ച 2 കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ", 39.3, 42.1),
    ("ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ", 42.75, 43.8),
]

BONE = (0.93, 0.9, 0.8)
rnd = random.Random(3)
SMALL = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(0, 6.28)) for _ in range(30)]


def bone(r, x, y, length, ang, a, col=BONE, th=26):
    dx, dy = math.cos(ang) * length / 2, math.sin(ang) * length / 2
    r.line(x - dx, y - dy, x + dx, y + dy, col, a, lw=th)
    nx, ny = -math.sin(ang) * th * 0.45, math.cos(ang) * th * 0.45
    for sx, sy in ((x - dx, y - dy), (x + dx, y + dy)):
        r.circle(sx + nx, sy + ny, th * 0.62, col, a)
        r.circle(sx - nx, sy - ny, th * 0.62, col, a)


def visuals(r, t):
    cx = W / 2
    # 0-4.0 hook: 206 crossed
    if t < 4.2:
        a = ease(prog(t, 0, 0.3)) * (1 - ease(prog(t, 3.9, 0.3)))
        r.glow(cx, 650, 420, ORANGE, 0.3 * a)
        bone(r, cx, 420, 520, -0.4, a)
        r.text("206", cx, 760, 260 * max(ease_back(prog(t, 0.2, 0.5)), 0.01), WHITE, a, "Inter", bold=True)
        if t > 1.6:
            q = ease_out(prog(t, 1.6, 0.4))
            r.line(cx - 260, 650, cx - 260 + 520 * q, 870, PINK, a, lw=18)
    # 4.0-8.4 baby ~300
    if 3.9 <= t < 8.6:
        a = ease(prog(t, 4.0, 0.3)) * (1 - ease(prog(t, 8.3, 0.3)))
        r.glow(cx, 620, 420, CYAN, 0.25 * a)
        for i, (dx, dy, ph) in enumerate(SMALL):
            k = ease_out(prog(t, 4.6 + i * 0.05, 0.3))
            bone(r, cx + dx * 380, 560 + dy * 330, 70, ph + t * 0.4, a * k, th=14)
        r.text("~300", cx, 1000, 190 * max(ease_back(prog(t, 5.3, 0.5)), 0.01), YELLOW, a, "Inter", bold=True)
    # 8.4-11.5 adult 206
    if 8.3 <= t < 11.8:
        a = ease(prog(t, 8.4, 0.3)) * (1 - ease(prog(t, 11.4, 0.3)))
        r.text("300", cx - 230, 520, 150, DIM, a * 0.8, "Inter", bold=True)
        r.line(cx - 90, 520, cx + 40, 520, YELLOW, a, lw=14)
        r.line(cx + 10, 480, cx + 50, 520, YELLOW, a, lw=14)
        r.line(cx + 10, 560, cx + 50, 520, YELLOW, a, lw=14)
        r.text("206", cx + 230, 520, 190 * max(ease_back(prog(t, 9.2, 0.5)), 0.01), GREEN, a, "Inter", bold=True)
        bone(r, cx, 900, 480, 0.3, a)
    # 11.7-14.6 where 94
    if 11.6 <= t < 14.6:
        a = ease(prog(t, 11.7, 0.3)) * (1 - ease(prog(t, 14.3, 0.3)))
        r.glow(cx, 650, 400, PINK, 0.3 * a)
        r.text("94", cx, 620, 330 * max(ease_back(prog(t, 11.8, 0.5)), 0.01), PINK, a, "Inter", bold=True)
        r.text("?", cx, 920, 260 * (1 + 0.06 * math.sin(t * 8)), YELLOW, a, "Inter", bold=True)
    # 14.6-16 not lost
    if 14.55 <= t < 16.3:
        a = ease(prog(t, 14.65, 0.2)) * (1 - ease(prog(t, 16.0, 0.3)))
        r.glow(cx, 650, 450, GREEN, 0.4 * a)
        r.text("✔", cx, 650, 420 * max(ease_back(prog(t, 14.7, 0.4)), 0.01), GREEN, a, "DejaVu Sans", bold=True)
    # 16.1-19.5 fusion
    if 16.0 <= t < 19.7:
        a = ease(prog(t, 16.15, 0.3)) * (1 - ease(prog(t, 19.4, 0.3)))
        m = ease(prog(t, 16.8, 2.0))
        for i in range(4):
            y = 480 + i * 150
            sx = (-1) ** i * (240 * (1 - m) + 6)
            bone(r, cx + sx, y, 300, 0, a, th=34 - 6 * m)
        r.glow(cx, 640, 380, YELLOW, 0.25 * a * m)
        mtext(r, "ഒന്നായി", cx, 1130, 70, YELLOW, a * ease(prog(t, 18.0, 0.4)))
    # 19.6-26.2 skull with soft spot
    if 19.5 <= t < 26.4:
        a = ease(prog(t, 19.6, 0.3)) * (1 - ease(prog(t, 26.0, 0.3)))
        sx, sy = cx, 700
        r.glow(sx, sy, 420, VIOLET, 0.25 * a)
        r.circle(sx, sy, 300, BONE, a * 0.95)
        sp = ease(prog(t, 21.0, 1.0))
        for ang in (0.2, 1.2, 2.2):
            r.line(sx - 300 * math.cos(ang), sy - 300 * math.sin(ang), sx + 300 * math.cos(ang), sy + 300 * math.sin(ang), (0.35, 0.3, 0.3), a * sp, lw=8)
        if t >= 23.7:
            pulse = 0.5 + 0.5 * math.sin(t * 7)
            r.circle(sx, sy - 190, 56, PINK, a * (0.5 + 0.4 * pulse))
            mtext(r, "മൃദുവായ ഭാഗം", sx, 1110, 56, PINK, a * ease(prog(t, 23.8, 0.4)))
    # 26.6-28.1 why
    if 26.5 <= t < 28.3:
        a = ease(prog(t, 26.6, 0.2)) * (1 - ease(prog(t, 28.0, 0.3)))
        r.text("?", cx, 650, 480 * (1 + 0.05 * math.sin(t * 8)), ORANGE, a, "Inter", bold=True)
    # 28.3-33.3 squeeze through canal
    if 28.3 <= t < 33.5:
        a = ease(prog(t, 28.4, 0.3)) * (1 - ease(prog(t, 33.2, 0.3)))
        gap = 250 - 90 * math.sin(clamp((t - 28.4) / 4.0, 0, 1) * math.pi * 0.5)
        r.rect(cx - 480, 400, 480 - gap / 2, 600, (0.7, 0.3, 0.33), a * 0.9)
        r.rect(cx + gap / 2, 400, 480 - gap / 2, 600, (0.7, 0.3, 0.33), a * 0.9)
        k = ease(prog(t, 29.0, 3.5))
        w = lerp(300, gap * 0.92, clamp(k * 1.4, 0, 1))
        y = 300 + 560 * k
        r.rect(cx - w / 2, y - 130, w, 260, BONE, a, r=120)
        mtext(r, "തലയോട്ടി ചെറുതായി അനങ്ങും", cx, 1130, 52, YELLOW, a * ease(prog(t, 30.0, 0.4)), maxw=900)
    # 33.3-34.9 question
    if 33.3 <= t < 35.0:
        a = ease(prog(t, 33.4, 0.2)) * (1 - ease(prog(t, 34.7, 0.3)))
        r.text("?", cx, 650, 420 * max(ease_back(prog(t, 33.4, 0.4)), 0.01), YELLOW, a, "Inter", bold=True)
    # 34.9-38.8 tiny bone (answer hidden)
    if 34.8 <= t < 39.3:
        a = ease(prog(t, 34.9, 0.3)) * (1 - ease(prog(t, 39.0, 0.3)))
        r.glow(cx, 560, 340, YELLOW, 0.3 * a)
        bone(r, cx, 560, 160, -0.6, a * ease(prog(t, 35.3, 0.4)), th=22)
        r.text("?", cx, 800, 150, YELLOW, a * 0.8, "Inter", bold=True)
    # 39.3-43.9 tag + follow
    if t >= 39.2:
        a = ease(prog(t, 39.3, 0.3))
        r.glow(cx, 600, 380, YELLOW, 0.3 * a)
        bone(r, cx - 150, 520, 260, 0.4, a)
        bone(r, cx + 150, 520, 260, -0.4, a)
        r.text("2", cx, 800, 220 * max(ease_back(prog(t, 39.5, 0.5)), 0.01), YELLOW, a, "Inter", bold=True)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    return [("pop", 0.2, 0.5, 0), ("whoosh", 4.0, 0.35), ("pop", 5.3, 0.5, 5), ("whoosh", 8.4, 0.35), ("chime", 9.3, 0.5, 7),
            ("whoosh", 11.7, 0.35), ("riser", WOW_AT - 0.1, 0.6), ("sparkle", WOW_AT + 0.05, 0.5, 12),
            ("whoosh", 16.1, 0.35), ("click", 18.6, 0.4), ("whoosh", 19.6, 0.35), ("pop", 23.8, 0.5, 9),
            ("whoosh", 28.3, 0.35), ("pop", 33.4, 0.5, 5), ("pop", QUESTION_AT + 0.05, 0.5, 7), ("chime", 39.4, 0.5, 12)]


YT_TITLE = "ജനിക്കുമ്പോൾ 300 എല്ലുകൾ, ഇപ്പോൾ 206! 94 എല്ലുകൾ എവിടെ? 🦴 #shorts"
CAPTION_FB = ("നിങ്ങൾക്ക് ജനിക്കുമ്പോൾ 206 എല്ലുകൾ ആയിരുന്നില്ല! 🦴 കുഞ്ഞിന് ഏകദേശം 300, മുതിർന്നവർക്ക് 206. "
              "ബാക്കി ഏകദേശം 94 എല്ലുകൾ വളരുമ്പോൾ തമ്മിൽ ഒട്ടിച്ചേരുന്നു, തലയോട്ടി ഒരു ഉദാഹരണം. "
              "ശരീരത്തിലെ ഏറ്റവും ചെറിയ എല്ലിന്റെ പേര് കമന്റ് ചെയ്യൂ, 206 ഉറപ്പിച്ച 2 കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ 👇 "
              "ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ.\n\n#science #psc #srjeduapp")
CAPTION_IG = CAPTION_FB
