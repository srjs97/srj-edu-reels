"""Topic 26b: multiply by 11 trick, second version (Malayalam voice, Suraj 2026-12-26).

Facts checked in Python: 35 x 11 = 385 (3, 3+5=8, 5); 68 x 11 = 748 (6+8=14, carry 1: 7, 4, 8);
57 x 11 = 627 (question; 5+7=12, carry 1: 6, 2, 7).
Scene timings: silencedetect on the recorded voice (43.2 s); sentence ends matched to pauses, +-1 s.
Same trick as times_eleven (16 Dec, 72/85/47); Suraj approved posting again on 2026-12-26.
"""
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET,
                          clamp, prog, ease, ease_out, ease_back, lerp)

assert 35 * 11 == 385 and 68 * 11 == 748 and 57 * 11 == 627 and 3 + 5 == 8 and 6 + 8 == 14

TITLE = "35 × 11 = ?"
TAG = "11 കൊണ്ട് ഗുണിക്കാൻ"
VOICE_END = 43.17
DURATION = 45.6
WOW_AT = 19.8
MUSIC_SEED = 2
QUESTION_AT = 37.9
QUESTION = "57 × 11 = ?"

CAPTIONS = [
    ("35 × 11, പേനയില്ലാതെ 3 സെക്കൻഡിൽ?", 0.0, 4.9),
    ("ഉത്തരത്തിന് മുമ്പ് ഈ ട്രിക്ക് കാണൂ", 5.3, 8.7),
    ("അക്കങ്ങൾ അകറ്റി എഴുതുക", 9.0, 12.5),
    ("3 + 5 = 8", 12.9, 16.0),
    ("8 നടുവിൽ വെക്കൂ", 16.35, 19.5),
    ("ഉത്തരം 385!", 19.8, 22.6),
    ("പത്തിൽ കൂടിയാലോ? ഇവിടെ തെറ്റും", 23.0, 26.3),
    ("68 × 11 നോക്കാം", 26.6, 28.3),
    ("6 + 8 = 14, ഒന്ന് മുന്നിലേക്ക്", 28.7, 31.1),
    ("4 നടുവിൽ, 1 ആറിനോട് കൂട്ടൂ", 31.5, 34.5),
    ("ഉത്തരം 748!", 35.0, 36.0),
    ("ഇനി നിങ്ങളുടെ ഊഴം", 36.15, 37.8),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 39.7, 41.6),
    ("ഇതുപോലുള്ള ട്രിക്കുകൾക്ക് ഫോളോ ചെയ്യൂ", 41.7, 45.0),
]

CX = W / 2
DY = 640
GAP = 130  # digit spread from centre


def win(t, a, b, f=0.3):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def row(r, parts, y, size, a):
    r.math_row(parts, W / 2, y, size, a)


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



def hook(r, t):
    if t >= 9.0:
        return
    a = 1 - ease(prog(t, 8.6, 0.4))
    pop = 1 if t < 0.001 else ease_back(prog(t, 0.2, 0.45))
    q = 1 if t < 0.001 else ease_back(prog(t, 1.5, 0.45))
    r.glow(W / 2, 640, 400, ORANGE, 0.28 * a * pop)
    row(r, [("35", ORANGE), (" × ", DIM), ("11", CYAN)], 640, 170 * max(pop, 0.01), a * pop)
    row(r, [("= ?", WHITE)], 880, 160 * max(q, 0.01), a * q)


def first(r, t):
    if not (9.0 <= t < 23.2):
        return
    f = 1 - ease(prog(t, 22.6, 0.5))
    digits(r, t, "3", "5", "8", 9.0, 16.6, 22.6, 640, GREEN, f)
    if t >= 13.0:
        a = ease(prog(t, 13.0, 0.4)) * f
        row(r, [("3", ORANGE), (" + ", DIM), ("5", CYAN), (" = ", DIM), ("8", GREEN)], 900, 110, a)
    if t >= WOW_AT:
        s = ease_back(prog(t, WOW_AT, 0.5))
        r.glow(W / 2, 1160, 420, GREEN, 0.22 * f * s)
        row(r, [("35 × 11 = ", DIM), ("385", GREEN)], 1160, 130 * max(s, 0.01), f * ease(prog(t, WOW_AT, 0.3)))


