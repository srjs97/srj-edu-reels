"""Topic 36: Rule of 72 (Malayalam voice-over version, Suraj's clone voice, 2026-12-19).

Facts checked in Python: 72/8 = 9; 1.08**9 = 1.9990 (about 2x); exact doubling time ln2/ln1.08 = 9.0065 years;
10000 -> about 20000 (10000*1.08**9 = 19990); 72/12 = 6 (1.12**6 = 1.974; exact 6.116 years).
Scene cuts from silencedetect on the recorded voice (sentence pauses 0.4-0.7 s).
"""
import math
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

TITLE = "Rule of 72"
TAG = "പണം ഇരട്ടിയാകാൻ"
VOICE_END = 41.9
DURATION = 44.0
WOW_AT = 23.3
MUSIC_SEED = 0
QUESTION_AT = 33.0
QUESTION = "12% പലിശ: എത്ര വർഷം?"

CAPTIONS = [
    ("പണം ഇരട്ടിയാകാൻ എത്ര വർഷം വേണം?", 0.0, 2.9),
    ("ഒരു എളുപ്പ വഴിയുണ്ട്: 72-ന്റെ നിയമം", 3.25, 7.1),
    ("72 നെ പലിശ നിരക്ക് കൊണ്ട് ഹരിക്കുക", 7.6, 10.5),
    ("8% പലിശ: 72 ÷ 8 = 9", 10.93, 15.6),
    ("9 വർഷം കൊണ്ട് പണം ഇരട്ടി", 15.98, 19.3),
    ("10000 രൂപ, ഏകദേശം 20000 രൂപയാകും", 19.87, 24.7),
    ("കൃത്യമായ കണക്ക്: 9.006 വർഷം", 25.03, 29.6),
    ("ഈ നിയമം എത്ര കൃത്യം!", 29.85, 32.9),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 33.3, 37.0),
    ("ലൈക്ക് ചെയ്യൂ, ഷെയർ ചെയ്യൂ, ഫോളോ ചെയ്യൂ", 37.09, 43.6),
]

X0, X1, YB = 130, 950, 1180      # curve: years 0..9
YSCALE = 360                     # value 1 -> 2 spans 360 px


def win(t, a, b, f=0.25):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def row(r, parts, y, size, a):
    r.math_row(parts, W / 2, y, size, a)


def hook(r, t):
    if t >= 7.4:
        return
    a = 1 - ease(prog(t, 7.0, 0.35))
    p0 = 1 if t < 0.001 else ease_back(prog(t, 0.2, 0.4))
    p1 = 1 if t < 0.001 else ease_back(prog(t, 1.2, 0.4))
    r.glow(W / 2, 640, 360, YELLOW, 0.22 * a * p0)
    row(r, [("10000", WHITE)], 560, 150 * max(p0, 0.01), a * p0)
    row(r, [("→", DIM)], 760, 110 * max(p1, 0.01), a * p1)
    row(r, [("20000", YELLOW), (" ?", WHITE)], 960, 150 * max(p1, 0.01), a * p1)
    if t >= 3.25:
        b = ease_back(prog(t, 3.4, 0.45))
        r.glow(W / 2, 1180, 300, ORANGE, 0.3 * a * b)
        row(r, [("72", ORANGE)], 1180, 210 * max(b, 0.01), a * b)


def formula(r, t):
    if not (7.5 <= t < 15.7):
        return
    a = win(t, 7.5, 15.7, 0.3)
    y = 600
    p72 = ease_back(prog(t, 7.6, 0.4))
    r.glow(W / 2, y, 380, ORANGE, 0.16 * a)
    parts = [("72", ORANGE), (" ÷ ", DIM)]
    if t >= 8.6:
        parts.append(("8" if t >= 12.4 else "%", CYAN))
    if t >= 14.7:
        parts += [(" = ", DIM), ("9", YELLOW)]
    row(r, parts, y, 170 * max(p72, 0.01), a)
    if 8.6 <= t < 12.4:
        mtext(r, "പലിശ നിരക്ക്", W / 2 + 190, y + 150, 44, CYAN, a * ease(prog(t, 8.6, 0.4)))
    if t >= 11.0:
        mtext(r, "8% പലിശ", W / 2, 860, 60, CYAN, a * ease(prog(t, 11.0, 0.4)))
    if t >= 14.8:
        mtext(r, "വർഷം", W / 2, 1000, 70, YELLOW, a * ease(prog(t, 14.8, 0.4)))


def value(t):
    return 1.08 ** t


