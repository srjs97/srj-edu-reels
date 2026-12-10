"""Topic 18: digit-sum test for 9 (Malayalam voice-over version, Suraj's clone voice, 2026-12-10).

Facts checked in Python: 9..45 digit sums all 9; 4572 digit sum 18, 1+8=9, 4572/9=508; 6381 digit sum 18, 6381/9=709.
Scene timings from silencedetect on the recorded voice (10 script sentences, 47.28 s).
"""
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          prog, ease, ease_out, ease_back)
from maths.mltext import mtext
import math

for k in range(1, 6):
    assert sum(map(int, str(9 * k))) == 9
assert sum(map(int, "4572")) == 18 and 4572 == 9 * 508 and 6381 == 9 * 709 and sum(map(int, "6381")) == 18

TITLE = "9 കൊണ്ട് ഹരിക്കാമോ?"
TAG = "9 ന്റെ ഹരണ പരീക്ഷ"
VOICE_END = 47.35
DURATION = 49.8
WOW_AT = 30.15
MUSIC_SEED = 0  # topic 18 mod 3
QUESTION_AT = 41.62
QUESTION = "6381 ഹരിക്കാമോ?"

CAPTIONS = [
    ("9 കൊണ്ട് ഹരിക്കാമോ? ഒരു സെക്കൻഡിൽ അറിയാം", 0.0, 3.6),
    ("9 ന്റെ പട്ടിക നോക്കൂ", 4.7, 11.5),
    ("അക്കങ്ങൾ കൂട്ടിയാൽ എല്ലായിടത്തും 9", 12.5, 16.5),
    ("4572 ന്റെ അക്കങ്ങൾ കൂട്ടാം", 17.4, 19.7),
    ("അക്കങ്ങളുടെ തുക 18", 20.4, 23.0),
    ("18 ന്റെ അക്കങ്ങൾ കൂട്ടിയാൽ 9", 23.6, 29.5),
    ("ഹരിച്ചാൽ 508", 30.2, 31.6),
    ("തുക 9 ന്റെ ഗുണിതമെങ്കിൽ സംഖ്യയും ഗുണിതം", 32.7, 36.6),
    ("ഇനി പറയൂ, 6381 ഹരിക്കാമോ?", 37.3, 41.3),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 41.75, 44.0),
    ("ലൈക്ക്, ഷെയർ, ഫോളോ ചെയ്യൂ", 44.2, 49.4),
]

TABLE = [("9", "9", 6.26, 12.5), ("18", "1+8 = 9", 7.28, 12.9), ("27", "2+7 = 9", 8.38, 13.4),
         ("36", "3+6 = 9", 9.55, 14.1), ("45", "4+5 = 9", 10.76, 14.9)]
DCOL = [ORANGE, CYAN, PINK, YELLOW]
DIG = "4572"
DT = [20.35, 21.0, 21.6, 22.15]


def win(t, a, b, f=0.25):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def hook(r, t):
    if t >= 3.9:
        return
    a = 1 - ease(prog(t, 3.4, 0.45))
    pop = 1 if t < 0.001 else ease_back(prog(t, 0.2, 0.4))
    r.glow(W / 2, 650, 380, CYAN, 0.25 * a * pop)
    r.math_row([("÷ 9", CYAN), (" ?", YELLOW)], W / 2, 650, 220 * max(pop, 0.01), a * pop)


def table(r, t):
    for i, (n, s, t0, t1) in enumerate(TABLE):
        y = 520 + 150 * i
        a = win(t, t0, 12.4 + 0.5 * i + 3.3, 0.3) if t < 17 else 0
        a = ease(prog(t, t0, 0.35)) * (1 - ease(prog(t, 16.0, 0.4)))
        if a <= 0:
            continue
        r.glow(330, y, 130, ORANGE, 0.12 * a)
        r.math_row([(n, WHITE)], 330, y, 100, a)
        sa = ease(prog(t, 12.6 + 0.9 * i, 0.4)) * (1 - ease(prog(t, 16.0, 0.4)))
        if sa > 0:
            r.math_row([(s, GREEN if s == "9" else CYAN)], 740, y, 90, sa)