def second(r, t):
    if not (26.6 <= t < 37.0):
        return
    f = ease(prog(t, 26.6, 0.4)) * (1 - ease(prog(t, 36.5, 0.5)))
    digits(r, t, "6", "8", None, 26.7, 99, 36.0, 600, GREEN, f, hide1=33.0)
    if t >= 29.0:
        a = ease(prog(t, 29.0, 0.4)) * f
        row(r, [("6", ORANGE), (" + ", DIM), ("8", CYAN), (" = ", DIM), ("14", YELLOW)], 860, 110, a)
    if t >= 31.5:
        s = ease_back(prog(t, 31.5, 0.5))
        r.glow(CX, 600, 160, GREEN, 0.25 * s * f)
        r.math_row([("4", GREEN)], CX, 600, 190 * max(s, 0.01), ease(prog(t, 31.5, 0.3)) * f)
    if 32.0 <= t:
        p = ease(prog(t, 32.0, 0.8))
        x = lerp(CX + 20, CX - GAP * 1.35, p)
        y = lerp(860, 600 - 150, p) - 120 * (1 - abs(2 * p - 1))
        r.math_row([("1", YELLOW)], x, y, 100, f * (1 - ease(prog(t, 32.9, 0.3))))
    if t >= 33.0:
        r.math_row([("7", GREEN)], CX - GAP * 1.35, 600, 190, f * ease(prog(t, 33.0, 0.3)))
    if t >= 35.0:
        s = ease_back(prog(t, 35.0, 0.5))
        r.glow(W / 2, 1120, 420, GREEN, 0.22 * f * s)
        row(r, [("68 × 11 = ", DIM), ("748", GREEN)], 1120, 130 * max(s, 0.01), f * ease(prog(t, 35.0, 0.3)))


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    first(r, t)
    second(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("pop", 1.5, 0.7, 6), ("whoosh", 5.3, 0.45), ("whoosh", 8.9, 0.4),
          ("pop", 9.2, 0.6, 3), ("pop", 9.5, 0.6, 5), ("pop", 13.0, 0.7, 7), ("pop", 16.6, 0.7, 9),
          ("riser", WOW_AT - 1.0, 0.6), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
          ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", 22.8, 0.45), ("pop", 26.8, 0.6, 3),
          ("pop", 27.0, 0.6, 5), ("pop", 29.1, 0.7, 7), ("pop", 31.5, 0.7, 4), ("whoosh", 32.0, 0.4),
          ("pop", 33.0, 0.7, 9), ("chime", 35.0, 0.7, 12), ("sparkle", 35.05, 0.5, 12),
          ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
          ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "35 × 11 = ? 3 സെക്കൻഡിൽ പറയാമോ? 🤯 #shorts"
CAPTION = """35 × 11 = ? പേനയില്ലാതെ 3 സെക്കൻഡിൽ പറയാമോ? 😮

അക്കങ്ങൾ അകറ്റി എഴുതി നടുവിൽ രണ്ടും കൂട്ടി എഴുതുക: 3 (3+5) 5 = 385 ✅
കൂട്ടുമ്പോൾ 10 കടന്നാൽ ഒന്ന് മുന്നിലേക്ക്: 68 × 11 = 6 (14) 8 = 748 ✅

🧠 ഇനി നിങ്ങളുടെ ഊഴം: 57 × 11 = ? ഉത്തരം കമന്റ് ചെയ്യൂ 👇

🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #mathtricks #malayalam #ganitham #psc #srjedu"
