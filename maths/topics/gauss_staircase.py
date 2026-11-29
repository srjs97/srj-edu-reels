"""Topic: Gauss's trick, 1 + 2 + ... + n = n(n+1)/2, shown with two staircases that make a rectangle.

Facts checked (computed, not typed from memory): 1+2+3+4+5 = 15; two staircases of 5 rows make 5 x 6 = 30 tiles;
30 / 2 = 15; every row of the rectangle has 5+1 = 6 tiles (row r: r tiles + (6-r) tiles);
1+2+...+100 = 100 x 101 / 2 = 10100 / 2 = 5050 (100 rows x 101 columns);
ending question: 1+2+...+1000 = 1000 x 1001 / 2 = 500500.
"""
import math
from maths.engine import (W, H, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, SANS, MATH,
                          clamp, prog, ease, ease_out, ease_back, lerp, window)

assert sum(range(1, 6)) == 15 and 5 * 6 == 30 and 30 // 2 == 15
assert sum(range(1, 101)) == 100 * 101 // 2 == 5050 and 100 * 101 == 10100
assert sum(range(1, 1001)) == 500500

TITLE = "Gauss's 1 to 100 trick"
DURATION = 46.0
WOW_AT = 36.6
MUSIC_SEED = 2          # topic n = 2

N = 5
CELL = 82
X0 = (W - (N + 1) * CELL) // 2          # 294
Y0 = 620
COLS = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET]
ROW_T = [4.0, 5.2, 6.6, 8.2, 10.0]       # when each staircase row starts (row r has r+1 tiles)
STEP = 0.14
B_T0 = 13.0                               # second staircase flies in
HALVE_T = 20.0
GEN_T = 25.0
BIG_T = 31.8                              # switch to n = 100
BIG_X, BIG_Y, BIG_W, BIG_H = 240, 640, 606, 600   # 101 columns x 100 rows


def colB(r):
    return tuple(lerp(CYAN[j], VIOLET[j], r / 4) for j in range(3))


def draw_grid(r, t):
    fade = 1 - ease(prog(t, BIG_T - 0.6, 0.6))
    if fade <= 0 or t < ROW_T[0]:
        return
    halve = ease(prog(t, HALVE_T, 0.6))
    # staircase A
    for row in range(N):
        for c in range(row + 1):
            p = prog(t, ROW_T[row] + c * STEP, 0.28)
            if p <= 0:
                continue
            s = ease_back(p)
            side = (CELL - 8) * s
            x, y = X0 + c * CELL + CELL / 2, Y0 + row * CELL + CELL / 2
            a = clamp(p * 3) * fade
            r.rect(x - side / 2, y - side / 2, side, side, COLS[row], a * 0.92, r=10)
            r.rect(x - side / 2, y - side / 2, side, side, (1, 1, 1), a * 0.3, r=10, fill=False, lw=2)
    # staircase B flies in from the lower right
    for row in range(N):
        t0 = B_T0 + row * 0.25
        p = ease_out(prog(t, t0, 0.8))
        if p <= 0:
            continue
        for c in range(row + 1, N + 1):
            x = X0 + c * CELL + CELL / 2 + (1 - p) * 700
            y = Y0 + row * CELL + CELL / 2 + (1 - p) * 520
            side = CELL - 8
            a = clamp(p * 2.5) * fade * lerp(1, 0.22, halve)
            r.rect(x - side / 2, y - side / 2, side, side, colB(row), a * 0.92, r=10)
            r.rect(x - side / 2, y - side / 2, side, side, (1, 1, 1), a * 0.3, r=10, fill=False, lw=2)
    # row sums: every row of the rectangle holds 6 tiles
    for row in range(N):
        a = window(t, 15.4 + row * 0.25, HALVE_T - 0.3, 0.3) * fade
        if a > 0:
            r.text("6", X0 + (N + 1) * CELL + 40, Y0 + row * CELL + CELL / 2, 50, YELLOW, a, MATH, bold=True)
    # side labels
    la = window(t, 15.0, HALVE_T - 0.3, 0.3) * fade
    r.text("5", X0 - 44, Y0 + N * CELL / 2, 56, CYAN, la, MATH)
    r.text("6", X0 + (N + 1) * CELL / 2, Y0 + N * CELL + 46, 56, PINK, la, MATH)
    # general labels n and n+1
    gb = window(t, GEN_T, BIG_T - 0.4, 0.4) * fade
    r.text("n", X0 - 44, Y0 + N * CELL / 2, 60, CYAN, gb, MATH, italic=True)
    r.text("n + 1", X0 + (N + 1) * CELL / 2, Y0 + N * CELL + 50, 56, PINK, gb, MATH, italic=True)


