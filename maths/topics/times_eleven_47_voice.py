"""Maths 2026-12-29 voice reel: multiply by 11 trick (35x11=385, 47x11=517 with carry; ask 64x11=704). Suraj voice 50.85 s.
Cuts from silencedetect on the voice matched to script lines (+-0.4 s)."""
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, YELLOW, GREEN, clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

assert 35*11 == 385 and 47*11 == 517 and 64*11 == 704

TAG = "പതിനൊന്നിന്റെ കുറുക്കുവഴി"
VOICE_END = 50.85
DURATION = 53.4
WOW_AT = 40.75
MUSIC_SEED = 11
QUESTION_AT = 44.55
QUESTION = "64 × 11 = ?"

CAPTIONS = [
    ("3 സെക്കൻഡിൽ പറയാമോ?", 0.0, 2.3), ("കാൽക്കുലേറ്റർ വേണ്ട!", 2.75, 4.4),
    ("ഒരു രഹസ്യം ഉണ്ട്", 5.05, 7.0), ("ഏത് 2 അക്ക സംഖ്യയും ഇങ്ങനെ", 7.65, 11.1),
    ("35 എടുക്കാം", 11.97, 12.6), ("3 + 5 = 8", 13.25, 15.1), ("8 നടുവിൽ വെക്കൂ", 15.72, 17.55),
    ("3  8  5", 18.15, 20.0), ("385!", 20.1, 20.9), ("ശരിയാണോ എന്ന് നോക്കാം", 21.6, 25.1),
    ("ഇനി 47", 26.0, 27.1), ("4 + 7 = 11", 27.85, 29.5), ("നടുവിൽ 2 അക്കം പറ്റില്ലല്ലോ?", 30.1, 31.8),
    ("ട്വിസ്റ്റ്!", 32.6, 33.45), ("1 നടുവിൽ, 1 നാലിനോട് കൂട്ടൂ", 34.1, 37.6),
    ("5   1   7", 38.15, 40.2), ("517!", 40.8, 42.55), ("ഇതാണ് ഉത്തരം", 43.25, 43.95),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 48.4, 50.6), ("ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ", 50.95, 53.2),
]

CX = W / 2
L, R = CX - 190, CX + 190
YD = 860


def fade(t, a, b, f=0.35):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def pop(t, a):
    return max(ease_back(prog(t, a, 0.45)), 0.01) if t >= a else 0.01


def hook(r, t):
    a = 1 if t < 0.001 else fade(t, 0.1, 5.1)
    if a <= 0:
        return
    p = 1 if t < 0.001 else max(ease_back(prog(t, 0.2, 0.45)), 0.01)
    r.glow(CX, 640, 400, ORANGE, 0.28 * a)
    r.math_row([("47", ORANGE), (" × ", DIM), ("11", CYAN)], CX, 640, 170 * p, a)
    r.math_row([("= ?", WHITE)], CX, 860, 150 * p, a)


def secret(r, t):
    a = fade(t, 5.05, 11.7)
    if a > 0:
        mtext(r, "ഒരു രഹസ്യം", CX, 560, 100, YELLOW, a * (1 - ease(prog(t, 7.2, 0.4))))
        mtext(r, "ഏത് 2 അക്ക സംഖ്യയും", CX, 700, 62, WHITE, a * ease(prog(t, 7.7, 0.4)))
        r.math_row([("× 11", CYAN)], CX, 860, 150 * pop(t, 8.0), a * ease(prog(t, 8.0, 0.3)))


def example35(r, t):
    f = fade(t, 11.96, 25.9, 0.5)
    if f <= 0:
        return
    r.math_row([("35", ORANGE), (" × ", DIM), ("11", CYAN)], CX, 470, 110 * pop(t, 11.96), f)
    if t >= 13.24:
        r.math_row([("3", ORANGE), (" + ", DIM), ("5", ORANGE), (" = ", DIM), ("8", YELLOW)], CX, 640, 90, f * ease(prog(t, 13.24, 0.4)))
    if t >= 15.7:
        a = f * ease(prog(t, 15.7, 0.3))
        r.math_row([("3", ORANGE)], L, YD, 200, a)
        r.math_row([("5", ORANGE)], R, YD, 200, a)
        k = ease(prog(t, 16.2, 1.0))
        r.math_row([("8", YELLOW)], CX, lerp(640, YD, k), lerp(90, 200, k), a * (1 if t >= 16.2 else 0))
    if t >= 20.08:
        s = pop(t, 20.08)
        r.glow(CX, 1030, 330, GREEN, 0.2 * min(s, 1) * f)
        r.math_row([("= ", DIM), ("385", GREEN)], CX, 1030, 130 * s, f)
    if t >= 22.85:
        r.math_row([("35 × 11 = 385", DIM)], CX, 1180, 52, f * ease(prog(t, 22.85, 0.4)))


