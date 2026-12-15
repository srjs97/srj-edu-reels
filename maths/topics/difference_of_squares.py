"""Topic 11: difference of squares, 51 x 49 (Malayalam voice-over, Suraj's voice, 2026-12-15).

Facts checked in Python: 51 x 49 = 2499; 50 x 50 = 2500; 2500 - 1 = 2499; 6 x 6 = 36, 7 x 5 = 35 (square minus
bottom row = 6 x 5, plus a column of 5 = 7 x 5, one cell left over, 36 - 35 = 1); 102 x 98 = 100^2 - 2^2 = 9996.
Scene timings come from silencedetect on the recorded voice (sentence ends matched by syllable weight).
"""
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET,
                          clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

TITLE = "51 × 49 = ?"
TAG = "വർഗങ്ങളുടെ വ്യത്യാസം"
VOICE_END = 46.55
DURATION = 49.0
WOW_AT = 20.0
MUSIC_SEED = 2
QUESTION_AT = 36.85
QUESTION = "102 × 98 = ?"

CAPTIONS = [
    ("കണക്കുകൂട്ടാതെ ഉത്തരം പറയാമോ?", 0.0, 4.7),
    ("ഒരു ചെറിയ തന്ത്രം മതി", 5.6, 7.4),
    ("രണ്ടും 50-ന്റെ തൊട്ടടുത്ത്, ഒന്ന് കൂട്ടി, ഒന്ന് കുറച്ച്", 8.1, 12.5),
    ("50 × 50 = 2500", 13.2, 15.6),
    ("അതിൽ നിന്ന് 1 കുറയ്ക്കാം", 16.3, 18.35),
    ("ഉത്തരം 2499!", 18.97, 21.5),
    ("ഒരു വശം +1, മറുവശം −1 ആക്കിയാൽ?", 22.1, 25.6),
    ("വിസ്തീർണം 1 യൂണിറ്റ് കുറയും", 25.7, 29.8),
    ("നടുവിലെ വർഗം − വ്യത്യാസത്തിന്റെ വർഗം", 30.5, 36.2),
    ("102 × 98 എത്രയാണ്?", 36.85, 40.5),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 41.15, 42.3),
    ("ലൈക്ക്, ഷെയർ, ഫോളോ ചെയ്യൂ", 42.75, 48.4),
]

C = 100  # cell size
GX, GY = 190, 480


def win(t, a, b, f=0.3):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def row(r, parts, y, size, a):
    r.math_row(parts, W / 2, y, size, a)


def hook(r, t):
    if t >= 8.0:
        return
    a = 1 - ease(prog(t, 7.6, 0.4))
    pop = 1 if t < 0.001 else ease_back(prog(t, 0.2, 0.45))
    q = 1 if t < 0.001 else ease_back(prog(t, 1.4, 0.45))
    r.glow(W / 2, 640, 400, ORANGE, 0.28 * a * pop)
    row(r, [("51", ORANGE), (" × ", DIM), ("49", CYAN)], 640, 170 * max(pop, 0.01), a * pop)
    row(r, [("= ?", WHITE)], 880, 160 * max(q, 0.01), a * q)


def split_rows(r, t):
    if not (8.1 <= t < 22.3):
        return
    f = 1 - ease(prog(t, 21.8, 0.5))
    a1 = ease(prog(t, 8.3, 0.4)) * f
    a2 = ease(prog(t, 10.0, 0.4)) * f
    row(r, [("51", ORANGE), (" = ", DIM), ("50", WHITE), (" + ", DIM), ("1", GREEN)], 480, 100, a1)
    row(r, [("49", CYAN), (" = ", DIM), ("50", WHITE), (" − ", DIM), ("1", PINK)], 630, 100, a2)
    a3 = ease(prog(t, 13.3, 0.4)) * f
    r.glow(W / 2, 820, 300, WHITE, 0.10 * a3)
    row(r, [("50 × 50", WHITE), (" = ", DIM), ("2500", YELLOW)], 820, 110, a3)
    a4 = ease(prog(t, 16.4, 0.4)) * f
    row(r, [("2500", YELLOW), (" − ", DIM), ("1", PINK)], 980, 110, a4)
    if t >= WOW_AT:
        s = ease_back(prog(t, WOW_AT, 0.5))
        r.glow(W / 2, 1160, 420, GREEN, 0.22 * f * s)
        row(r, [("= ", DIM), ("2499", GREEN)], 1160, 190 * max(s, 0.01), f * ease(prog(t, WOW_AT, 0.3)))