def draw_big(r, t):
    """100 x 101 rectangle made of two staircases, revealed row by row."""
    if t < BIG_T + 0.4:
        return
    cw, ch = BIG_W / 101, BIG_H / 100
    dim = lerp(1, 0.07, ease(prog(t, 39.6, 0.8)))
    for i in range(100):
        p = prog(t, BIG_T + 0.4 + i * 0.03, 0.25)
        if p <= 0:
            break
        a = ease(p) * dim
        h = i / 99
        ca = tuple(lerp(ORANGE[j], PINK[j], h) for j in range(3))
        cb = tuple(lerp(CYAN[j], VIOLET[j], h) for j in range(3))
        y = BIG_Y + i * ch
        r.rect(BIG_X, y + 0.5, (i + 1) * cw, ch - 1, ca, a * 0.95)
        r.rect(BIG_X + (i + 1) * cw, y + 0.5, (100 - i) * cw, ch - 1, cb, a * 0.55)


def particles(r, t, t0, cx, cy):
    p = prog(t, t0, 1.6)
    if p <= 0 or p >= 1:
        return
    for i in range(70):
        ang = i * 2.399963
        sp = 300 + (i * 97 % 400)
        d = ease_out(p) * sp
        r.circle(cx + math.cos(ang) * d, cy + math.sin(ang) * d, 7 * (1 - p) + 2, COLS[i % 6], (1 - p) * 0.9)


def top_equation(r, t):
    y = 380
    if 3.4 <= t < 12.8:   # running sum while the staircase grows
        last = 0
        for k in range(5):
            if t >= ROW_T[k]:
                last = k + 1
        parts = []
        for k in range(1, last + 1):
            if k > 1:
                parts.append((" + ", WHITE))
            parts.append((str(k), COLS[k - 1]))
        a = ease(prog(t, 3.4, 0.4)) * (1 - ease(prog(t, 12.4, 0.4)))
        r.math_row(parts, W / 2, y, 80, a)
    elif 12.8 <= t < HALVE_T - 0.2:
        a1 = window(t, 12.8, HALVE_T - 0.2, 0.4)
        r.math_row([("2 × (1+2+3+4+5)", WHITE)], W / 2, y - 40, 66, a1 * ease(prog(t, 14.8, 0.4)))
        r.math_row([("= 5 × 6 = ", WHITE), ("30", YELLOW)], W / 2, y + 60, 74, a1 * ease(prog(t, 17.4, 0.4)))
    elif HALVE_T - 0.2 <= t < GEN_T - 0.2:
        a = window(t, HALVE_T - 0.2, GEN_T - 0.2, 0.4)
        r.math_row([("30 ÷ 2 = ", WHITE), ("15", YELLOW)], W / 2, y - 30, 82, a * ease(prog(t, HALVE_T + 0.4, 0.4)))
        r.math_row([("1+2+3+4+5 = ", WHITE), ("15", YELLOW)], W / 2, y + 70, 66, a * ease(prog(t, HALVE_T + 2.4, 0.4)))
    elif GEN_T - 0.2 <= t < BIG_T:
        a = window(t, GEN_T - 0.2, BIG_T - 0.1, 0.4)
        r.math_row([("n", CYAN), (" × ", DIM), ("(n + 1)", PINK), (" ÷ 2", WHITE)], W / 2, y - 30, 80,
                   a * ease(prog(t, GEN_T + 0.4, 0.4)))
        r.math_row([("1 + 2 + … + n", WHITE)], W / 2, y + 70, 66, a * ease(prog(t, GEN_T + 2.2, 0.4)))
    elif BIG_T <= t < 39.7:
        a = ease(prog(t, BIG_T, 0.4)) * (1 - ease(prog(t, 39.3, 0.4)))
        r.math_row([("1 + 2 + 3 + … + 100", WHITE)], W / 2, y - 60, 70, a)
        r.math_row([("= 100 × 101 ÷ 2", ORANGE)], W / 2, y + 30, 66, a * ease(prog(t, BIG_T + 1.4, 0.4)))
        reveal = ease(prog(t, WOW_AT, 0.25))
        if reveal <= 0:
            if t >= 34.8:
                r.math_row([("10100 ÷ 2 = ", WHITE), ("?", ORANGE)], W / 2, y + 130, 80,
                           a * ease(prog(t, 34.8, 0.3)) * (0.6 + 0.4 * math.sin(t * 8)))
        else:
            r.math_row([("10100 ÷ 2 = ", WHITE), ("5050", YELLOW)], W / 2, y + 130,
                       lerp(60, 100, ease_back(prog(t, WOW_AT, 0.4))), a * reveal)


def scene(r, t):
    draw_grid(r, t)
    draw_big(r, t)
    particles(r, t, WOW_AT, W / 2, BIG_Y + BIG_H / 2)
    # hook
    if t < 3.6:
        out = ease(prog(t, 3.0, 0.5))
        y = lerp(860, 600, out)
        terms = ["1", "2", "3", "…", "100"]
        parts = []
        for i, s in enumerate(terms):
            if t >= 0.15 + i * 0.25 or t < 0.001:
                if parts:
                    parts.append((" + ", DIM))
                parts.append((s, COLS[i % 6] if s != "…" else WHITE))
        r.math_row(parts, W / 2, y, 96, 1 - out)
        qa = (1 if t < 0.001 else ease_back(prog(t, 1.5, 0.35))) * (1 - out)
        r.glow(W / 2, y + 190, 200, ORANGE, 0.35 * qa)
        r.math_row([("= ?", ORANGE)], W / 2, y + 190, 150 * max(qa, 0.01), qa)
    top_equation(r, t)
    # ending formula (template draws the question end card below it)
    if t >= 39.8:
        a = ease(prog(t, 39.9, 0.5))
        r.glow(W / 2, 820, 420, ORANGE, 0.18 * a)
        r.math_row([("1 + 2 + 3 + … + n", WHITE)], W / 2, 760, 74, a)
        r.math_row([("= ", DIM), ("n(n + 1)", ORANGE), (" ÷ 2", WHITE)], W / 2, 870, 84, a)