def example47(r, t):
    f = fade(t, 26.0, 44.3, 0.45)
    if f <= 0:
        return
    r.math_row([("47", ORANGE), (" × ", DIM), ("11", CYAN)], CX, 470, 110 * pop(t, 26.0), f)
    if t >= 27.84:
        r.math_row([("4", ORANGE), (" + ", DIM), ("7", ORANGE), (" = ", DIM), ("11", YELLOW)], CX, 640, 90, f * ease(prog(t, 27.84, 0.4)))
        four, seven = ("4" if t < 36.0 else "5"), "7"
        pa = pop(t, 36.0) if t >= 36.0 else 1.0
        r.math_row([(four, ORANGE)], L, YD, 200 * max(min(pa, 1.15), 0.01), f)
        r.math_row([(seven, ORANGE)], R, YD, 200 * (pop(t, 39.97) if 39.97 <= t < 40.5 else 1), f)
    if t >= 30.08 and t < 34.08:
        r.math_row([("11", YELLOW)], CX, YD, 160 * pop(t, 30.08), f)
        if t >= 30.4:
            mtext(r, "നടുവിൽ 2 അക്കം പറ്റില്ല!", CX, 1030, 52, YELLOW, f * ease(prog(t, 30.4, 0.4)) * (1 - ease(prog(t, 33.6, 0.4))))
    if t >= 34.08:
        r.math_row([("1", YELLOW)], CX, YD, 200, f)
        k = ease(prog(t, 34.1, 1.7))
        if k < 1:
            r.math_row([("1", CYAN)], lerp(CX + 60, L + 40, k), lerp(YD - 10, YD - 130, math_arc(k)), 130, f)
        if t >= 36.0:
            mtext(r, "5   1   7", CX, 1030, 60, WHITE, f * ease(prog(t, 38.1, 0.4)) * (1 - ease(prog(t, 40.3, 0.3))))
    if t >= 38.75:
        r.glow(L, YD, 150, ORANGE, 0.25 * (1 - ease(prog(t, 38.75, 0.5))))
        r.glow(CX, YD, 150, YELLOW, 0.25 * (1 - ease(prog(t, 39.4, 0.5))) * (t >= 39.4))
        r.glow(R, YD, 150, ORANGE, 0.25 * (1 - ease(prog(t, 39.97, 0.5))) * (t >= 39.97))
    if t >= 40.75:
        s = pop(t, 40.75)
        r.glow(CX, 1030, 330, GREEN, 0.2 * min(s, 1) * f)
        r.math_row([("= ", DIM), ("517", GREEN)], CX, 1030, 130 * s, f)


def math_arc(k):
    return k


def flash35(r, t):
    if 20.08 <= t < 20.7:
        r.flash(0.4 * (1 - ease_out(prog(t, 20.08, 0.5))))


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t); secret(r, t); example35(r, t); flash35(r, t); example47(r, t); end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("whoosh", 4.9, 0.4), ("pop", 8.0, 0.7, 3), ("whoosh", 11.9, 0.4),
          ("pop", 12.0, 0.6, 4), ("pop", 13.3, 0.6, 7), ("pop", 15.8, 0.6, 5), ("whoosh", 16.3, 0.4),
          ("riser", 19.2, 0.6), ("boom", 20.08, 0.8), ("sparkle", 20.13, 0.55, 12), ("whoosh", 25.9, 0.4),
          ("pop", 26.1, 0.6, 4), ("pop", 27.9, 0.6, 7), ("pop", 30.1, 0.7, 2), ("pop", 32.6, 0.7, 9),
          ("whoosh", 34.2, 0.4), ("pop", 36.0, 0.6, 5), ("pop", 38.75, 0.6, 3), ("pop", 39.4, 0.6, 5), ("pop", 39.97, 0.6, 7),
          ("riser", WOW_AT - 1.0, 0.6), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
          ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
          ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev
