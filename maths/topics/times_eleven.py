"""Topic 26: multiply by 11 trick (Malayalam voice-over, Suraj's voice, 2026-12-16).

Facts checked in Python: 72 x 11 = 792 (7, 7+2=9, 2); 85 x 11 = 935 (8+5=13, carry 1: 8+1=9, 3, 5);
47 x 11 = 517 (question; 4+7=11, carry 1: 5, 1, 7).
Scene timings: silencedetect on the recorded voice; sentence ends estimated by syllable weight (+-2 s).
"""
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET,
                          clamp, prog, ease, ease_out, ease_back, lerp)

assert 72 * 11 == 792 and 85 * 11 == 935 and 47 * 11 == 517 and 7 + 2 == 9 and 8 + 5 == 13

TITLE = "72 × 11 = ?"
TAG = "11 കൊണ്ട് ഗുണിക്കാൻ"
VOICE_END = 46.4
DURATION = 48.9
WOW_AT = 18.0
MUSIC_SEED = 2
QUESTION_AT = 39.96
QUESTION = "47 × 11 = ?"

CAPTIONS = [
    ("72 × 11, കാൽക്കുലേറ്റർ ഇല്ലാതെ?", 0.0, 4.05),
    ("ഒരു സെക്കൻഡ് മതി, പി എസ് സി-ക്കും ഉപകാരം", 4.5, 8.5),
    ("അക്കങ്ങൾ അകറ്റി എഴുതുക", 9.0, 11.3),
    ("7-ഉം 2-ഉം ആണ് അക്കങ്ങൾ", 11.4, 13.7),
    ("രണ്ടും കൂട്ടി നടുവിൽ എഴുതുക", 14.0, 17.4),
    ("ഉത്തരം 792!", 17.9, 20.0),
    ("85 × 11 നോക്കാം", 20.5, 22.9),
    ("8 + 5 = 13, ഒന്ന് മുന്നിലേക്ക്", 23.0, 26.0),
    ("13-ലെ 1 ആദ്യ അക്കത്തോട് ചേർക്കുക", 26.7, 31.5),
    ("ഉത്തരം 935!", 31.6, 34.0),
    ("ഏത് രണ്ടക്ക സംഖ്യയ്ക്കും ഇത് മതി", 34.8, 39.5),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 40.2, 42.9),
    ("ലൈക്ക്, ഷെയർ, ഫോളോ ചെയ്യൂ", 43.4, 48.4),
]

CX = W / 2
DY = 640
GAP = 130  # digit spread from centre


def win(t, a, b, f=0.3):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def row(r, parts, y, size, a):
    r.math_row(parts, W / 2, y, size, a)


def hook(r, t):
    if t >= 9.0:
        return
    a = 1 - ease(prog(t, 8.6, 0.4))
    pop = 1 if t < 0.001 else ease_back(prog(t, 0.2, 0.45))
    q = 1 if t < 0.001 else ease_back(prog(t, 1.5, 0.45))
    r.glow(W / 2, 640, 400, ORANGE, 0.28 * a * pop)
    row(r, [("72", ORANGE), (" × ", DIM), ("11", CYAN)], 640, 170 * max(pop, 0.01), a * pop)
    row(r, [("= ?", WHITE)], 880, 160 * max(q, 0.01), a * q)


def digits(r, t, d1, d2, mid, t0, t_mid, t_end, y, mid_col, f, hide1=999):
    """d1 [mid] d2 spread apart; mid appears in the gap at t_mid."""
    a = ease(prog(t, t0, 0.45)) * f
    sp = ease_out(prog(t, t0 + 0.2, 0.6))
    off = lerp(40, GAP * 1.35, sp)
    r.glow(CX, y, 330, ORANGE, 0.10 * a)
    r.math_row([(d1, ORANGE)], CX - off, y, 190, a * (1 - ease(prog(t, hide1, 0.2))))
    r.math_row([(d2, CYAN)], CX + off, y, 190, a)
    if mid is not None and t >= t_mid:
        s = ease_back(prog(t, t_mid, 0.5))
        r.glow(CX, y, 160, mid_col, 0.25 * s * f)
        r.math_row([(mid, mid_col)], CX, y, 190 * max(s, 0.01), ease(prog(t, t_mid, 0.3)) * f)


def first(r, t):
    if not (9.0 <= t < 20.6):
        return
    f = 1 - ease(prog(t, 20.1, 0.5))
    digits(r, t, "7", "2", "9", 9.0, 14.3, 20.0, 640, GREEN, f)
    if t >= 14.0:
        a = ease(prog(t, 14.0, 0.4)) * f
        row(r, [("7", ORANGE), (" + ", DIM), ("2", CYAN), (" = ", DIM), ("9", GREEN)], 900, 110, a)
    if t >= WOW_AT:
        s = ease_back(prog(t, WOW_AT, 0.5))
        r.glow(W / 2, 1160, 420, GREEN, 0.22 * f * s)
        row(r, [("72 × 11 = ", DIM), ("792", GREEN)], 1160, 130 * max(s, 0.01), f * ease(prog(t, WOW_AT, 0.3)))