TAG = "GAUSS'S TRICK  ×  SUM OF 1 TO n"
QUESTION_AT = 43.0
QUESTION = "What is 1 + 2 + 3 + … + 1000?"
CAPTIONS = [
    ("Can you add these in 3 seconds?", 0.0, 3.3),
    ("Start with a staircase: 1, 2, 3, 4, 5", 3.7, 11.5),
    ("1 + 2 + 3 + 4 + 5 = 15 tiles", 11.6, 12.9),
    ("Flip a copy and fit it in...", 13.0, 15.0),
    ("A rectangle: 5 rows of 6 tiles", 15.1, 17.3),
    ("The rectangle is 5 × 6 = 30 tiles", 17.4, 19.9),
    ("Our staircase is half: 30 ÷ 2 = 15", 20.2, 24.8),
    ("Same for any n: n(n + 1) ÷ 2", 25.2, 31.4),
    ("Now 1 to 100: a 100 × 101 rectangle", 32.0, 34.7),
    ("100 × 101 = 10100 tiles, half is ...", 34.8, WOW_AT),
    ("...5050!", WOW_AT + 0.2, 39.5),
    ("Add 1 to n: n(n + 1) ÷ 2", 40.2, 42.9),
]


def sfx():
    ev = [("click", 0.15 + i * 0.25, 0.6, i * 2) for i in range(5)]
    ev += [("pop", 1.5, 0.8, 0), ("whoosh", 3.0, 0.5)]
    scale = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26, 28, 31, 33]
    idx = 0
    for k in range(N):
        for c in range(k + 1):
            ev.append(("pop", ROW_T[k] + c * STEP, 0.55, scale[idx] - 5))
            idx += 1
        ev.append(("chime", ROW_T[k] + (k + 1) * STEP + 0.2, 0.5, [0, 2, 4, 7, 9][k]))
    ev += [("whoosh", B_T0 - 0.1, 0.55)]
    for row in range(N):
        ev.append(("pop", B_T0 + row * 0.25 + 0.55, 0.5, 4 + row * 2))
    ev += [("chime", B_T0 + 1.9, 0.7, 12), ("sparkle", B_T0 + 1.95, 0.5, 4)]
    for row in range(N):
        ev.append(("click", 15.4 + row * 0.25, 0.5, row * 2))
    ev += [("pop", 17.4, 0.6, 5), ("whoosh", HALVE_T - 0.1, 0.45), ("click", HALVE_T + 0.4, 0.5),
           ("chime", HALVE_T + 0.5, 0.6, 7), ("pop", HALVE_T + 2.4, 0.5, 9), ("chime", HALVE_T + 2.5, 0.6, 12),
           ("whoosh", GEN_T - 0.1, 0.5), ("click", GEN_T + 0.4, 0.5), ("pop", GEN_T + 2.2, 0.5, 7),
           ("whoosh", BIG_T - 0.2, 0.55)]
    for i in range(0, 100, 5):
        ev.append(("tick", BIG_T + 0.4 + i * 0.03, 0.4, i // 5 % 12))
    ev += [("sparkle", BIG_T + 1.4, 0.5, 5), ("click", 34.8, 0.5, 3),
           ("riser", WOW_AT, 0.75), ("boom", WOW_AT, 0.95), ("sparkle", WOW_AT + 0.05, 0.6, 12),
           ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", 39.6, 0.4), ("chime", 39.95, 0.6, 0)]
    return ev


YT_TITLE = "Add 1 to 100 in 10 seconds 🤯 Gauss's trick #shorts"
CAPTION = """Can you add 1 + 2 + 3 + … + 100 in a few seconds? 🤯

Build a staircase of tiles: 1, 2, 3, … Flip a copy and fit it in, and the two staircases make one rectangle.
For 5 rows it is 5 × 6 = 30 tiles, so the staircase is half: 15.
For 100 rows the rectangle is 100 × 101 = 10100, and half of it is 5050 ✅
So 1 + 2 + … + n = n(n + 1) ÷ 2.

🧠 Your turn: what is 1 + 2 + 3 + … + 1000? Comment below 👇

📌 Save this for your next maths exam
🔔 Follow @srj_edu_app for a new maths visual every night"""
HASHTAGS = "#maths #math #mathematics #mathtricks #visualmath #gauss #sumofnumbers #mathproof #learnmaths #srjedu #keralastudents #psc #education #reels"
