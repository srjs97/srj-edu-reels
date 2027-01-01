"""Maths 2027-01-01 voice reel: successive discounts 20%+20% = 36% (not 40%); shortcut a+b-ab/100; ask 30%+20% (=44%). Suraj voice 43.47 s.
Cuts from silencedetect + syllable-weight DP over script lines (+-0.4 s)."""
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, YELLOW, GREEN, clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

assert 100*.8*.8 == 64.0 and 20+20-20*20/100 == 36 and 30+20-30*20/100 == 44

TAG = "തുടർച്ചയായ കിഴിവ്"
VOICE_END = 43.47
DURATION = 46.0
WOW_AT = 29.07
MUSIC_SEED = 5
QUESTION_AT = 30.95
QUESTION = "30% + 20% = ?"

CAPTIONS = [
    ("100 രൂപ, 20% + 20% കിഴിവ്", 0.0, 4.5), ("ആകെ 40% ആണോ?", 4.8, 6.6), ("അല്ല! പി എസ് സി ചതിക്കും", 7.05, 9.1),
    ("ആദ്യം 100 ൽ നിന്ന് 80", 9.5, 11.2), ("പിന്നെ 80 ൽ നിന്ന് 64", 11.55, 13.4), ("വില 64", 13.65, 14.7),
    ("ആകെ കിഴിവ് 36% മാത്രം!", 15.1, 17.45), ("കുറുക്കുവഴി", 17.75, 18.8), ("രണ്ട് കിഴിവും കൂട്ടൂ", 19.1, 20.1),
    ("20 + 20 = 40", 20.4, 21.05), ("ഗുണനഫലം നൂറു കൊണ്ട് ഹരിച്ച് കുറയ്ക്കൂ", 21.3, 25.3),
    ("20 ഗുണം 20, നൂറിൽ ഹരിച്ചാൽ 4", 25.65, 28.75), ("40 - 4 = 36!", 29.1, 30.05), ("നിങ്ങളുടെ ഊഴം!", 30.3, 30.7),
    ("30% + 20% കിഴിവ് ആയാൽ?", 31.0, 35.35), ("ഉത്തരം കമന്റ് ചെയ്യൂ", 35.75, 36.8),
    ("ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ", 37.05, 39.35), ("2 കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ", 39.9, 43.4),
]

CX = W / 2


def fade(t, a, b, f=0.35):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def pop(t, a):
    return max(ease_back(prog(t, a, 0.45)), 0.01) if t >= a else 0.01


def hook(r, t):
    a = 1 if t < 0.001 else fade(t, 0.1, 4.7)
    if a <= 0:
        return
    p = 1 if t < 0.001 else max(ease_back(prog(t, 0.2, 0.45)), 0.01)
    r.glow(CX, 640, 400, ORANGE, 0.28 * a)
    r.math_row([("20%", ORANGE), (" + ", DIM), ("20%", CYAN)], CX, 640, 150 * p, a)
    r.math_row([("= 40% ?", WHITE)], CX, 860, 130 * p, a)


def trap(r, t):
    a = fade(t, 4.78, 9.3)
    if a > 0:
        r.math_row([("40% ?", DIM)], CX, 560, 120, a * (1 - ease(prog(t, 7.0, 0.4))))
        mtext(r, "അല്ല!", CX, 760, 150, YELLOW, a * ease(prog(t, 7.01, 0.3)))


def steps(r, t):
    f = fade(t, 9.4, 17.5, 0.4)
    if f <= 0:
        return
    r.math_row([("100", WHITE)], CX, 470, 110 * pop(t, 9.4), f)
    if t >= 9.47:
        r.math_row([("- 20% = ", DIM), ("80", ORANGE)], CX, 640, 90, f * ease(prog(t, 9.47, 0.4)))
    if t >= 11.5:
        r.math_row([("80 - 20% = ", DIM), ("64", CYAN)], CX, 800, 90, f * ease(prog(t, 11.5, 0.4)))
    if t >= 15.07:
        s = pop(t, 15.07)
        r.glow(CX, 1030, 330, GREEN, 0.2 * min(s, 1) * f)
        r.math_row([("36%", GREEN), (" മാത്രം", DIM)] if False else [("= ", DIM), ("36%", GREEN)], CX, 1030, 130 * s, f)


def shortcut(r, t):
    f = fade(t, 17.7, 30.9, 0.45)
    if f <= 0:
        return
    mtext(r, "കുറുക്കുവഴി", CX, 420, 80, YELLOW, f * ease(prog(t, 17.7, 0.4)))
    if t >= 19.06:
        r.math_row([("20", ORANGE), (" + ", DIM), ("20", CYAN), (" = ", DIM), ("40", YELLOW)], CX, 600, 90 * pop(t, 19.06), f)
    if t >= 21.28:
        r.math_row([("40", YELLOW), (" - ", DIM), ("(20 x 20 / 100)", CYAN)], CX, 780, 66, f * ease(prog(t, 21.28, 0.5)))
    if t >= 25.62:
        r.math_row([("20 x 20 / 100 = ", DIM), ("4", ORANGE)], CX, 940, 70, f * ease(prog(t, 25.62, 0.5)))
    if t >= WOW_AT:
        s = pop(t, WOW_AT)
        r.glow(CX, 1120, 330, GREEN, 0.2 * min(s, 1) * f)
        r.math_row([("40 - 4 = ", DIM), ("36", GREEN)], CX, 1120, 120 * s, f)


def flash(r, t):
    for t0 in (15.07, WOW_AT):
        if t0 <= t < t0 + 0.6:
            r.flash(0.4 * (1 - ease_out(prog(t, t0, 0.5))))


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t); trap(r, t); steps(r, t); shortcut(r, t); flash(r, t); end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    return [("pop", 0.2, 0.8, 0), ("whoosh", 4.6, 0.4), ("pop", 4.85, 0.6, 3), ("boom", 7.01, 0.6), ("whoosh", 9.3, 0.4),
            ("pop", 9.5, 0.6, 4), ("pop", 9.6, 0.6, 7), ("pop", 11.55, 0.6, 5), ("riser", 14.0, 0.5), ("boom", 15.07, 0.7),
            ("sparkle", 15.12, 0.5, 12), ("whoosh", 17.6, 0.4), ("pop", 17.8, 0.6, 3), ("pop", 19.1, 0.6, 7),
            ("pop", 21.3, 0.6, 5), ("pop", 25.65, 0.6, 7), ("riser", WOW_AT - 1.0, 0.6), ("boom", WOW_AT, 0.8),
            ("sparkle", WOW_AT + 0.05, 0.55, 12), ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", QUESTION_AT - 0.1, 0.4),
            ("pop", QUESTION_AT + 0.05, 0.6, 7), ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