def number(r, t):
    if t < 17.35 or t >= 37.0:
        return
    a = ease(prog(t, 17.35, 0.4)) * (1 - ease(prog(t, 32.4, 0.4)))
    r.glow(W / 2, 560, 330, VIOLET, 0.12 * a)
    r.math_row([(d, DCOL[i] if t >= DT[i] - 0.3 else WHITE) for i, d in enumerate(DIG)], W / 2, 560, 190, a)
    # digit sum row
    parts = []
    for i, d in enumerate(DIG):
        if t >= DT[i]:
            if parts:
                parts.append((" + ", DIM))
            parts.append((d, DCOL[i]))
    if parts:
        if t >= 22.6:
            parts += [(" = ", DIM), ("18", ORANGE)]
        r.math_row(parts, W / 2, 830, 120, a)
    # second sum
    b = ease(prog(t, 25.0, 0.4)) * (1 - ease(prog(t, 32.4, 0.4)))
    if b > 0:
        r.glow(W / 2, 1050, 250, GREEN, 0.12 * b)
        r.math_row([("1", ORANGE), (" + ", DIM), ("8", ORANGE), (" = ", DIM), ("9", GREEN)], W / 2, 1050, 120, b)
    c = ease(prog(t, 27.6, 0.4)) * (1 - ease(prog(t, 32.4, 0.4)))
    if c > 0:
        mtext(r, "9 കൊണ്ട് ഹരിക്കാം", W / 2, 1230, 64, GREEN, c)


def result(r, t):
    a = win(t, WOW_AT, 36.8, 0.35)
    if a > 0:
        r.glow(W / 2, 345, 330, YELLOW, 0.14 * a)
        r.math_row([("4572", WHITE), (" ÷ 9", CYAN), (" = ", DIM), ("508", YELLOW)], W / 2, 345, 100, a)
    p = prog(t, WOW_AT, 1.6)
    if 0 < p < 1:
        for i in range(70):
            ang = i * 2.399963
            d = ease_out(p) * (260 + (i * 97 % 400))
            r.circle(W / 2 + math.cos(ang) * d * 0.9, 560 + math.sin(ang) * d * 0.8, 7 * (1 - p) + 2,
                     [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET][i % 6], (1 - p) * 0.9)


def rule(r, t):
    a = win(t, 32.7, 37.0, 0.35)
    if a <= 0:
        return
    mtext(r, "അക്കങ്ങളുടെ തുക", W / 2, 560, 70, WHITE, a)
    r.math_row([("9, 18, 27, 36 …", ORANGE)], W / 2, 720, 100, a)
    mtext(r, "ആണെങ്കിൽ", W / 2, 850, 58, DIM, a)
    mtext(r, "സംഖ്യയും 9 ന്റെ ഗുണിതം", W / 2, 990, 70, GREEN, a)


def ask(r, t):
    if t < 37.3:
        return
    a = ease(prog(t, 37.3, 0.4))
    r.glow(W / 2, 600, 330, PINK, 0.14 * a)
    r.math_row([("6381", WHITE), (" ÷ 9", CYAN), (" ?", YELLOW)], W / 2, 600, 140, a)


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    table(r, t)
    number(r, t)
    result(r, t)
    rule(r, t)
    ask(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0)]
    for i, (n, s, t0, t1) in enumerate(TABLE):
        ev += [("pop", t0, 0.6, 2 + 2 * i), ("chime", 12.6 + 0.9 * i, 0.4, 3 + i)]
    ev += [("whoosh", 17.2, 0.4), ("pop", 17.4, 0.6, 5)]
    for i, tm in enumerate(DT):
        ev.append(("pop", tm, 0.6, 3 + 2 * i))
    ev += [("chime", 22.6, 0.5, 9), ("whoosh", 24.9, 0.35), ("chime", 25.6, 0.5, 7), ("pop", 27.6, 0.5, 8),
           ("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
           ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", 32.5, 0.4), ("pop", 33.0, 0.5, 5),
           ("whoosh", 37.1, 0.4), ("pop", 37.4, 0.6, 5), ("whoosh", QUESTION_AT - 0.1, 0.4),
           ("pop", QUESTION_AT + 0.05, 0.6, 7), ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "9 കൊണ്ട് ഹരിക്കാമോ? ഒരു സെക്കൻഡിൽ അറിയാം 🔢 #shorts"
CAPTION = """9 കൊണ്ട് ഹരിക്കാൻ പറ്റുമോ എന്ന് കാൽക്കുലേറ്റർ ഇല്ലാതെ ഒരു സെക്കൻഡിൽ അറിയാം! 🔢

അക്കങ്ങൾ കൂട്ടുക. തുക 9 ന്റെ ഗുണിതമാണെങ്കിൽ സംഖ്യയും 9 ന്റെ ഗുണിതമാണ്. ഉദാഹരണം: 4572 → 4+5+7+2 = 18 → 1+8 = 9, അതുകൊണ്ട് 4572 ÷ 9 = 508 ✅

🧠 നിങ്ങളുടെ ഉത്തരം: 6381 നെ 9 കൊണ്ട് ഹരിക്കാൻ പറ്റുമോ? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #mathtricks #divisibility #learnmaths #srjedu #keralastudents #psc #pscmaths #education #reels"
