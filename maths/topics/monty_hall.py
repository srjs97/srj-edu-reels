"""Topic 14: Monty Hall, switching wins 2/3 (Malayalam voice-over version, Suraj's clone voice, 2026-12-08).

Facts checked in Python by full enumeration: 3 doors, car equally likely behind any, you pick door 1, host (who knows)
opens a goat door among the others; switching wins in 2 of 3 cases, staying in 1 of 3.
100 doors: stay 1/100, switch 99/100 (host opens 98 goat doors).
Scene timings come from the pauses of the recorded voice (12 script sentences, 44.17 s of speech).
"""
import math
from fractions import Fraction
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          prog, ease, ease_out, ease_back)
from maths.mltext import mtext

stay = switch = 0
for car in range(3):
    pick = 0
    goats = [d for d in range(3) if d != pick and d != car]
    assert goats
    stay += (pick == car)
    switch += (pick != car)  # the only other closed door holds the car iff pick != car
assert (stay, switch) == (1, 2) and Fraction(switch, 3) == Fraction(2, 3)
N = 100
assert Fraction(1, N) + Fraction(N - 1, N) == 1

TITLE = "മോണ്ടി ഹാൾ: വാതിൽ മാറണോ?"
TAG = "സാധ്യത"
VOICE_END = 44.4
DURATION = 46.8
WOW_AT = 23.99
MUSIC_SEED = 2  # topic 14 mod 3
QUESTION_AT = 36.79
QUESTION = "100 വാതിലുകൾ: മാറുമോ?"

CAPTIONS = [
    ("3 വാതിലുകൾ: 1 കാർ, 2 ആടുകൾ", 0.0, 3.51),
    ("നിങ്ങൾ വാതിൽ 1 തിരഞ്ഞെടുത്തു", 4.08, 5.55),
    ("അവതാരകൻ ആടുള്ള വാതിൽ തുറക്കുന്നു", 6.24, 9.75),
    ("ഇനി വാതിൽ മാറണോ?", 10.39, 12.76),
    ("കാർ നിങ്ങളുടെ വാതിലിൽ: മാറിയാൽ തോൽവി", 13.62, 16.82),
    ("ആട് തിരഞ്ഞാൽ: മാറിയാൽ ജയം", 17.64, 21.22),
    ("മാറിയാൽ 3-ൽ 2 തവണ ജയം", 21.76, 25.10),
    ("ആദ്യ വാതിലിൽ കാർ: 3-ൽ 1 സാധ്യത മാത്രം", 25.86, 29.72),
    ("ആടിനെ കാണിച്ചാലും ഈ സാധ്യത മാറില്ല", 30.36, 34.33),
    ("അതുകൊണ്ട് മാറുക!", 34.64, 36.08),
    ("100 വാതിലുകൾ ആയാലോ?", 36.79, 39.45),
    ("ലൈക്ക് ചെയ്യൂ, ഷെയർ ചെയ്യൂ, ഫോളോ ചെയ്യൂ", 40.0, 44.17),
]

DX = [130, 420, 710]
DY, DW, DH = 430, 240, 300
T_LEG1, T_LEG2 = 1.14, 2.3
T_PICK = 4.3
T_OPEN3 = 8.3
T_ARROW = 10.5
ROWY = [900, 1020, 1140]
ROW_T = [13.7, 17.7, 18.5]
T_RES_A, T_RES_BC = 15.9, 20.2
T_BR = 22.6
T_ROWS_OUT = 29.6
T_FR = 30.4
T_OPEN2 = 34.9
T_GRID = 37.0
T_GOATS = 37.7
T_GRIDFR = 38.9
GRID_PICK, GRID_CAR = 0, 63


def fade(t, a, b, f=0.3):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def car_icon(r, cx, cy, a):
    r.rect(cx - 60, cy - 5, 120, 45, GREEN, 0.9 * a, r=12)
    r.rect(cx - 34, cy - 38, 68, 36, GREEN, 0.9 * a, r=10)
    r.circle(cx - 32, cy + 42, 15, WHITE, a)
    r.circle(cx + 32, cy + 42, 15, WHITE, a)
    mtext(r, "കാർ", cx, cy + 105, 44, GREEN, a)


