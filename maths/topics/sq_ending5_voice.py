"""Maths 2026-12-30 voice reel: square of numbers ending in 5 (35x35=1225 via 3x4=12 then 25; ask 65x65=4225). Voice 37.12 s.
Cuts from silencedetect matched to script lines."""
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, YELLOW, GREEN, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

assert 35*35 == 1225 and 3*4 == 12 and 65*65 == 4225 and 6*7 == 42

TAG = "5-ൽ അവസാനിക്കുന്ന സംഖ്യ"
VOICE_END = 37.12
DURATION = 39.5
WOW_AT = 21.0
MUSIC_SEED = 5
QUESTION_AT = 26.7
QUESTION = "65 × 65 = ?"

CAPTIONS = [
    ("കാൽക്കുലേറ്റർ വേണ്ട!", 0.0, 2.9), ("പേപ്പർ വേണ്ട!", 3.55, 4.5), ("3 സെക്കൻഡ് മതി", 4.95, 6.5),
    ("എങ്ങനെ?", 7.25, 7.95), ("അവസാനത്തെ 5 മാറ്റിവെക്കൂ", 8.65, 10.5), ("3 മാത്രം നോക്കൂ", 11.06, 12.0),
    ("3 × അടുത്ത സംഖ്യ 4", 12.8, 15.5), ("3 × 4", 16.15, 16.6), ("12", 17.05, 17.38),
    ("പിന്നിൽ 25 എഴുതൂ", 18.15, 20.3), ("1225!", 21.05, 23.1), ("5-ൽ അവസാനിക്കുന്ന ഏത് സംഖ്യയും", 23.6, 25.85),
    ("നിങ്ങളുടെ ഊഴം", 26.7, 27.45), ("65 × 65 = ?", 28.0, 29.4), ("ഉത്തരം കമന്റ് ചെയ്യൂ", 30.05, 30.9),
    ("ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ", 31.6, 32.95), ("2 കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ", 33.45, 37.1),
]

CX = W / 2
L, R = CX - 190, CX + 190
YD = 860


def fade(t, a, b, f=0.35):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def pop(t, a):
    return max(ease_back(prog(t, a, 0.45)), 0.01) if t >= a else 0.01


def hook(r, t):
    a = 1 if t < 0.001 else fade(t, 0.1, 8.5)
    if a <= 0:
        return
    p = 1 if t < 0.001 else max(ease_back(prog(t, 0.2, 0.45)), 0.01)
    r.glow(CX, 640, 400, ORANGE, 0.28 * a)
    r.math_row([("35", ORANGE), (" × ", DIM), ("35", CYAN)], CX, 640, 150 * p, a)
    r.math_row([("= ?", WHITE)], CX, 860, 150 * p, a)


def steps(r, t):
    f = fade(t, 8.6, 26.3, 0.5)
    if f <= 0:
        return
    r.math_row([("35 × 35", DIM)], CX, 420, 70, f)
    # split digits
    r.math_row([("3", ORANGE)], L, YD, 200 * pop(t, 8.62), f)
    r.math_row([("5", CYAN)], R, YD, 200 * pop(t, 8.62), f * (1 - 0.65 * ease(prog(t, 10.5, 0.5))))
    if t >= 12.75:
        r.math_row([("3", ORANGE), (" × ", DIM), ("4", YELLOW)], CX, 640, 100, f * ease(prog(t, 12.75, 0.4)))
    if 17.0 <= t < 18.1:
        r.math_row([("= ", DIM), ("12", YELLOW)], CX, 1030, 130 * pop(t, 17.0), f)
    if t >= 18.15:
        r.math_row([("12", YELLOW)], L, 1030, 150, f)
        r.math_row([("25", CYAN)], R, 1030, 150 * pop(t, 18.4), f)
    if t >= WOW_AT:
        s = pop(t, WOW_AT)
        r.glow(CX, 1180, 330, GREEN, 0.2 * min(s, 1) * f)
        r.math_row([("= ", DIM), ("1225", GREEN)], CX, 1180, 150 * s, f)


def flash(r, t):
    if WOW_AT <= t < WOW_AT + 0.6:
        r.flash(0.4 * (1 - ease_out(prog(t, WOW_AT, 0.5))))


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t); steps(r, t); flash(r, t); end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    return [("pop", 0.2, 0.8, 0), ("whoosh", 8.5, 0.4), ("pop", 8.65, 0.6, 3), ("pop", 10.6, 0.5, 5),
            ("pop", 12.8, 0.6, 5), ("pop", 17.0, 0.7, 7), ("pop", 18.4, 0.6, 9), ("riser", WOW_AT - 1.0, 0.6),
            ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12), ("chime", WOW_AT + 0.1, 0.7, 12),
            ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7), ("chime", QUESTION_AT + 0.6, 0.5, 12),
            ("chime", VOICE_END + 0.1, 0.6, 7)]
