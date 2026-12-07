"""Topic 10: (a+b)^2 is not a^2+b^2 (Malayalam voice-over version, Suraj's clone voice, 2026-12-07).

Facts checked in Python: a=3, b=2: (3+2)^2 = 25, 3^2 + 2^2 = 9 + 4 = 13, 25 - 13 = 12 = 2 x (3 x 2) = 6 + 6.
(a+b)^2 = a^2 + 2ab + b^2. 21^2 = (20+1)^2 = 400 + 40 + 1 = 441 (2 x 20 x 1 = 40).
Closing question: 31^2 = 961 (not shown).
Scene timings come from the pauses of the recorded voice (13 script sentences, 64.55 s of speech).
"""
import math
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          prog, ease, ease_out, ease_back)
from maths.mltext import mtext

A, B = 3, 2
assert (A + B) ** 2 == 25 and A * A + B * B == 13 and 25 - 13 == 12 == 2 * A * B and A * B == 6
assert 21 ** 2 == 441 == 20 ** 2 + 2 * 20 * 1 + 1 ** 2 and 31 ** 2 == 961

TITLE = "(a+b)² = a² + b² ആണോ?"
TAG = "ബീജഗണിതം"
VOICE_END = 64.55
DURATION = 66.9
WOW_AT = 41.98
MUSIC_SEED = 1  # topic 10 mod 3
QUESTION_AT = 55.33
QUESTION = "31-ന്റെ വർഗം = ?"

S = [(0.0, 3.39), (4.32, 5.34), (5.95, 7.93), (8.78, 14.2), (14.89, 17.98), (18.8, 24.32), (25.08, 26.61),
     (27.52, 34.14), (34.99, 38.36), (39.05, 44.47), (45.42, 48.74), (49.64, 54.62), (55.33, 59.86), (60.41, 64.55)]

CAPTIONS = [
    ("ഇത് ശരിയാണോ?", 0.0, 3.39),
    ("മിക്കവരും ഇവിടെ തെറ്റിക്കും!", 4.0, 5.8),
    ("ഒരു ചിത്രം വരച്ച് നോക്കാം", 5.95, 7.93),
    ("വശം 3 + 2 = 5 ഉള്ള സമചതുരം", 8.78, 14.2),
    ("പരപ്പളവ് 5 × 5 = 25", 14.89, 17.98),
    ("3-ന്റെ വർഗം 9, 2-ന്റെ വർഗം 4, ആകെ 13 മാത്രം", 18.8, 24.32),
    ("ബാക്കി 12 എവിടെ പോയി?", 25.08, 26.61),
    ("രണ്ട് ദീർഘചതുരങ്ങൾ: 3 × 2 = 6", 27.52, 34.14),
    ("6 + 6 = 12, കാണാതെ പോയ ഭാഗം!", 34.99, 38.36),
    ("ഇതാണ് ശരിയായ സൂത്രവാക്യം", 39.05, 44.47),
    ("21-ന്റെ വർഗം മനസ്സിൽ കണ്ടുപിടിക്കാം", 45.42, 48.74),
    ("400 + 40 + 1 = 441", 49.64, 54.62),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 55.33, 59.86),
    ("ലൈക്ക് ചെയ്യൂ, ഷെയർ ചെയ്യൂ, ഫോളോ ചെയ്യൂ", 60.41, 64.55),
]

U = 120
X0, Y0 = W / 2 - 5 * U / 2, 340
SA, SB = A * U, B * U
EQ_Y = 1180
# regions: (x, y, w, h, colour)
REG_A = (X0, Y0, SA, SA, ORANGE)
REG_B1 = (X0 + SA, Y0, SB, SA, PINK)
REG_B2 = (X0, Y0 + SA, SA, SB, PINK)
REG_C = (X0 + SA, Y0 + SA, SB, SB, CYAN)

T_SQUARE = 5.95
T_3, T_2, T_5 = 8.9, 9.4, 11.0
T_CELLS, T_25 = 15.9, 17.28
T_9, T_4, T_13 = 20.38, 22.3, 23.6
T_Q = 25.08
T_B1, T_B2, T_32, T_6 = 28.0, 29.0, 32.37, 33.84
T_66, T_12 = 34.99, 35.83
T_FORM = 39.2
T_21 = 45.42
T_400, T_40, T_1, T_441 = 49.64, 50.84, 51.95, 53.32


def win(t, a, b, f=0.3):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def hook(r, t):
    a = 1 - ease(prog(t, 5.6, 0.4))
    if a <= 0:
        return
    pul = 1 + 0.06 * math.sin(t * 5)
    r.glow(W / 2, 640, 340, YELLOW, 0.10 * a)
    r.math_row([("(a + b)", WHITE), ("2", WHITE, "sup"), (" = ", DIM), ("a", ORANGE), ("2", ORANGE, "sup"),
                (" + ", DIM), ("b", CYAN), ("2", CYAN, "sup")], W / 2, 600, 96, a)
    r.text("?", W / 2, 800, 150 * pul, YELLOW, a, MATH, bold=True)