def door(r, t, i):
    x = DX[i]
    opn = 0.0
    if i == 2:
        opn = ease(prog(t, T_OPEN3, 0.8))
    if i == 1:
        opn = ease(prog(t, T_OPEN2, 0.8))
    if opn > 0:
        col = PINK if i == 2 else GREEN
        r.rect(x, DY, DW, DH, col, 0.18, r=14)
        if i == 2:
            mtext(r, "ആട്", x + DW / 2, DY + DH / 2, 76, PINK, min(opn * 1.5, 1))
        else:
            car_icon(r, x + DW / 2, DY + DH / 2 - 30, min(opn * 1.5, 1))
    w = DW * (1 - opn)
    if w > 4:
        r.rect(x, DY, w, DH, ORANGE, 0.22, r=14)
        r.rect(x, DY, w, DH, ORANGE, 0.95, r=14, fill=False, lw=5)
        if w > 120:
            r.text(str(i + 1), x + w / 2, DY + DH / 2 - 10, 100, WHITE, 1.0, MATH, bold=True)
            r.circle(x + w - 28, DY + DH / 2 + 60, 9, YELLOW, 0.9)
    elif opn >= 1:
        r.rect(x, DY, DW, DH, WHITE, 0.5, r=14, fill=False, lw=3)


def doors(r, t):
    a = 1 - ease(prog(t, 36.3, 0.4))
    if a <= 0:
        return
    # hook
    h = fade(t, 0.0, 4.0, 0.35) if t > 0.4 else 1.0
    if h > 0:
        mtext(r, "ഏത് വാതിൽ?", W / 2, 330, 72, YELLOW, h * a)
    for i in range(3):
        if i == 0 or t >= 0:
            p = 1.0 if t < 0.6 else 1.0
        door(r, t, i)
    # legend
    lg = fade(t, T_LEG1, 5.8)
    if lg > 0:
        if t >= T_LEG1:
            r.circle(300, 830, 16, GREEN, lg)
            mtext(r, "കാർ: 1", 430, 830, 46, GREEN, lg)
        if t >= T_LEG2:
            q = fade(t, T_LEG2, 5.8)
            r.circle(620, 830, 16, PINK, q)
            mtext(r, "ആട്: 2", 750, 830, 46, PINK, q)
    # your pick
    pk = ease(prog(t, T_PICK, 0.4)) * a
    if pk > 0:
        r.rect(DX[0] - 14, DY - 14, DW + 28, DH + 28, YELLOW, pk, r=20, fill=False, lw=7)
        mtext(r, "നിങ്ങൾ", DX[0] + DW / 2, DY + DH + 48, 40, YELLOW, pk)
    # switch arrow
    ar = fade(t, T_ARROW, 13.4)
    if ar > 0:
        ax0, ax1, ay = DX[0] + DW / 2, DX[1] + DW / 2, DY - 40
        r.line(ax0, ay, ax1, ay, YELLOW, ar, 6, ease(prog(t, T_ARROW, 0.6)))
        r.line(ax1, ay, ax1 - 26, ay - 20, YELLOW, ar, 6, ease(prog(t, T_ARROW + 0.5, 0.2)))
        r.line(ax1, ay, ax1 - 26, ay + 20, YELLOW, ar, 6, ease(prog(t, T_ARROW + 0.5, 0.2)))
        r.text("?", (ax0 + ax1) / 2, ay - 60, 110 * (1 + 0.1 * math.sin(t * 7)), YELLOW, ar, MATH, bold=True)
    # fractions under doors
    fr = ease(prog(t, T_FR, 0.4)) * a
    if fr > 0:
        r.math_row([("1/3", YELLOW)], DX[0] + DW / 2, DY + DH + 110, 80, fr)
        g = ease_back(prog(t, T_FR + 0.8, 0.5))
        r.math_row([("2/3", GREEN)], DX[1] + DW / 2, DY + DH + 110, 80 * max(g, 0.01), a * min(g, 1))
        if t >= T_OPEN2:
            r.glow(DX[1] + DW / 2, DY + DH / 2, 260, GREEN, 0.16 * ease(prog(t, T_OPEN2, 0.6)) * a)
    sw = ease_back(prog(t, 34.8, 0.5)) * a
    if sw > 0:
        mtext(r, "മാറുക!", W / 2, 1000, 110 * max(sw, 0.01), GREEN, min(sw, 1))


