"""Topic 37: x% of y = y% of x (Malayalam voice-over, Suraj's voice clone, 2026-12-22).

Facts checked in Python: 8*50/100 = 4.0, 50*8/100 = 4.0, 8*50 = 50*8 = 400, 400/100 = 4,
50% of 8 = half of 8 = 4; question 16% of 25 = 4 (also 25% of 16 = 4).
Scene timings from silencedetect on the recorded voice (sentence ends matched by pause order).
"""
import math
from maths import voice_template
from maths.mltext import mtext
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          clamp, prog, ease, ease_out, ease_back, lerp)

TITLE = "x% of y = y% of x"
TAG = "ശതമാനം കണക്കിലെ രഹസ്യം"
VOICE_END = 47.5
DURATION = 49.9
WOW_AT = 16.78
MUSIC_SEED = 37 % 3
QUESTION_AT = 37.46
QUESTION = "25-ന്റെ 16% = ?"

CAPTIONS = [
    ("50-ന്റെ 8% മനസ്സിൽ കണക്കാക്കാമോ?", 0.0, 3.4),
    ("പറ്റില്ലെന്ന് തോന്നുന്നുണ്ടോ?", 3.6, 5.0),
    ("ഈ ചെറിയ വഴി കണ്ടാൽ ഞെട്ടും", 5.1, 7.9),
    ("അവസാനം സ്വയം പരിശോധിക്കാം", 8.1, 10.1),
    ("8-ന്റെ 50% എത്ര?", 10.3, 13.2),
    ("50% എന്നാൽ പകുതി", 13.43, 15.3),
    ("8-ന്റെ പകുതി = 4", 15.5, 16.7),
    ("50-ന്റെ 8% = 4 തന്നെ!", 16.9, 20.2),
    ("സംഖ്യകൾ മാറ്റിയാലും ഉത്തരം ഒന്ന്", 20.4, 25.6),
    ("ഗുണിച്ച് 100 കൊണ്ട് ഹരിക്കുക", 25.8, 29.7),
    ("ഗുണനത്തിൽ സ്ഥാനം മാറിയാൽ ഉത്തരം മാറില്ല", 29.9, 32.8),
    ("കഠിനമായാൽ എളുപ്പ വശത്തേക്ക് മാറ്റൂ", 32.96, 37.2),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 37.6, 42.5),
    ("ലൈക്ക്, ഷെയർ, ഫോളോ ചെയ്യൂ", 42.75, 47.5),
]


def win(t, a, b, f=0.25):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def row(r, parts, y, size, a):
    r.math_row(parts, W / 2, y, size, a)


def hook(r, t):
    if t >= 10.3:
        return
    a = 1 - ease(prog(t, 9.9, 0.35))
    p = 1 if t < 0.001 else ease_back(prog(t, 0.2, 0.4))
    q = 1 if t < 0.001 else ease_back(prog(t, 1.4, 0.4))
    r.glow(W / 2, 640, 380, ORANGE, 0.28 * a * p)
    row(r, [("8%", ORANGE), (" × ", DIM), ("50", CYAN)], 640, 150 * max(p, 0.01), a * p)
    row(r, [("= ?", WHITE)], 860, 150 * max(q, 0.01), a * q)


def check_scene(r, t):
    if not (10.2 <= t < 16.7):
        return
    a = win(t, 10.2, 16.7, 0.3)
    r.glow(W / 2, 600, 330, CYAN, 0.14 * a)
    row(r, [("50%", CYAN), (" × ", DIM), ("8", ORANGE)], 600, 140, a)
    if t < 13.4:
        row(r, [("= ?", WHITE)], 800, 120, a * ease(prog(t, 10.9, 0.3)) * (1 - ease(prog(t, 13.1, 0.3))))
    if t >= 13.43:
        row(r, [("½", PINK), (" × ", DIM), ("8", ORANGE)], 800, 120,
            a * ease(prog(t, 13.43, 0.4)) * (1 - ease(prog(t, 15.4, 0.2))))
    if t >= 15.5:
        row(r, [("½ × 8", PINK), (" = ", DIM), ("4", YELLOW)], 800, 120, a * ease(prog(t, 15.5, 0.3)))


def wow(r, t):
    if t < WOW_AT or t >= 20.3:
        return
    a = win(t, WOW_AT, 20.3, 0.35)
    s = ease_back(prog(t, WOW_AT, 0.45))
    r.glow(W / 2, 760, 420, YELLOW, 0.22 * a)
    row(r, [("8% × 50", ORANGE), (" = ", DIM), ("4", YELLOW)], 600, 110 * max(s, 0.01), a)
    row(r, [("50% × 8", CYAN), (" = ", DIM), ("4", YELLOW)], 780, 110 * max(s, 0.01), a)
    p = prog(t, WOW_AT, 1.6)
    if 0 < p < 1:
        for i in range(70):
            ang = i * 2.399963
            d = ease_out(p) * (300 + (i * 97 % 400))
            col = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET][i % 6]
            r.circle(W / 2 + math.cos(ang) * d, 780 + math.sin(ang) * d * 0.8, 7 * (1 - p) + 2, col, (1 - p) * 0.9)