def grid(r, t):
    if not (22.1 <= t < 30.5):
        return
    f = ease(prog(t, 22.1, 0.4)) * (1 - ease(prog(t, 30.1, 0.4)))
    # cells: rows 0-4 cyan fixed; row 5 orange strip that slides right
    for rr in range(5):
        for cc in range(6):
            r.rect(GX + cc * C + 4, GY + rr * C + 4, C - 8, C - 8, CYAN, 0.85 * f, r=8)
    for k in range(6):
        t0 = 24.6 + 0.35 * k
        p = ease(prog(t, t0, 0.5))
        x0, y0 = GX + k * C, GY + 5 * C
        if k < 5:
            x1, y1 = GX + 6 * C, GY + k * C
            col = ORANGE
        else:
            x1, y1 = GX + 6 * C + 40, GY + 5 * C + 40
            col = PINK
        x, y = lerp(x0, x1, p), lerp(y0, y1, p)
        r.rect(x + 4, y + 4, C - 8, C - 8, col, 0.95 * f, r=8)
    if t < 24.5:
        a = ease(prog(t, 22.3, 0.4)) * f
        row(r, [("6 × 6 = 36", WHITE)], 390, 90, a)
    elif t < 27.0:
        pass
    if t >= 27.0:
        a = ease(prog(t, 27.0, 0.4)) * f
        row(r, [("7 × 5 = 35", WHITE)], 390, 90, a)
    if t >= 28.2:
        a = ease(prog(t, 28.2, 0.4)) * f
        mtext(r, "ബാക്കി 1 കട്ട", GX + 6 * C + 120, GY + 5 * C + 190, 40, PINK, a, maxw=360)


def formula(r, t):
    if t < 30.7:
        return
    row_a = ease(prog(t, 30.7, 0.5))
    r.glow(W / 2, 560, 420, VIOLET, 0.16 * row_a)
    row(r, [("a", ORANGE), ("2", ORANGE, "sup"), (" − ", DIM), ("b", CYAN), ("2", CYAN, "sup"),
            (" = (a + b)(a − b)", YELLOW)], 560, 100, row_a)
    b = ease(prog(t, 33.0, 0.5))
    row(r, [("50", ORANGE), ("2", ORANGE, "sup"), (" − ", DIM), ("1", CYAN), ("2", CYAN, "sup"),
            (" = 51 × 49", YELLOW)], 740, 92, b)
    c = ease(prog(t, 34.8, 0.5))
    row(r, [("2500 − 1 = ", WHITE), ("2499", GREEN)], 900, 92, c)


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    split_rows(r, t)
    grid(r, t)
    formula(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("pop", 1.4, 0.7, 6), ("whoosh", 5.5, 0.45), ("whoosh", 8.0, 0.4),
          ("pop", 8.4, 0.6, 3), ("pop", 10.1, 0.6, 5), ("pop", 13.4, 0.7, 7), ("pop", 16.5, 0.7, 4),
          ("riser", WOW_AT - 1.0, 0.6), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
          ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", 22.0, 0.45), ("pop", 22.4, 0.6, 2)]
    for k in range(6):
        ev.append(("click", 24.6 + 0.35 * k + 0.2, 0.5, k * 2))
    ev += [("chime", 27.0, 0.6, 9), ("pop", 28.3, 0.6, 5), ("whoosh", 30.4, 0.45), ("pop", 30.8, 0.6, 3),
           ("pop", 33.1, 0.6, 5), ("pop", 34.9, 0.6, 7), ("chime", 35.4, 0.6, 12),
           ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
           ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "51 × 49 കണക്കുകൂട്ടാതെ! 🤯 ഈ തന്ത്രം അറിയാമോ? #shorts"
CAPTION = """51 × 49 എത്രയാണ്? കണക്കുകൂട്ടാതെ പറയാമോ? 🤯

51 = 50 + 1, 49 = 50 − 1. അപ്പോൾ 50 × 50 = 2500 ൽ നിന്ന് 1 കുറച്ചാൽ മതി: 2499 ✅
ഏതു സംഖ്യയ്ക്കും ഇത് ശരിയാണ്: a² − b² = (a + b)(a − b)

🧠 നിങ്ങളുടെ ഉത്തരം: 102 × 98 എത്രയാണ്? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #mathtricks #visualmath #learnmaths #srjedu #keralastudents #psc #education #reels"