def mini_row(r, t, k):
    y = ROWY[k]
    t0 = ROW_T[k]
    a = ease(prog(t, t0, 0.35)) * (1 - ease(prog(t, T_ROWS_OUT, 0.4)))
    if a <= 0:
        return
    xs = [150, 260, 370]
    for j, x in enumerate(xs):
        col = GREEN if j == k else PINK
        r.rect(x - 42, y - 42, 84, 84, col, (0.45 if j == k else 0.18) * a, r=12)
        r.rect(x - 42, y - 42, 84, 84, col, 0.9 * a, r=12, fill=False, lw=3)
    r.rect(xs[0] - 50, y - 50, 100, 100, YELLOW, a, r=14, fill=False, lw=6)
    if k == 0 and t >= T_RES_A:
        mtext(r, "മാറിയാൽ തോൽവി", 640, y, 40, PINK, ease(prog(t, T_RES_A, 0.3)) * a, maxw=300)
    if k > 0 and t >= T_RES_BC:
        mtext(r, "മാറിയാൽ ജയം", 640, y, 40, GREEN, ease(prog(t, T_RES_BC, 0.3)) * a, maxw=300)
    if k == 0 and t >= 25.9:
        q = ease(prog(t, 25.9, 0.4))
        r.rect(95, y - 62, 770, 124, YELLOW, 0.9 * q * a, r=16, fill=False, lw=4)
        r.math_row([("1/3", YELLOW)], 960, y, 76, q * a)


def rows(r, t):
    for k in range(3):
        mini_row(r, t, k)
    a = ease(prog(t, T_BR, 0.4)) * (1 - ease(prog(t, T_ROWS_OUT, 0.4)))
    if a > 0:
        r.line(880, ROWY[1] - 40, 880, ROWY[2] + 40, GREEN, a, 6, ease(prog(t, T_BR, 0.5)))
        p = ease_back(prog(t, WOW_AT, 0.5))
        if p > 0:
            r.glow(960, (ROWY[1] + ROWY[2]) / 2, 200, GREEN, 0.18 * a)
            r.math_row([("2/3", GREEN)], 960, (ROWY[1] + ROWY[2]) / 2, 84 * max(p, 0.01), a * min(p, 1))