def curve(r, t):
    if not (15.9 <= t < 24.7):
        return
    a = ease(prog(t, 15.9, 0.4)) * (1 - ease(prog(t, 24.2, 0.5)))
    r.line(X0, YB, X1 + 20, YB, WHITE, 0.35 * a, 4)
    r.line(X0, YB, X0, YB - YSCALE - 150, WHITE, 0.35 * a, 4)
    for y in range(10):
        x = X0 + (X1 - X0) * y / 9
        r.line(x, YB, x, YB + 14, WHITE, 0.4 * a, 3)
    r.text("0", X0, YB + 50, 36, DIM, a, MATH)
    r.text("9", X1, YB + 50, 36, YELLOW, a, MATH)
    mtext(r, "വർഷം", (X0 + X1) / 2, YB + 60, 38, DIM, a)
    pr = ease(prog(t, 16.0, 2.9))
    n = 60
    pts = []
    for i in range(int(n * pr) + 1):
        yy = 9 * i / n
        pts.append((X0 + (X1 - X0) * yy / 9, YB - (value(yy) - 1) * YSCALE / (value(9) - 1) * (value(9) - 1) / 1.0 * 1.0))
    # value 1 at YB-0 ... value ~2 at YB-(0.999*YSCALE)
    pts = [(x, YB - (value(9 * i / n) - 1) * YSCALE) for i, (x, _) in enumerate(pts)]
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        r.line(xa, ya, xb, yb, ORANGE, a, 9)
    if pts:
        x, y = pts[-1]
        r.glow(x, y, 70, YELLOW, 0.5 * a)
        r.circle(x, y, 14, YELLOW, a)
    # doubling guide
    yd = YB - 0.999 * YSCALE
    g = ease(prog(t, 18.6, 0.4)) * a
    r.rect(X0, yd - 2, X1 - X0, 4, CYAN, 0.35 * g)
    r.text("2×", X0 - 20, yd, 48, CYAN, g, MATH)
    r.text("1×", X0 - 20, YB, 48, DIM, a, MATH)
    if t >= 18.3:
        mtext(r, "9 വർഷം", X1 - 90, yd - 80, 56, YELLOW, g * (1 - ease(prog(t, 22.8, 0.3))))
    # years row in the 10000 -> 20000 phase
    if 19.9 <= t:
        b = ease(prog(t, 19.9, 0.4)) * a
        row(r, [("10000", WHITE)], 420, 120, b)
        if t >= 21.5:
            row(r, [("↓", DIM)], 530, 90, ease(prog(t, 21.5, 0.3)) * a)


def wow(r, t):
    if t < WOW_AT or t >= 25.0:
        return
    a = win(t, WOW_AT, 25.0, 0.35)
    s = ease_back(prog(t, WOW_AT, 0.45))
    r.glow(W / 2, 650, 420, YELLOW, 0.25 * a)
    row(r, [("20000", YELLOW)], 650, 160 * max(s, 0.01), a)
    p = prog(t, WOW_AT, 1.6)
    if 0 < p < 1:
        for i in range(70):
            ang = i * 2.399963
            d = ease_out(p) * (300 + (i * 97 % 400))
            col = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET][i % 6]
            r.circle(W / 2 + math.cos(ang) * d, 650 + math.sin(ang) * d * 0.8, 7 * (1 - p) + 2, col, (1 - p) * 0.9)


def exact(r, t):
    if not (25.0 <= t < 33.2):
        return
    a = win(t, 25.0, 33.2, 0.35)
    row(r, [("72 ÷ 8", ORANGE), (" = ", DIM), ("9", YELLOW)], 520, 120, ease(prog(t, 25.1, 0.4)) * a)
    if t >= 27.0:
        b = ease(prog(t, 27.0, 0.4)) * a
        mtext(r, "കൃത്യമായ ഉത്തരം", W / 2, 700, 52, DIM, b)
        r.glow(W / 2, 830, 320, GREEN, 0.16 * b)
        row(r, [("9.006", GREEN)], 830, 150, b)
    if t >= 29.9:
        x, y = 880, 835
        c = ease(prog(t, 29.9, 0.3)) * a
        r.line(x - 40, y, x - 12, y + 34, GREEN, c, 14, prog(t, 30.0, 0.2))
        r.line(x - 12, y + 34, x + 50, y - 40, GREEN, c, 14, prog(t, 30.2, 0.25))


def end_scene(r, t):
    if t < QUESTION_AT:
        return
    a = ease(prog(t, QUESTION_AT, 0.5))
    row(r, [("72 ÷ 12", ORANGE), (" = ", DIM), ("?", YELLOW)], 640, 130, a)


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    formula(r, t)
    curve(r, t)
    wow(r, t)
    exact(r, t)
    end_scene(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("pop", 1.2, 0.8, 5), ("whoosh", 3.1, 0.45), ("pop", 3.4, 0.8, 7),
          ("chime", 3.9, 0.5, 12), ("whoosh", 7.2, 0.45), ("pop", 7.6, 0.7, 3), ("pop", 8.6, 0.6, 6),
          ("pop", 11.0, 0.5, 4), ("click", 12.4, 0.5, 5), ("click", 14.7, 0.6, 8), ("chime", 14.9, 0.6, 12),
          ("whoosh", 15.8, 0.45)]
    for i in range(9):
        ev.append(("click", 16.2 + i * 0.32, 0.4, i))
    ev += [("chime", 18.6, 0.5, 9), ("whoosh", 19.7, 0.4), ("pop", 19.9, 0.6, 3), ("pop", 21.5, 0.5, 6),
           ("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
           ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", 24.9, 0.4), ("pop", 25.1, 0.6, 5),
           ("pop", 27.0, 0.6, 8), ("chime", 29.9, 0.6, 12), ("whoosh", QUESTION_AT - 0.1, 0.4),
           ("pop", QUESTION_AT + 0.05, 0.6, 7), ("chime", QUESTION_AT + 0.6, 0.5, 12),
           ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "പണം ഇരട്ടിയാകാൻ എത്ര വർഷം? 72-ന്റെ നിയമം 💰 #shorts"
CAPTION = """നിങ്ങളുടെ പണം ഇരട്ടിയാകാൻ എത്ര വർഷം വേണം? 💰

72-നെ പലിശ നിരക്ക് കൊണ്ട് ഹരിക്കുക. 8% പലിശ ആണെങ്കിൽ 72 ÷ 8 = 9 വർഷം. 10000 രൂപ 9 വർഷം കൊണ്ട് ഏകദേശം 20000 രൂപയാകും. കൃത്യമായ കണക്ക് 9.006 വർഷം!

🧠 നിങ്ങളുടെ ഉത്തരം: 12% പലിശയിൽ പണം ഇരട്ടിയാകാൻ എത്ര വർഷം? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #mathtricks #moneytips #ruleof72 #learnmaths #srjedu #keralastudents #psc #education #reels"
