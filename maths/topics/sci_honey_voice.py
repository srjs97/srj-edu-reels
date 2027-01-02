"""Science voice reel (Suraj's Malayalam voice, 39.6 s): honey never spoils.
Facts: honey ~17% water (bacteria dehydrate), glucose oxidase makes small H2O2, pH ~3.5-4.5 acidic. Crystallised honey is not spoiled.
Scene cuts from silencedetect mapped to script lines, +-0.5 s."""
import math, random
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, YELLOW, GREEN, PINK, VIOLET, clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

TAG = "തേൻ കേടാകില്ല"
DURATION = 39.7
WOW_AT = 18.3
MUSIC_SEED = 7
QUESTION_AT = 32.7
QUESTION = "കട്ടിയായ തേൻ കേടായോ?"
AMBER = (1.0, 0.68, 0.12)

CAPTIONS = [
    ("ആയിരക്കണക്കിന് വർഷം ചീത്തയാകാത്ത ഭക്ഷണം?", 0.0, 4.2),
    ("ഇരിക്കും! അതാണ് തേൻ", 4.7, 6.2),
    ("ബാക്ടീരിയ എന്തുകൊണ്ട് തൊടുന്നില്ല?", 6.5, 9.6),
    ("ഒന്നാമത്: വെള്ളം വളരെ കുറവ്", 10.2, 12.9),
    ("വെള്ളം കിട്ടാതെ ബാക്ടീരിയ ചുരുങ്ങി നശിക്കും", 13.1, 15.4),
    ("രണ്ടാമത്തെ കാരണം എന്താണ്?", 15.9, 17.8),
    ("എൻസൈം ഉണ്ടാക്കുന്ന അണുനാശിനി", 18.3, 22.0),
    ("മൂന്നാമത്: നല്ല അമ്ലഗുണം", 22.9, 25.3),
    ("പഴയ തേൻ പഞ്ചസാര പോലെ കട്ടിയായാൽ?", 25.6, 32.3),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 32.75, 33.9),
    ("ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ", 34.3, 35.5),
    ("തേൻ കേടാകും എന്ന് വിശ്വസിക്കുന്ന 2 പേരെ ടാഗ് ചെയ്യൂ", 36.0, 39.3),
]


def jar(r, x, y, s, a, fill=1.0, crystal=0.0):
    r.rect(x - 150 * s, y - 120 * s, 300 * s, 70 * s, (0.75, 0.55, 0.3), a * 0.9, r=18 * s)  # lid
    r.rect(x - 170 * s, y - 60 * s, 340 * s, 380 * s, (0.3, 0.3, 0.4), a * 0.35, r=50 * s)
    hh = 360 * s * fill
    r.rect(x - 160 * s, y - 50 * s + (360 * s - hh), 320 * s, hh, AMBER, a * 0.92, r=44 * s)
    if crystal > 0:
        rnd = random.Random(4)
        for _ in range(60):
            px = x + rnd.uniform(-140, 140) * s; py = y + rnd.uniform(-30, 290) * s
            r.circle(px, py, rnd.uniform(5, 13) * s, (1.0, 0.92, 0.6), a * crystal * 0.8)


def bact(r, x, y, sz, a, col=GREEN):
    r.rect(x - sz, y - sz * 0.5, sz * 2, sz, col, a, r=sz * 0.5)
    r.circle(x - sz * 0.4, y, sz * 0.12, (0.1, 0.2, 0.1), a)
    r.circle(x + sz * 0.3, y, sz * 0.12, (0.1, 0.2, 0.1), a)