def grid(r, t):
    a = ease(prog(t, T_GRID, 0.4))
    if a <= 0:
        return
    s, g = 52, 8
    x0, y0 = (W - 10 * (s + g) + g) / 2, 380
    for i in range(100):
        x, y = x0 + (i % 10) * (s + g), y0 + (i // 10) * (s + g)
        if i == GRID_PICK:
            r.rect(x, y, s, s, ORANGE, 0.25 * a, r=8)
            r.rect(x - 4, y - 4, s + 8, s + 8, YELLOW, a, r=10, fill=False, lw=5)
        elif i == GRID_CAR:
            q = ease(prog(t, T_GOATS + 1.2, 0.5))
            r.rect(x, y, s, s, ORANGE, 0.25 * a, r=8)
            r.rect(x, y, s, s, ORANGE, 0.9 * a, r=8, fill=False, lw=3)
            r.glow(x + s / 2, y + s / 2, 70, GREEN, 0.35 * q * a)
            r.rect(x - 3, y - 3, s + 6, s + 6, GREEN, q * a, r=10, fill=False, lw=5)
        else:
            op = ease(prog(t, T_GOATS + (i % 97) * 0.009, 0.3))
            r.rect(x, y, s, s, ORANGE, (0.25 * (1 - op) + 0.12 * op) * a, r=8)
            r.rect(x, y, s, s, ORANGE if op < 0.5 else PINK, (0.9 * (1 - op) + 0.35 * op) * a, r=8, fill=False, lw=3)
    f = ease(prog(t, T_GRIDFR, 0.4))
    if f > 0:
        r.math_row([("1/100", YELLOW), ("      ", DIM), ("99/100", GREEN)], W / 2, 1000, 60, f)


def wow(r, t):
    p = prog(t, WOW_AT, 1.6)
    if 0 < p < 1:
        cols = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET]
        cx, cy = 960, (ROWY[1] + ROWY[2]) / 2
        for i in range(50):
            ang = i * 2.399963
            d = ease_out(p) * (200 + (i * 97 % 260))
            r.circle(cx + math.cos(ang) * d, cy + math.sin(ang) * d * 0.85, 7 * (1 - p) + 2, cols[i % 6], (1 - p) * 0.9)


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1300, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    doors(r, t)
    rows(r, t)
    grid(r, t)
    wow(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.3, 0.5, 4), ("pop", 0.6, 0.4, 6), ("pop", 0.9, 0.4, 8),
          ("chime", T_LEG1 + 0.1, 0.4, 7), ("pop", T_LEG2 + 0.1, 0.45, 4),
          ("whoosh", T_PICK - 0.1, 0.35), ("click", T_PICK + 0.1, 0.55, 8),
          ("whoosh", T_OPEN3 - 0.1, 0.4), ("pop", T_OPEN3 + 0.6, 0.55, 3),
          ("whoosh", T_ARROW - 0.1, 0.35), ("pop", T_ARROW + 0.6, 0.45, 9),
          ("pop", ROW_T[0], 0.45, 5), ("chime", T_RES_A, 0.45, 3),
          ("pop", ROW_T[1], 0.45, 7), ("pop", ROW_T[2], 0.45, 9), ("chime", T_RES_BC, 0.55, 10),
          ("whoosh", T_BR - 0.1, 0.35), ("riser", WOW_AT - 0.9, 0.6), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
          ("click", 25.95, 0.5, 6), ("whoosh", T_ROWS_OUT, 0.35),
          ("pop", T_FR + 0.1, 0.5, 6), ("pop", T_FR + 0.9, 0.5, 9),
          ("whoosh", T_OPEN2 - 0.1, 0.4), ("chime", T_OPEN2 + 0.7, 0.65, 12),
          ("whoosh", T_GRID - 0.1, 0.4), ("sparkle", T_GOATS, 0.4, 8), ("chime", T_GOATS + 1.3, 0.5, 11),
          ("pop", T_GRIDFR + 0.05, 0.5, 8), ("pop", QUESTION_AT + 0.05, 0.6, 7),
          ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "മോണ്ടി ഹാൾ പ്രശ്നം: വാതിൽ മാറണോ? 🚪🤯 #shorts"
CAPTION = """3 വാതിലുകൾ, 1 കാർ, 2 ആടുകൾ. നിങ്ങൾ ഒരു വാതിൽ തിരഞ്ഞെടുത്തു. എല്ലാം അറിയുന്ന അവതാരകൻ ആടുള്ള മറ്റൊരു വാതിൽ തുറന്നു. ഇനി മാറണോ? 🤔

ആദ്യം കാർ ഉള്ള വാതിൽ തിരഞ്ഞാൽ (സാധ്യത 1/3), മാറുന്നവർ തോൽക്കും.
ആട് ഉള്ള വാതിൽ തിരഞ്ഞാൽ (സാധ്യത 2/3), മാറുന്നവർ ജയിക്കും ✅
അതുകൊണ്ട് മാറിയാൽ ജയസാധ്യത 2/3!

🧠 നിങ്ങളുടെ ഊഴം: 100 വാതിലുകൾ ആണെങ്കിൽ മാറുമോ? കമന്റ് ചെയ്യൂ 👇

👍 ലൈക്ക് ചെയ്യൂ, ഷെയർ ചെയ്യൂ, @srj_edu_app ഫോളോ ചെയ്യൂ!"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #probability #montyhall #visualmath #learnmaths #srjedu #keralastudents #psc #education #reels"
