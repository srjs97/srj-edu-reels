"""Maths 2027-01-01 voice reel: two-digit x 11 (34x11=374, 67x11=737 with carry; ask 53x11=583). Suraj voice 40.85 s.
Cuts from silencedetect on the voice matched to script lines (+-0.4 s)."""
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, YELLOW, GREEN, clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

assert 34*11 == 374 and 67*11 == 737 and 53*11 == 583

TAG = "പതിനൊന്നിന്റെ കുറുക്കുവഴി"
VOICE_END = 40.85
DURATION = 43.4
WOW_AT = 26.96
MUSIC_SEED = 11
QUESTION_AT = 30.76
QUESTION = "53 × 11 = ?"

CAPTIONS = [
    ("കാൽക്കുലേറ്റർ വേണോ?", 0.0, 2.45), ("വേണ്ട! 3 സെക്കൻഡ് മതി", 3.12, 4.8),
    ("അക്കങ്ങൾക്കിടയിൽ തുക", 5.6, 8.0), ("3 + 4 = 7", 8.7, 10.05), ("7 നടുവിൽ വെക്കൂ", 10.8, 12.7),
    ("374!", 13.2, 14.4), ("ഇനി 67", 14.95, 16.3), ("6 + 7 = 13", 17.05, 18.6), ("ട്വിസ്റ്റ്!", 19.1, 20.25),
    ("1 ആദ്യ അക്കത്തോട് കൂട്ടൂ", 20.75, 24.0), ("7   3   7", 24.5, 26.9), ("737!", 27.0, 28.5),
    ("നിങ്ങളുടെ ഊഴം!", 29.4, 30.7), ("53-നെ 11 കൊണ്ട് ഗുണിച്ചാൽ?", 30.8, 32.85),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 33.35, 34.0), ("ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ", 34.7, 36.2),
    ("2 കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ", 36.85, 39.5),
]

CX = W / 2
L, R = CX - 190, CX + 190
YD = 860


def fade(t, a, b, f=0.35):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def pop(t, a):
    return max(ease_back(prog(t, a, 0.45)), 0.01) if t >= a else 0.01


def hook(r, t):
    a = 1 if t < 0.001 else fade(t, 0.1, 3.0)
    if a <= 0:
        return
    p = 1 if t < 0.001 else max(ease_back(prog(t, 0.2, 0.45)), 0.01)
    r.glow(CX, 640, 400, ORANGE, 0.28 * a)
    r.math_row([("34", ORANGE), (" × ", DIM), ("11", CYAN)], CX, 640, 170 * p, a)
    r.math_row([("= ?", WHITE)], CX, 860, 150 * p, a)


def secret(r, t):
    a = fade(t, 3.12, 5.5)
    if a > 0:
        mtext(r, "കാൽക്കുലേറ്റർ വേണ്ട!", CX, 600, 80, YELLOW, a)
        mtext(r, "3 സെക്കൻഡ് മതി", CX, 760, 72, WHITE, a * ease(prog(t, 3.6, 0.4)))


def ex1(r, t):
    f = fade(t, 5.57, 14.75, 0.4)
    if f <= 0:
        return
    r.math_row([("34", ORANGE), (" × ", DIM), ("11", CYAN)], CX, 470, 110 * pop(t, 5.57), f)
    if t >= 8.64:
        r.math_row([("3", ORANGE), (" + ", DIM), ("4", ORANGE), (" = ", DIM), ("7", YELLOW)], CX, 640, 90, f * ease(prog(t, 8.64, 0.4)))
    if t >= 10.79:
        a = f * ease(prog(t, 10.79, 0.3))
        r.math_row([("3", ORANGE)], L, YD, 200, a)
        r.math_row([("4", ORANGE)], R, YD, 200, a)
        k = ease(prog(t, 11.3, 1.0))
        r.math_row([("7", YELLOW)], CX, lerp(640, YD, k), lerp(90, 200, k), a * (1 if t >= 11.3 else 0))
    if t >= 13.15:
        s = pop(t, 13.15)
        r.glow(CX, 1030, 330, GREEN, 0.2 * min(s, 1) * f)
        r.math_row([("= ", DIM), ("374", GREEN)], CX, 1030, 130 * s, f)