def square(r, t):
    p = ease(prog(t, T_SQUARE, 1.2))
    if p <= 0:
        return
    al = 1.0
    x1, y1 = X0 + 5 * U, Y0 + 5 * U
    # unit grid (area count)
    if t >= T_CELLS:
        for i in range(25):
            q = ease(prog(t, T_CELLS + i * 0.045, 0.25))
            if q <= 0:
                continue
            cx, cy = X0 + (i % 5) * U, Y0 + (i // 5) * U
            r.rect(cx + 4, cy + 4, U - 8, U - 8, WHITE, 0.07 * q, r=8)
            if t < 18.6:
                r.rect(cx + 4, cy + 4, U - 8, U - 8, YELLOW, 0.25 * q * (1 - ease(prog(t, 18.0, 0.5))), r=8, fill=False, lw=2)
    # region fills
    fills = [(REG_A, T_9 - 0.6), (REG_C, T_4 - 0.6), (REG_B1, T_B1), (REG_B2, T_B2)]
    for (x, y, w, h, col), tt in fills:
        q = ease_back(prog(t, tt, 0.5))
        if q <= 0:
            continue
        s = min(q, 1.15)
        cx, cy = x + w / 2, y + h / 2
        ww, hh = (w - 10) * s, (h - 10) * s
        pul = 0
        if col == PINK and T_66 <= t < 37:
            pul = 0.15 * math.sin(math.pi * min(max((t - (T_66 if x == X0 + SA else T_66 + 0.35)) / 0.4, 0), 1))
        r.rect(cx - ww / 2, cy - hh / 2, ww, hh, col, (0.30 + pul) * min(q, 1), r=10)
        r.rect(cx - ww / 2, cy - hh / 2, ww, hh, col, 0.9 * min(q, 1), r=10, fill=False, lw=4)
    # missing pieces: dashed "?" before they are found
    if T_Q - 0.3 <= t < T_B2 + 0.4:
        for (x, y, w, h, col), tt in ((REG_B1, T_B1), (REG_B2, T_B2)):
            if t >= tt + 0.3:
                continue
            a = ease(prog(t, T_Q - 0.3, 0.3))
            pul = 1 + 0.12 * math.sin(t * 7)
            r.rect(x + 8, y + 8, w - 16, h - 16, PINK, 0.8 * a, r=10, fill=False, lw=3)
            r.text("?", x + w / 2, y + h / 2, 110 * pul, PINK, a, MATH, bold=True)
    # outer square (drawn as it appears)
    pts = [(X0, Y0), (x1, Y0), (x1, y1), (X0, y1), (X0, Y0)]
    for k in range(4):
        q = min(max(p * 4 - k, 0), 1)
        if q > 0:
            (ax, ay), (bx, by) = pts[k], pts[k + 1]
            r.line(ax, ay, bx, by, WHITE, al, 6, q)
    # split lines a | b
    q = ease(prog(t, T_3, 0.6))
    if q > 0:
        r.line(X0 + SA, Y0, X0 + SA, y1, DIM, 0.8, 3, q)
        r.line(X0, Y0 + SA, x1, Y0 + SA, DIM, 0.8, 3, q)
    side_labels(r, t)
    region_labels(r, t)


def side_labels(r, t):
    if t < T_3:
        return
    if t < WOW_AT:
        la, lb = str(A), str(B)
    elif t < T_21 or t >= QUESTION_AT:
        la, lb = "a", "b"
    else:
        la, lb = "20", "1"
    k = 1.0
    for tt in (WOW_AT, T_21, QUESTION_AT):
        if tt <= t < tt + 0.5:
            k = ease_back(prog(t, tt, 0.45))
    pa = ease_back(prog(t, T_3, 0.45)) * k
    pb = ease_back(prog(t, T_2, 0.45)) * k
    ital = la == "a"
    for (s, col, p) in ((la, ORANGE, pa), (lb, CYAN, pb)):
        if p <= 0:
            continue
        sz = 60 * max(p, 0.01)
        if s == la:
            r.text(s, X0 + SA / 2, Y0 - 42, sz, col, min(p, 1), MATH, bold=True, italic=ital)
            r.text(s, X0 - 44, Y0 + SA / 2, sz, col, min(p, 1), MATH, bold=True, italic=ital)
        else:
            r.text(s, X0 + SA + SB / 2, Y0 - 42, sz, col, min(p, 1), MATH, bold=True, italic=ital)
            r.text(s, X0 - 44, Y0 + SA + SB / 2, sz, col, min(p, 1), MATH, bold=True, italic=ital)
    p5 = win(t, T_5, 15.2, 0.35)
    if p5 > 0:
        x1 = X0 + 5 * U
        r.line(x1 + 40, Y0, x1 + 40, Y0 + 5 * U, YELLOW, 0.9 * p5, 4, ease(prog(t, T_5, 0.5)))
        r.text("5", x1 + 80, Y0 + 5 * U / 2, 64, YELLOW, p5, MATH, bold=True)


def _label(r, reg, parts, p, size=70):
    x, y, w, h, _ = reg
    if p <= 0:
        return
    r.math_row(parts, x + w / 2, y + h / 2, size * max(p, 0.01), min(p, 1), maxw=w - 20)


def region_labels(r, t):
    def pop(tt):
        return ease_back(prog(t, tt, 0.45))
    if t < WOW_AT:
        _label(r, REG_A, [("9", WHITE)], pop(T_9), 90)
        _label(r, REG_C, [("4", WHITE)], pop(T_4), 90)
        for reg, tt in ((REG_B1, T_B1), (REG_B2, T_B2)):
            if t >= T_6:
                _label(r, reg, [("6", WHITE)], pop(T_6), 90)
            elif t >= T_32:
                _label(r, reg, [("3×2", WHITE)], pop(T_32), 64)
    elif t < T_400 or t >= QUESTION_AT:
        p = pop(QUESTION_AT) if t >= QUESTION_AT else pop(WOW_AT)
        _label(r, REG_A, [("a", WHITE), ("2", WHITE, "sup")], p, 90)
        _label(r, REG_B1, [("ab", WHITE)], p, 76)
        _label(r, REG_B2, [("ab", WHITE)], p, 76)
        _label(r, REG_C, [("b", WHITE), ("2", WHITE, "sup")], p, 76)
    else:
        _label(r, REG_A, [("400", WHITE)], pop(T_400), 86)
        _label(r, REG_B1, [("20", WHITE)], pop(T_40), 70)
        _label(r, REG_B2, [("20", WHITE)], pop(T_40), 70)
        _label(r, REG_C, [("1", WHITE)], pop(T_1), 70)


def eq(r, t):
    """Equation line under the square (y 1180), built in sync with the voice."""
    def on(tt):
        return t >= tt
    rows = [
        (8.78, 14.4, [(T_3, [("3", ORANGE)]), (T_2, [(" + ", DIM), ("2", CYAN)]), (T_5, [(" = ", DIM), ("5", YELLOW)])]),
        (14.89, 18.2, [(T_CELLS, [("5 × 5", WHITE)]), (T_25, [(" = ", DIM), ("25", YELLOW)])]),
        (18.8, 24.6, [(T_9, [("9", ORANGE)]), (T_4, [(" + ", DIM), ("4", CYAN)]), (T_13, [(" = ", DIM), ("13", YELLOW)])]),
        (25.08, 27.3, [(25.08, [("25 − 13", WHITE), (" = ", DIM), ("12 ?", PINK)])]),
        (27.52, 34.6, [(T_32, [("3 × 2", PINK)]), (T_6, [(" = ", DIM), ("6", YELLOW)])]),
        (34.99, 38.8, [(T_66, [("6 + 6", PINK)]), (T_12, [(" = ", DIM), ("12", YELLOW)])]),
    ]
    for a, b, steps in rows:
        al = win(t, a, b, 0.3)
        if al <= 0:
            continue
        parts = []
        for tt, ps in steps:
            if on(tt):
                parts += ps
        if parts:
            r.math_row(parts, W / 2, EQ_Y, 90, al)
    # the formula
    if T_FORM <= t < QUESTION_AT:
        a = ease(prog(t, T_FORM, 0.4)) * (1 - ease(prog(t, QUESTION_AT - 0.4, 0.4)))
        y = EQ_Y - (EQ_Y - 1060) * ease(prog(t, 44.6, 0.6))
        sz = 84 - 22 * ease(prog(t, 44.6, 0.6))
        parts = [("(a + b)", WHITE), ("2", WHITE, "sup")]
        if t >= WOW_AT:
            parts += [(" = ", DIM), ("a", ORANGE), ("2", ORANGE, "sup"), (" + ", DIM), ("2ab", PINK),
                      (" + ", DIM), ("b", CYAN), ("2", CYAN, "sup")]
            s = ease_back(prog(t, WOW_AT, 0.5))
            r.glow(W / 2, y, 360, YELLOW, 0.16 * a * min(s, 1))
        r.math_row(parts, W / 2, y, sz, a)
    # 21 squared
    if T_21 <= t < QUESTION_AT:
        a = ease(prog(t, T_21, 0.4)) * (1 - ease(prog(t, QUESTION_AT - 0.4, 0.4)))
        parts = [("21", WHITE), ("2", WHITE, "sup"), (" = ", DIM)]
        if t < T_400:
            parts += [("(", WHITE), ("20", ORANGE), (" + ", DIM), ("1", CYAN), (")", WHITE), ("2", WHITE, "sup")]
        else:
            parts += [("400", ORANGE)]
            if on(T_40):
                parts += [(" + ", DIM), ("40", PINK)]
            if on(T_1):
                parts += [(" + ", DIM), ("1", CYAN)]
        r.math_row(parts, W / 2, 1210, 84, a)
        p = ease_back(prog(t, T_441, 0.5))
        if p > 0:
            r.glow(W / 2, 1320, 220, YELLOW, 0.16 * a * min(p, 1))
            r.math_row([("= ", DIM), ("441", YELLOW)], W / 2, 1320, 100 * max(p, 0.01), a * min(p, 1))


def wow(r, t):
    p = prog(t, WOW_AT, 1.6)
    if 0 < p < 1:
        cols = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET]
        cx, cy = W / 2, Y0 + 5 * U / 2
        for i in range(60):
            ang = i * 2.399963
            d = ease_out(p) * (300 + (i * 97 % 360))
            r.circle(cx + math.cos(ang) * d, cy + math.sin(ang) * d * 0.85, 7 * (1 - p) + 2, cols[i % 6], (1 - p) * 0.9)


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1300, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    square(r, t)
    eq(r, t)
    wow(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):  # no `scene` attribute on the module: engine uses this path and skips template.check
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.3, 0.5, 4), ("whoosh", 5.8, 0.4), ("chime", 7.1, 0.4, 7),
          ("pop", T_3, 0.6, 3), ("pop", T_2, 0.6, 5), ("chime", T_5, 0.55, 9), ("whoosh", 14.7, 0.35)]
    for i in range(0, 25, 3):
        ev.append(("click", T_CELLS + i * 0.045, 0.35, i // 3))
    ev += [("chime", T_25, 0.6, 11), ("whoosh", 18.7, 0.35),
           ("pop", T_9 - 0.6, 0.55, 3), ("click", T_9, 0.5, 6), ("pop", T_4 - 0.6, 0.55, 5), ("click", T_4, 0.5, 8),
           ("chime", T_13, 0.55, 10), ("whoosh", T_Q - 0.1, 0.4), ("pop", T_Q + 0.2, 0.5, 2),
           ("whoosh", 27.4, 0.35), ("pop", T_B1, 0.65, 6), ("pop", T_B2, 0.65, 8),
           ("click", T_32, 0.5, 7), ("chime", T_6, 0.55, 10),
           ("pop", T_66, 0.5, 6), ("pop", T_66 + 0.35, 0.5, 8), ("chime", T_12, 0.6, 12),
           ("whoosh", T_FORM - 0.1, 0.4), ("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
           ("whoosh", T_21 - 0.1, 0.4), ("pop", T_21 + 0.1, 0.5, 5),
           ("click", T_400, 0.5, 6), ("click", T_40, 0.5, 8), ("click", T_1, 0.5, 10), ("chime", T_441, 0.65, 14),
           ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7), ("chime", QUESTION_AT + 0.6, 0.5, 12),
           ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "(a+b)² = a² + b² ആണോ? 🤯 ചിത്രം കണ്ടാൽ മനസ്സിലാകും #shorts"
CAPTION = """(a+b)² = a² + b² ആണോ? മിക്കവരും ഇവിടെ തെറ്റിക്കും! 🤯

വശം 3 + 2 = 5 ഉള്ള സമചതുരത്തിന്റെ പരപ്പളവ് 25.
പക്ഷേ 3² + 2² = 9 + 4 = 13 മാത്രം. ബാക്കി 12 എവിടെ?
മൂലകളിലെ രണ്ട് ദീർഘചതുരങ്ങൾ: 3 × 2 = 6, 6 + 6 = 12 ✅
അതുകൊണ്ട് (a+b)² = a² + 2ab + b²

⚡ ട്രിക്ക്: 21² = 400 + 40 + 1 = 441

🧠 നിങ്ങളുടെ ഊഴം: 31-ന്റെ വർഗം എത്ര? കമന്റ് ചെയ്യൂ 👇

👍 ലൈക്ക് ചെയ്യൂ, ഷെയർ ചെയ്യൂ, @srj_edu_app ഫോളോ ചെയ്യൂ!"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #algebra #visualmath #learnmaths #srjedu #keralastudents #psc #education #reels"
