"""Maths 2026-12-28 voice reel: squares of repunits 11, 111, 1111 (Suraj voice, 42.4 s).
Facts: 11^2=121, 111^2=12321, 1111^2=1234321, 11111^2=123454321 (question), 111111111^2=12345678987654321.
Sentence cuts from silencedetect on the voice (matched to script lines, +-0.5 s)."""
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, YELLOW, GREEN, clamp, prog, ease, ease_out, ease_back, lerp)

assert 11**2 == 121 and 111**2 == 12321 and 1111**2 == 1234321 and 11111**2 == 123454321
assert 111111111**2 == 12345678987654321

TITLE = "11 × 11 = ?"
TAG = "ഒന്നുകളുടെ മാജിക്"
VOICE_END = 42.4
DURATION = 44.8
WOW_AT = 18.75
MUSIC_SEED = 5
QUESTION_AT = 31.6
QUESTION = "11111 × 11111 = ?"

CAPTIONS = [
    ("ഉത്തരം കണ്ടാൽ ഞെട്ടും!", 0.0, 3.4),
    ("11 × 11 = 121", 3.5, 6.2),
    ("111 × 111 = 12321", 6.7, 11.3),
    ("1111 × 1111 = 1234321", 11.9, 17.3),
    ("ശ്രദ്ധിച്ചോ?", 17.6, 18.7),
    ("1 2 3 4, പിന്നെ 3 2 1", 18.75, 22.5),
    ("കയറി, പിന്നെ തിരിച്ചിറങ്ങും", 23.0, 27.2),
    ("9 ഒന്നുകൾ വരെ ശരി", 27.6, 30.1),
    ("ഇനി നിങ്ങളുടെ ഊഴം", 30.1, 31.5),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 35.1, 36.5),
    ("2 കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ", 36.55, 40.6),
    ("ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ", 41.2, 44.4),
]

CX = W / 2
ROWS = [  # (y, left, right-parts, t_in, t_res)
    (470, "11 × 11 = ", [("121", GREEN)], 3.4, 5.0),
    (640, "111 × 111 = ", [("12321", GREEN)], 6.7, 9.2),
    (810, "1111 × 1111 = ", [("1234", ORANGE), ("321", CYAN)], 11.9, 15.0),
]


def hook(r, t):
    if t >= 3.9:
        return
    a = 1 if t < 0.001 else ease(prog(t, 0.1, 0.4)) * (1 - ease(prog(t, 3.4, 0.4)))
    pop = 1 if t < 0.001 else ease_back(prog(t, 0.2, 0.45))
    r.glow(CX, 640, 400, ORANGE, 0.28 * a)
    r.math_row([("11", ORANGE), (" × ", DIM), ("11", CYAN)], CX, 640, 170 * max(pop, 0.01), a)
    r.math_row([("= ?", WHITE)], CX, 860, 150 * max(pop, 0.01), a)


def rows(r, t):
    f = 1 - ease(prog(t, 30.9, 0.5))
    if t < 3.4 or f <= 0:
        return
    for i, (y, left, res, tin, tres) in enumerate(ROWS):
        if t < tin:
            continue
        a = ease(prog(t, tin, 0.4)) * f
        parts = [(left, DIM)]
        if t >= tres:
            s = ease_back(prog(t, tres, 0.45))
            parts += res
            r.glow(CX, y, 330, GREEN, 0.18 * min(s, 1) * f)
        else:
            parts += [("?", WHITE)]
        r.math_row(parts, CX, y, 80, a)
    if t >= WOW_AT:  # pattern glow on the 1234321 row
        g = 0.25 * (0.6 + 0.4 * ((t * 2) % 1)) * f * ease(prog(t, WOW_AT, 0.3))
        r.glow(CX, 810, 420, YELLOW, g)
    if t >= 27.6:
        a = ease(prog(t, 27.6, 0.4)) * f
        r.math_row([("111111111 × 111111111", DIM)], CX, 990, 46, a)
        if t >= 29.0:
            s = ease_back(prog(t, 29.0, 0.5))
            r.math_row([("= ", DIM), ("12345678987654321", GREEN)], CX, 1070, 52 * max(s, 0.01), a)


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    rows(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("whoosh", 3.3, 0.4), ("pop", 3.5, 0.6, 3), ("pop", 5.0, 0.7, 7),
          ("pop", 6.8, 0.6, 4), ("pop", 9.2, 0.7, 8), ("pop", 12.0, 0.6, 5), ("pop", 15.0, 0.7, 9),
          ("riser", WOW_AT - 1.0, 0.6), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
          ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", 27.5, 0.4), ("pop", 29.0, 0.7, 10),
          ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
          ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "11111 × 11111 = ? ഈ പാറ്റേൺ പിടികിട്ടിയോ? 🤯 #shorts"
CAPTION = """11 × 11 = 121
111 × 111 = 12321
1111 × 1111 = 1234321
ഈ പാറ്റേൺ പിടികിട്ടിയോ? 🤯

🧠 ഇനി നിങ്ങളുടെ ഊഴം: 11111 × 11111 = ? ഉത്തരം കമന്റ് ചെയ്യൂ 👇
ഇത് ആദ്യം പിടികിട്ടുന്ന 2 കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ.
ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ 🔔 @srj_edu_app"""
HASHTAGS = "#maths #mathtricks #malayalam #ganitham #psc #srjedu"