def swap_scene(r, t):
    if not (20.2 <= t < 25.8):
        return
    a = win(t, 20.2, 25.8, 0.3)
    m1 = ease(prog(t, 21.2, 0.9))
    m2 = ease(prog(t, 23.6, 0.9))
    k = m1 * (1 - m2)  # 0 = original order, 1 = swapped
    xa, xb = 320, 760
    ax = lerp(xa, xb, k)
    bx = lerp(xb, xa, k)
    r.glow(W / 2, 650, 380, ORANGE, 0.10 * a)
    r.text("8", ax, 650, 190, ORANGE, a, MATH)
    r.text("50", bx, 650, 190, CYAN, a, MATH)
    r.text("%", ax + 95, 600, 90, PINK, a * (1 - k), MATH)
    r.text("%", bx + 95 + (xa - xb) * 0 , 600, 90, PINK, a * k, MATH)
    row(r, [("= ", DIM), ("4", YELLOW)], 900, 150, a * ease(prog(t, 20.6, 0.4)))


def calc_scene(r, t):
    if not (25.7 <= t < 32.9):
        return
    a = win(t, 25.7, 32.9, 0.3)
    if t < 29.8:
        row(r, [("8 × 50 ÷ 100", ORANGE)], 560, 100, a * ease(prog(t, 25.9, 0.4)))
        row(r, [("= 400 ÷ 100", WHITE)], 720, 100, a * ease(prog(t, 27.3, 0.4)))
        row(r, [("= 4", YELLOW)], 880, 120, a * ease(prog(t, 28.5, 0.4)))
    else:
        b = ease(prog(t, 29.8, 0.4)) * a
        row(r, [("8 × 50", ORANGE), (" = ", DIM), ("50 × 8", CYAN)], 640, 100, b)
        row(r, [("= 400", YELLOW)], 820, 120, b * ease(prog(t, 31.0, 0.4)))


def easy_scene(r, t):
    if not (32.9 <= t < 37.4):
        return
    a = win(t, 32.9, 37.4, 0.3)
    r.glow(W / 2, 560, 330, ORANGE, 0.10 * a)
    row(r, [("8% × 50", ORANGE)], 520, 120, a * ease(prog(t, 33.0, 0.4)))
    mtext(r, "കഠിനം", W / 2, 640, 44, DIM, a * ease(prog(t, 33.4, 0.4)))
    pr = ease(prog(t, 34.4, 0.6))
    r.line(W / 2, 700, W / 2, 700 + 130 * pr, YELLOW, a, 10)
    if pr > 0.95:
        r.line(W / 2 - 40, 790, W / 2, 830, YELLOW, a, 10)
        r.line(W / 2 + 40, 790, W / 2, 830, YELLOW, a, 10)
    row(r, [("50% × 8", CYAN)], 940, 120, a * ease(prog(t, 35.0, 0.4)))
    mtext(r, "എളുപ്പം", W / 2, 1050, 44, GREEN, a * ease(prog(t, 35.4, 0.4)))


def final_formula(r, t):
    if t < 37.4:
        return
    af = ease(prog(t, 37.4, 0.5))
    s = ease_back(prog(t, 37.4, 0.5))
    r.glow(W / 2, 640, 420, GREEN, 0.16 * af)
    r.math_row([("x%", ORANGE), (" × y", WHITE), (" = ", DIM), ("y%", CYAN), (" × x", WHITE)],
               W / 2, 640, 100 * max(s, 0.01), af)


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    check_scene(r, t)
    wow(r, t)
    swap_scene(r, t)
    calc_scene(r, t)
    easy_scene(r, t)
    final_formula(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("pop", 1.4, 0.7, 5), ("whoosh", 9.9, 0.45), ("pop", 10.3, 0.7, 3),
          ("pop", 10.9, 0.6, 5), ("whoosh", 13.3, 0.35), ("pop", 13.5, 0.6, 7), ("chime", 15.55, 0.6, 12),
          ("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
          ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", 20.1, 0.45), ("pop", 20.6, 0.6, 7),
          ("whoosh", 21.1, 0.35), ("whoosh", 23.5, 0.35), ("chime", 24.6, 0.5, 10),
          ("whoosh", 25.6, 0.4), ("click", 25.9, 0.5), ("click", 27.3, 0.5, 3), ("chime", 28.5, 0.6, 12),
          ("whoosh", 29.7, 0.4), ("pop", 29.9, 0.6, 5), ("pop", 31.0, 0.6, 9),
          ("whoosh", 32.8, 0.4), ("pop", 33.0, 0.6, 3), ("whoosh", 34.4, 0.4), ("pop", 35.0, 0.6, 7),
          ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
          ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "ശതമാനം കണക്ക് ഇനി 2 സെക്കൻഡിൽ! 🤯 #shorts"
CAPTION = """50-ന്റെ 8% എത്രയാണെന്ന് മനസ്സിൽ കണക്കാക്കാമോ? 🤯

8% × 50 = 50% × 8 = 4 ✅
കാരണം x% of y = y% of x. രണ്ട് സംഖ്യയും ഗുണിച്ച് 100 കൊണ്ട് ഹരിക്കുമ്പോൾ സ്ഥാനം മാറിയാലും ഉത്തരം ഒന്ന് തന്നെ. കഠിനമായ ശതമാനം കണക്ക് വന്നാൽ എളുപ്പമുള്ള വശത്തേക്ക് മാറ്റൂ!

🧠 നിങ്ങളുടെ ഉത്തരം: 25-ന്റെ 16% എത്ര? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #percentage #mathtricks #keralapsc #psc #srjedu #learnmaths #reels"