def ex2(r, t):
    f = fade(t, 14.9, 30.6, 0.45)
    if f <= 0:
        return
    r.math_row([("67", ORANGE), (" × ", DIM), ("11", CYAN)], CX, 470, 110 * pop(t, 14.9), f)
    if t >= 17.02:
        r.math_row([("6", ORANGE), (" + ", DIM), ("7", ORANGE), (" = ", DIM), ("13", YELLOW)], CX, 640, 90, f * ease(prog(t, 17.02, 0.4)))
    if 19.1 <= t < 20.7:
        mtext(r, "13 പത്തിനു മുകളിൽ!", CX, 1030, 56, YELLOW, f * ease(prog(t, 19.1, 0.4)) * (1 - ease(prog(t, 20.3, 0.4))))
    if t >= 20.72:
        a = f * ease(prog(t, 20.72, 0.3))
        six = "6" if t < 23.0 else "7"
        pa = pop(t, 23.0) if t >= 23.0 else 1.0
        r.math_row([(six, ORANGE)], L, YD, 200 * max(min(pa, 1.15), 0.01), a)
        r.math_row([("7", ORANGE)], R, YD, 200, a)
        r.math_row([("3", YELLOW)], CX, YD, 200 * pop(t, 21.3), a * (1 if t >= 21.3 else 0))
        k = ease(prog(t, 21.9, 1.1))
        if 21.9 <= t < 23.0:
            r.math_row([("1", CYAN)], lerp(CX + 60, L + 40, k), lerp(YD - 10, YD - 130, k), 130, f)
    if t >= 24.5:
        r.glow(L, YD, 150, ORANGE, 0.25 * (1 - ease(prog(t, 24.5, 0.5))))
        r.glow(CX, YD, 150, YELLOW, 0.25 * (1 - ease(prog(t, 25.3, 0.5))) * (t >= 25.3))
        r.glow(R, YD, 150, ORANGE, 0.25 * (1 - ease(prog(t, 26.15, 0.5))) * (t >= 26.15))
    if t >= WOW_AT:
        s = pop(t, WOW_AT)
        r.glow(CX, 1030, 330, GREEN, 0.2 * min(s, 1) * f)
        r.math_row([("= ", DIM), ("737", GREEN)], CX, 1030, 130 * s, f)


def flash(r, t):
    for t0 in (13.15, WOW_AT):
        if t0 <= t < t0 + 0.6:
            r.flash(0.4 * (1 - ease_out(prog(t, t0, 0.5))))


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t); secret(r, t); ex1(r, t); ex2(r, t); flash(r, t); end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    return [("pop", 0.2, 0.8, 0), ("whoosh", 3.0, 0.4), ("pop", 3.7, 0.6, 3), ("whoosh", 5.5, 0.4),
            ("pop", 5.6, 0.6, 4), ("pop", 8.7, 0.6, 7), ("pop", 10.85, 0.6, 5), ("whoosh", 11.3, 0.4),
            ("riser", 12.2, 0.5), ("boom", 13.15, 0.7), ("sparkle", 13.2, 0.5, 12), ("whoosh", 14.8, 0.4),
            ("pop", 14.95, 0.6, 4), ("pop", 17.1, 0.6, 7), ("pop", 19.2, 0.7, 2), ("pop", 20.8, 0.6, 5),
            ("pop", 21.3, 0.6, 7), ("whoosh", 21.9, 0.4), ("pop", 24.5, 0.6, 3), ("pop", 25.3, 0.6, 5), ("pop", 26.15, 0.6, 7),
            ("riser", WOW_AT - 1.0, 0.6), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
            ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
            ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
