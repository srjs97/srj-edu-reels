"""Science voice reel (Suraj's Malayalam voice, 40.1 s): why stomach acid does not digest the stomach.
Facts: gastric HCl pH ~1.5-2 (dissolves zinc); mucus + bicarbonate layer protects lining; surface cells renewed every ~3-4 days;
damaged barrier -> ulcers (H. pylori / NSAIDs not claimed). Scene cuts from silencedetect, +-0.4 s."""
import math, random
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, YELLOW, GREEN, PINK, VIOLET, clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

TAG = "വയറും ആസിഡും"
DURATION = 40.3
WOW_AT = 22.2
MUSIC_SEED = 5
QUESTION_AT = 37.5
QUESTION = "ഇത് അറിയാത്ത 2 പേരെ ടാഗ് ചെയ്യൂ"

CAPTIONS = [
    ("വയറ്റിലെ ആസിഡ് സിങ്ക് പോലും അലിയിക്കും!", 0.0, 3.5),
    ("പിന്നെ വയറിനെ അലിയിക്കാത്തത് എന്തുകൊണ്ട്?", 4.1, 7.0),
    ("വയറ്റിൽ ഹൈഡ്രോക്ലോറിക് ആസിഡ്", 7.6, 9.4),
    ("ശക്തി വളരെ കൂടുതൽ", 10.0, 11.4),
    ("എന്നിട്ടും വയറിന് ഒന്നും സംഭവിക്കുന്നില്ല", 11.9, 13.6),
    ("കാരണം കട്ടിയുള്ള ഒരു മ്യൂക്കസ് പാളി", 14.2, 18.0),
    ("ആസിഡിനെ കോശങ്ങളിൽ തൊടാൻ അനുവദിക്കില്ല", 18.5, 21.6),
    ("ഇനിയാണ് അത്ഭുതം!", 22.2, 23.0),
    ("ഓരോ 3-4 ദിവസത്തിലും കോശങ്ങൾ പുതുതാകുന്നു", 23.4, 27.5),
    ("ഈ ആഴ്ച നിങ്ങളുടെ വയറിന്റെ ഉൾഭാഗം പുതിയത്!", 28.3, 31.4),
    ("പാളി കേടായാൽ അൾസർ വരാം", 31.8, 34.1),
    ("ഇത് അറിയാത്ത 2 കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ", 34.7, 37.0),
]

rnd = random.Random(7)
DROPS = [(rnd.uniform(-1, 1), rnd.uniform(0, 1), rnd.uniform(0.6, 1.4)) for _ in range(14)]


def stomach(r, cx, cy, a, glow_col=ORANGE, k=1.0):
    r.glow(cx, cy, 420 * k, glow_col, 0.35 * a)
    r.circle(cx, cy, 250 * k, (0.55, 0.22, 0.25), a * 0.95)
    r.circle(cx + 90 * k, cy - 110 * k, 170 * k, (0.55, 0.22, 0.25), a * 0.95)
    r.circle(cx - 60 * k, cy + 20 * k, 215 * k, (0.75, 0.33, 0.35), a * 0.9)


def visuals(r, t):
    cx = W / 2
    # 0-7.1: acid dissolves zinc
    if t < 7.4:
        a = ease(prog(t, 0, 0.3)) * (1 - ease(prog(t, 7.0, 0.4)))
        r.glow(cx, 700, 450, GREEN, 0.3 * a)
        r.rect(cx - 220, 520, 440, 420, CYAN, 0.18 * a, r=40)
        r.rect(cx - 220, 640, 440, 300, GREEN, 0.35 * a, r=40)
        z = max(0.0, 1 - ease(prog(t, 1.0, 2.4)))
        r.rect(cx - 90, 720, 180 * max(z, 0.02), 150 * max(z, 0.02), (0.75, 0.78, 0.85), a * (0.2 + z * 0.8), r=20)
        for i, (dx, ph, s) in enumerate(DROPS):
            q = (t * 0.5 * s + ph) % 1.0
            r.circle(cx + dx * 170, 930 - q * 260, 8 + 6 * (i % 3), WHITE, a * 0.5 * (1 - q))
        r.text("Zn", cx, 1090, 110, WHITE, a * ease(prog(t, 0.8, 0.4)), "Inter", bold=True)
        r.text("pH 1.5 - 2", cx, 1220, 80, YELLOW, a * ease(prog(t, 2.0, 0.4)), "Inter", bold=True)
        if t >= 4.1:
            r.text("?", cx, 330, 220 * max(ease_back(prog(t, 4.2, 0.5)), 0.01), ORANGE, a, "Inter", bold=True)
    # 7.4-13.8 stomach + acid
    if 7.2 <= t < 14.0:
        a = ease(prog(t, 7.3, 0.4)) * (1 - ease(prog(t, 13.6, 0.4)))
        pulse = 1 + 0.03 * math.sin(t * 4)
        stomach(r, cx, 700, a, ORANGE, pulse)
        mtext(r, "ഹൈഡ്രോക്ലോറിക് ആസിഡ്", cx, 1120, 54, YELLOW, a * ease(prog(t, 7.7, 0.4)), maxw=900)
        if t >= 10.0:
            r.text("HCl", cx, 1240, 120, PINK, a * ease(prog(t, 10.0, 0.4)), "Inter", bold=True)
        if t >= 11.9:
            mtext(r, "ഒന്നും സംഭവിക്കുന്നില്ല!", cx, 330, 58, WHITE, a * ease(prog(t, 11.9, 0.4)), maxw=900)
    # 14-22 mucus shield
    if 13.9 <= t < 22.4:
        a = ease(prog(t, 14.0, 0.4)) * (1 - ease(prog(t, 22.0, 0.4)))
        wy = 900
        r.rect(0, wy + 70, W, 400, (0.75, 0.33, 0.35), a * 0.9)
        m = ease_out(prog(t, 14.4, 1.2))
        r.rect(0, wy - 30 * m, W, 100 * m, GREEN, a * 0.55)
        for i, (dx, ph, s) in enumerate(DROPS):
            q = (t * 0.45 * s + ph) % 1.0
            x = cx + dx * 400
            if t < 18.5:
                y = 380 + q * (wy - 380 - 20)
                r.circle(x, y, 18, PINK, a * 0.9)
            else:
                y = 380 + q * (wy - 60 - 380)
                r.circle(x, y, 18, PINK, a * 0.9 * (1 - ease(prog(q, 0.85, 0.15))))
        mtext(r, "മ്യൂക്കസ് പാളി", cx, 1130, 60, GREEN, a * ease(prog(t, 15.0, 0.4)), maxw=900)
        mtext(r, "ആസിഡ്", cx, 300, 50, PINK, a, maxw=900)
    # 22.2-31.6 cells renewal
    if 22.1 <= t < 31.8:
        a = ease(prog(t, 22.2, 0.3)) * (1 - ease(prog(t, 31.4, 0.4)))
        r.glow(cx, 640, 420, VIOLET, 0.3 * a)
        for gy in range(5):
            for gx in range(6):
                x = 170 + gx * 148
                y = 380 + gy * 148
                ph = prog(t, 23.6 + (gx + gy) * 0.35, 0.5)
                col = (0.4, 0.85, 0.5) if ph > 0.5 else (0.7, 0.5, 0.45)
                r.circle(x, y, 56 * (1 - 0.15 * math.sin(ph * math.pi)), col, a * 0.9)
        if t >= 23.4:
            r.text("3-4", cx, 1180, 150, YELLOW, a * ease(prog(t, 23.4, 0.4)), "Inter", bold=True)
            mtext(r, "ദിവസം", cx, 1290, 50, DIM, a * ease(prog(t, 23.6, 0.4)))
    # 31.7-34.4 ulcer
    if 31.6 <= t < 34.6:
        a = ease(prog(t, 31.7, 0.3)) * (1 - ease(prog(t, 34.2, 0.4)))
        r.rect(0, 860, W, 400, (0.75, 0.33, 0.35), a * 0.9)
        r.rect(0, 800, W, 80, GREEN, a * 0.55 * (1 - 0.8 * ease(prog(t, 32.0, 1.0))))
        hole = ease_out(prog(t, 32.4, 1.0))
        r.circle(cx, 900, 150 * hole, (0.35, 0.05, 0.08), a)
        r.glow(cx, 900, 300 * hole, PINK, 0.4 * a)
        mtext(r, "അൾസർ", cx, 560, 100, PINK, a * ease(prog(t, 32.4, 0.4)))
    # 34.6-37.4 tag
    if 34.5 <= t < 37.5:
        a = ease(prog(t, 34.6, 0.3)) * (1 - ease(prog(t, 37.1, 0.4)))
        r.glow(cx, 700, 380, YELLOW, 0.35 * a)
        stomach(r, cx, 700, a * 0.9, ORANGE, 0.8)
        r.text("2", cx, 520, 220 * max(ease_back(prog(t, 34.8, 0.5)), 0.01), YELLOW, a, "Inter", bold=True)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    return [("pop", 0.2, 0.5, 0), ("whoosh", 4.1, 0.35), ("pop", 4.3, 0.5, 5), ("whoosh", 7.3, 0.35), ("chime", 10.0, 0.5, 7),
            ("whoosh", 14.0, 0.35), ("click", 18.5, 0.4), ("riser", WOW_AT - 0.1, 0.6), ("sparkle", WOW_AT + 0.05, 0.5, 12),
            ("pop", 23.5, 0.5, 9), ("whoosh", 31.7, 0.35), ("boom", 32.4, 0.5), ("whoosh", 34.5, 0.35),
            ("pop", QUESTION_AT + 0.05, 0.5, 7), ("chime", 38.5, 0.5, 12)]


YT_TITLE = "വയറ്റിലെ ആസിഡ് വയറിനെ അലിയിക്കാത്തത് എന്തുകൊണ്ട്? 🤯 #shorts"
CAPTION_FB = ("വയറ്റിലെ ആസിഡിന് സിങ്ക് പോലും അലിയിക്കാം, പിന്നെ വയറിനെ അലിയിക്കാത്തത് എന്തുകൊണ്ട്? 🤯 "
              "ഉത്തരം റീലിൽ! ഓരോ 3-4 ദിവസത്തിലും നിങ്ങളുടെ വയറിന്റെ ഉൾഭാഗം പുതിയതാകും. "
              "ഇത് അറിയാത്ത 2 കൂട്ടുകാരെ കമന്റിൽ ടാഗ് ചെയ്യൂ 👇\n\n#SRJEduApp #Science #Stomach")
CAPTION_IG = CAPTION_FB