def visuals(r, t):
    cx = W / 2
    # 0-4.6 ancient jar
    if t < 6.6:
        a = ease(prog(t, 0, 0.35)) * (1 - ease(prog(t, 6.2, 0.4)))
        r.glow(cx, 620, 460, AMBER, 0.45 * a)
        jar(r, cx, 470, 1.35, a)
        r.text("3000+", cx, 1130, 120, YELLOW, a * ease(prog(t, 1.3, 0.5)), "Inter", bold=True)
        mtext(r, "വർഷം", cx, 1260, 50, DIM, a * ease(prog(t, 1.5, 0.4)))
        if t >= 4.7:
            k = ease_back(prog(t, 4.7, 0.5))
            r.text("✓", cx, 560, 260 * max(k, 0.01), GREEN, a, "DejaVu Sans", bold=True)
    # 6.4-10 bacteria vs honey question
    if 6.4 <= t < 10.2:
        a = ease(prog(t, 6.5, 0.35)) * (1 - ease(prog(t, 9.9, 0.3)))
        jar(r, cx + 170, 520, 1.0, a)
        for i, (dx, dy) in enumerate(((-330, 380), (-260, 560), (-360, 700))):
            bact(r, cx + dx + 14 * math.sin(t * 3 + i), 300 + dy * 0.6 + 10 * math.cos(t * 2 + i), 46, a)
        r.text("?", cx - 120, 540, 240 * max(ease_back(prog(t, 7.4, 0.5)), 0.01), ORANGE, a, "Inter", bold=True)
    # 10-15.5 water low
    if 10.1 <= t < 15.7:
        a = ease(prog(t, 10.2, 0.35)) * (1 - ease(prog(t, 15.3, 0.4)))
        # bar: honey 17% water
        r.rect(190, 470, 700, 110, DIM, 0.25 * a, r=55)
        r.rect(190, 470, 700 * 0.17 * ease_out(prog(t, 10.6, 1.0)), 110, CYAN, a, r=55)
        mtext(r, "തേനിൽ വെള്ളം ഏകദേശം", cx, 380, 46, WHITE, a)
        n = int(17 * ease_out(prog(t, 10.6, 1.0)))
        r.text(f"{n}%", cx, 700, 170, CYAN, a, "Inter", bold=True)
        if t >= 13.1:
            b = ease(prog(t, 13.1, 0.3)) * a
            for i, dx in enumerate((-260, 0, 260)):
                sz = 64 * (1 - 0.6 * ease(prog(t, 13.3, 1.8)))
                bact(r, cx + dx, 1000, sz, b, (0.5 + 0.2 * (1 - ease(prog(t, 13.3, 1.8))), 0.8, 0.35))
    # 15.9-18.2 mystery 2
    if 15.8 <= t < 18.5:
        a = ease(prog(t, 15.9, 0.3)) * (1 - ease(prog(t, 18.2, 0.3)))
        r.glow(cx, 640, 400, VIOLET, 0.35 * a)
        r.text("2", cx - 160, 640, 260, YELLOW, a, "Inter", bold=True)
        r.text("?", cx + 120, 640, 300 * max(ease_back(prog(t, 16.4, 0.5)), 0.01), ORANGE, a, "Inter", bold=True)
    # 18.2-22.5 H2O2
    if 18.2 <= t < 22.8:
        a = ease(prog(t, 18.3, 0.35)) * (1 - ease(prog(t, 22.4, 0.4)))
        r.glow(cx, 620, 380, CYAN, 0.35 * a)
        r.text("H2O2", cx, 560, 180, CYAN, a, "Inter", bold=True)
        mtext(r, "ഹൈഡ്രജൻ പെറോക്സൈഡ്", cx, 690, 52, WHITE, a * ease(prog(t, 19.0, 0.4)))
        rnd = random.Random(2)
        for i in range(14):
            px = 140 + (i * 67) % 800; py = 1000 - ((t * 120 + i * 90) % 420)
            r.circle(px, py, 10 + (i % 3) * 6, CYAN, a * 0.5, fill=False, lw=4)
        jar(r, cx, 830, 0.6, a * 0.8)
    # 22.8-25.5 acid pH
    if 22.8 <= t < 25.7:
        a = ease(prog(t, 22.9, 0.35)) * (1 - ease(prog(t, 25.3, 0.4)))
        cols = [(1, 0.2, 0.2), (1, 0.5, 0.15), (1, 0.84, 0.25), (0.5, 0.85, 0.35), (0.25, 0.8, 1.0), (0.4, 0.4, 1.0), (0.62, 0.48, 1.0)]
        for i, c in enumerate(cols):
            r.rect(90 + i * 128, 520, 120, 120, c, a * 0.9, r=16)
        mtext(r, "തേനിന്റെ അമ്ലത", cx, 420, 46, WHITE, a)
        x = 90 + 128 * 3.0 * ease_out(prog(t, 23.2, 0.9)) / 1.0
        r.text("▼", 90 + 128 * 1.4 + 60, 480, 70, WHITE, a * ease(prog(t, 23.3, 0.4)), "DejaVu Sans", bold=True)
        r.text("pH ~4", cx, 860, 150, YELLOW, a * ease(prog(t, 23.6, 0.4)), "Inter", bold=True)
    # 25.5-32.6 crystallised honey question
    if 25.5 <= t < 33.3:
        a = ease(prog(t, 25.6, 0.4)) * (1 - ease(prog(t, 32.9, 0.4)))
        cr = ease(prog(t, 26.0, 2.5))
        r.glow(cx, 620, 420, AMBER, 0.35 * a)
        jar(r, cx, 470, 1.3, a, crystal=cr)
        if t >= 28.3:
            r.text("?", cx, 1150, 240 * max(ease_back(prog(t, 28.4, 0.5)), 0.01), ORANGE, a * (0.75 + 0.25 * math.sin(t * 5)), "Inter", bold=True)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    return [("pop", 0.2, 0.5, 0), ("chime", 4.7, 0.5, 7), ("whoosh", 6.4, 0.35), ("pop", 7.4, 0.5, 5),
            ("whoosh", 10.1, 0.35), ("tick", 10.8, 0.4), ("pop", 13.2, 0.5, 4), ("whoosh", 15.8, 0.35),
            ("pop", 16.4, 0.5, 6), ("riser", WOW_AT, 0.6), ("boom", WOW_AT, 0.6), ("sparkle", WOW_AT + 0.05, 0.5, 12),
            ("whoosh", 22.8, 0.35), ("pop", 23.6, 0.5, 9), ("whoosh", 25.5, 0.35), ("pop", 28.4, 0.5, 5),
            ("whoosh", QUESTION_AT - 0.1, 0.35), ("pop", QUESTION_AT + 0.05, 0.5, 7), ("chime", 36.0, 0.5, 12)]