def second(r, t):
    if not (20.5 <= t < 34.8):
        return
    f = ease(prog(t, 20.5, 0.4)) * (1 - ease(prog(t, 34.3, 0.5)))
    digits(r, t, "8", "5", None, 20.7, 99, 34.0, 600, GREEN, f, hide1=29.8)
    if t >= 23.0:
        a = ease(prog(t, 23.0, 0.4)) * f
        row(r, [("8", ORANGE), (" + ", DIM), ("5", CYAN), (" = ", DIM), ("13", YELLOW)], 860, 110, a)
    # the 3 drops into the gap, the 1 hops to the 8
    if t >= 27.0:
        s = ease_back(prog(t, 27.0, 0.5))
        r.glow(CX, 600, 160, GREEN, 0.25 * s * f)
        r.math_row([("3", GREEN)], CX, 600, 190 * max(s, 0.01), ease(prog(t, 27.0, 0.3)) * f)
    if 28.8 <= t:
        p = ease(prog(t, 28.8, 0.8))
        x = lerp(CX + 20, CX - GAP * 1.35, p)
        y = lerp(860, 600 - 150, p) - 120 * (1 - abs(2 * p - 1))
        r.math_row([("1", YELLOW)], x, y, 100, f * (1 - ease(prog(t, 29.7, 0.3))))
    if t >= 29.9:
        s = ease_back(prog(t, 29.9, 0.4))
        r.math_row([("9", GREEN)], CX - GAP * 1.35, 600, 190 * max(s, 0.01) * 0 + 190, f * ease(prog(t, 29.9, 0.3)))
        r.rect(CX - GAP * 1.35 - 70, 600 - 120, 140, 240, (0.04, 0.05, 0.08), f * ease(prog(t, 29.7, 0.2)) * 0.0)
    if t >= 31.6:
        s = ease_back(prog(t, 31.6, 0.5))
        r.glow(W / 2, 1120, 420, GREEN, 0.22 * f * s)
        row(r, [("85 × 11 = ", DIM), ("935", GREEN)], 1120, 130 * max(s, 0.01), f * ease(prog(t, 31.6, 0.3)))


def general(r, t):
    if not (34.8 <= t < 49):
        return
    a = ease(prog(t, 34.8, 0.5))
    r.glow(W / 2, 640, 420, VIOLET, 0.16 * a)
    row(r, [("a", ORANGE), ("b", CYAN), (" × 11", DIM)], 540, 130, a)
    b = ease(prog(t, 36.4, 0.5))
    row(r, [("a", ORANGE), ("  (a + b)  ", YELLOW), ("b", CYAN)], 760, 110, b)


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    first(r, t)
    second(r, t)
    general(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("pop", 1.5, 0.7, 6), ("whoosh", 4.4, 0.45), ("whoosh", 8.9, 0.4),
          ("pop", 9.2, 0.6, 3), ("pop", 9.5, 0.6, 5), ("pop", 14.0, 0.7, 7), ("pop", 14.3, 0.7, 9),
          ("riser", WOW_AT - 1.0, 0.6), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
          ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", 20.4, 0.45), ("pop", 20.8, 0.6, 3),
          ("pop", 21.0, 0.6, 5), ("pop", 23.1, 0.7, 7), ("pop", 27.1, 0.7, 4), ("whoosh", 28.8, 0.4),
          ("pop", 29.9, 0.7, 9), ("chime", 31.6, 0.7, 12), ("sparkle", 31.65, 0.5, 12),
          ("whoosh", 34.7, 0.4), ("pop", 34.9, 0.6, 3), ("pop", 36.5, 0.6, 7),
          ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
          ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "72 × 11 ഒരു സെക്കൻഡിൽ! 🤯 ഈ ട്രിക്ക് അറിയാമോ? #shorts"
CAPTION = """72 × 11 എത്രയാണ്? കാൽക്കുലേറ്റർ ഇല്ലാതെ പറയാമോ? 🤯

അക്കങ്ങൾ അകറ്റി എഴുതി, നടുവിൽ രണ്ടും കൂട്ടി എഴുതുക: 7 (7+2) 2 = 792 ✅
കൂട്ടുമ്പോൾ 10 കടന്നാൽ ഒന്ന് മുന്നിലേക്ക്: 85 × 11 = 8 (13) 5 = 935 ✅

🧠 നിങ്ങളുടെ ഉത്തരം: 47 × 11 എത്രയാണ്? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #mathtricks #shortcut #learnmaths #srjedu #keralastudents #psc #education #reels"
