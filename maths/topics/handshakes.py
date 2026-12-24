"""Topic 31: handshakes in a room, n(n-1)/2 (Malayalam voice-over, Suraj's voice clone, 2026-12-24).

Facts checked in Python (asserts below): 10*9 = 90, 90/2 = 45 = number of pairs of 10 points,
30*29/2 = 435 = number of pairs of 30 points; question 100 people = 100*99/2 = 4950.
Scene timings from silencedetect on the recorded voice (sentence ends matched by pause order).
"""
import math
from itertools import combinations
from maths import voice_template
from maths.mltext import mtext
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          clamp, prog, ease, ease_out, ease_back, lerp)

TITLE = "Handshakes: n(n-1)/2"
TAG = "ഹസ്തദാനത്തിന്റെ കണക്ക്"
VOICE_END = 55.95
DURATION = 58.4
WOW_AT = 35.12
MUSIC_SEED = 31 % 3
QUESTION_AT = 45.87
QUESTION = "100 പേർ ഉണ്ടെങ്കിൽ എത്ര?"

CAPTIONS = [
    ("10 പേർ ഒരു മുറിയിൽ", 0.0, 2.0),
    ("ഓരോ ജോഡിയും ഒരു തവണ കൈ കൊടുത്താൽ", 2.08, 5.3),
    ("ആകെ എത്ര ഹസ്തദാനം?", 5.4, 7.3),
    ("പലരും പറയും 90", 7.4, 10.1),
    ("പക്ഷേ അത് തെറ്റാണ്!", 10.2, 12.15),
    ("ശരിയായ ഉത്തരം അവസാനം", 12.25, 14.3),
    ("അതിനു മുൻപ് ഒരു ചെറിയ രഹസ്യം", 14.4, 17.1),
    ("ഓരോരുത്തരും ബാക്കി 9 പേർക്ക് കൈ കൊടുക്കും", 17.25, 20.5),
    ("10 പേരും 9 വീതം = 90", 20.6, 24.35),
    ("ഒരു ഹസ്തദാനത്തിൽ 2 പേരുണ്ട്", 24.46, 27.6),
    ("ഓരോന്നും 2 തവണ എണ്ണിപ്പോയി!", 27.73, 30.55),
    ("90-നെ 2 കൊണ്ട് ഹരിക്കണം", 30.66, 34.35),
    ("ശരിയായ ഉത്തരം 45!", 35.12, 36.45),
    ("30 പേരുള്ള ഒരു ക്ലാസ്സിൽ?", 36.55, 39.6),
    ("ഇതേ വഴിയിൽ കണക്കാക്കാം", 39.7, 42.0),
    ("ആകെ 435 ഹസ്തദാനം!", 42.6, 45.75),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 46.0, 50.5),
    ("ലൈക്ക്, ഷെയർ, ഫോളോ ചെയ്യൂ", 50.65, 55.95),
]

COLS = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET]
CX, CY, R = W / 2, 680, 340


def ring(n, rad, cy=CY):
    return [(CX + rad * math.cos(2 * math.pi * i / n - math.pi / 2),
             cy + rad * math.sin(2 * math.pi * i / n - math.pi / 2)) for i in range(n)]


P10, P30 = ring(10, R), ring(30, 300, 620)
# edges ordered by step round the ring, so the pattern grows from the rim to the centre
E10 = sorted(combinations(range(10), 2), key=lambda e: (min(e[1] - e[0], 10 - e[1] + e[0]), e))
E30 = sorted(combinations(range(30), 2), key=lambda e: (min(e[1] - e[0], 30 - e[1] + e[0]), e))
assert 10 * 9 == 90 and 90 // 2 == 45 == len(E10)
assert 30 * 29 // 2 == 435 == len(E30)
assert 100 * 99 // 2 == 4950


def win(t, a, b, f=0.25):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def person(r, x, y, col, a, s=1.0):
    r.glow(x, y, 75 * s, col, 0.35 * a)
    r.circle(x, y - 16 * s, 17 * s, col, a)
    c = r.ctx
    c.new_path(); c.arc(x, y + 34 * s, 30 * s, math.pi, 2 * math.pi); c.close_path()
    c.set_source_rgba(*col, a); c.fill()


def people(r, a, t=None, t0=0.0, boost=None):
    for i, (x, y) in enumerate(P10):
        s = 1.0 if t is None else max(0.01, ease_back(prog(t, t0 + i * 0.12, 0.35)))
        person(r, x, y, COLS[i % 6], a, s * (1.35 if i == boost else 1.0))


def hook(r, t):
    if t >= 7.4:
        return
    a = 1 - ease(prog(t, 7.05, 0.35))
    still = t < 0.001
    # handshakes flicker one pair at a time while the rule is explained
    if t >= 2.1:
        k = int((t - 2.1) / 0.22)
        for j in range(max(0, k - 5), k + 1):
            i1, i2 = E10[(j * 17) % 45]
            fa = 1 - (t - 2.1 - j * 0.22) / 1.3
            r.line(*P10[i1], *P10[i2], WHITE, clamp(fa) * 0.8 * a, 5)
    people(r, a, None if still else t, 0.0)
    q = 1 if still else ease_back(prog(t, 0.15, 0.4))
    if t < 5.4:
        r.math_row([("10", YELLOW)], CX, CY, 190 * max(q, 0.01), a * (1 - ease(prog(t, 5.15, 0.25))))
    else:
        r.glow(CX, CY, 260, YELLOW, 0.25 * a)
        r.math_row([("?", YELLOW)], CX, CY, 260 * max(0.01, ease_back(prog(t, 5.4, 0.4))), a)


def wrong(r, t):
    if not (7.35 <= t < 12.3):
        return
    a = win(t, 7.35, 12.3, 0.3)
    s = ease_back(prog(t, 9.3, 0.4))
    bad = ease(prog(t, 10.4, 0.35))
    shake = math.sin(t * 60) * 14 * (1 - prog(t, 10.4, 0.5)) if t >= 10.4 else 0
    r.glow(CX, CY, 420, PINK if bad > 0.5 else ORANGE, 0.22 * a)
    if t < 9.3:
        r.math_row([("?", DIM)], CX, CY, 300, a * (1 - ease(prog(t, 9.05, 0.25))))
    else:
        r.math_row([("90", ORANGE)], CX + shake, CY, 360 * max(s, 0.01), a * (1 - 0.45 * bad))
    if bad > 0:
        r.line(CX - 270, CY - 230, CX + 270, CY + 230, PINK, a, 26, ease_out(prog(t, 10.4, 0.25)))
        r.line(CX + 270, CY - 230, CX - 270, CY + 230, PINK, a, 26, ease_out(prog(t, 10.6, 0.25)))


def secret(r, t):
    if not (12.25 <= t < 17.25):
        return
    a = win(t, 12.25, 17.25, 0.3)
    rot = (t - 12.25) * 0.35
    pts = [(CX + R * math.cos(2 * math.pi * i / 10 - math.pi / 2 + rot),
            CY + R * math.sin(2 * math.pi * i / 10 - math.pi / 2 + rot)) for i in range(10)]
    for i, (x, y) in enumerate(pts):
        p = clamp((t - 12.6 - i * 0.12) / 0.5)
        r.line(x, y, *pts[(i + 3) % 10], COLS[i % 6], 0.55 * a, 4, ease_out(p))
    for i, (x, y) in enumerate(pts):
        person(r, x, y, COLS[i % 6], a, 0.9)
    pulse = 1 + 0.07 * math.sin(t * 5)
    r.circle(CX, CY, 135, (0.02, 0.02, 0.03), 0.8 * a)
    r.glow(CX, CY, 240, YELLOW, 0.28 * a)
    r.math_row([("?", YELLOW)], CX, CY, 220 * pulse, a)


def one_person(r, t):
    if not (17.2 <= t < 24.5):
        return
    a = win(t, 17.2, 24.5, 0.3)
    # first person greets the other 9, one line each
    k = 0
    for j in range(1, 10):
        p = ease_out(prog(t, 17.6 + (j - 1) * 0.24, 0.3))
        if p > 0:
            k = j
        r.line(*P10[0], *P10[j], ORANGE, a * 0.9, 6, p)
    # then everybody does the same: 9 lines from each of the 10
    if t >= 20.6:
        for i in range(1, 10):
            p = ease_out(prog(t, 20.6 + (i - 1) * 0.16, 0.4))
            for j in range(10):
                if j != i:
                    r.line(*P10[i], *P10[j], COLS[i % 6], a * 0.38, 3, p)
    people(r, a, boost=0 if t < 20.6 else None)
    if t < 20.6:
        if k:
            r.circle(CX, CY, 95, (0.02, 0.02, 0.03), 0.8 * a)
            r.math_row([(str(k), YELLOW)], CX, CY, 170, a)
    else:
        b = ease(prog(t, 21.0, 0.4))
        r.math_row([("10", CYAN), (" × ", DIM), ("9", ORANGE)] +
                   ([(" = ", DIM), ("90", YELLOW)] if t >= 22.8 else []), CX, 1180, 130, a * b)


def pair(r, t):
    if not (24.4 <= t < 30.7):
        return
    a = win(t, 24.4, 30.7, 0.3)
    xa, xb, y = 250, 830, 640
    m = ease(prog(t, 29.2, 0.6))  # the two counts turn out to be one handshake
    g = 45 * (1 - m)
    p1, p2 = ease_out(prog(t, 25.0, 0.5)), ease_out(prog(t, 26.0, 0.5))

    def arrow(x0, x1, yy, col, p):
        if p <= 0:
            return
        r.line(x0, yy, x1, yy, col, a, 12, p)
        xe, d = lerp(x0, x1, p), 1 if x1 > x0 else -1
        r.line(xe, yy, xe - 32 * d, yy - 26, col, a * (1 - m), 12)
        r.line(xe, yy, xe - 32 * d, yy + 26, col, a * (1 - m), 12)

    arrow(xa + 100, xb - 100, y - g, ORANGE, p1)
    arrow(xb - 100, xa + 100, y + g, CYAN, p2)
    if m > 0:
        r.line(xa + 100, y, xb - 100, y, YELLOW, a * m, 16)
    person(r, xa, y, ORANGE, a, 2.4)
    person(r, xb, y, CYAN, a, 2.4)
    for lab, x, col, ts in (("1", CX, ORANGE, 27.8), ("2", CX, CYAN, 28.3)):
        q = ease_back(prog(t, ts, 0.35))
        if q > 0:
            yy = y - 150 if lab == "1" else y + 150
            r.math_row([(lab, col)], x, yy, 120 * max(q, 0.01), a * (1 - m))
    if m > 0:
        r.glow(CX, 900, 260, YELLOW, 0.2 * a * m)
        mtext(r, "2 അല്ല, 1 ഹസ്തദാനം", CX, 900, 64, YELLOW, a * m)


def divide(r, t):
    if not (30.6 <= t < WOW_AT):
        return
    a = ease(prog(t, 30.6, 0.3)) * (1 - ease(prog(t, WOW_AT - 0.15, 0.15)))
    r.glow(CX, 640, 400, ORANGE, 0.14 * a)
    r.math_row([("90", ORANGE)], CX - 170, 640, 220, a)
    r.math_row([(" ÷ 2", CYAN)], CX + 190, 640, 220, a * ease(prog(t, 32.4, 0.35)))
    q = ease(prog(t, 33.6, 0.3))
    r.math_row([("= ?", WHITE)], CX, 920, 170 * (1 + 0.05 * math.sin(t * 9)), a * q)


def wow(r, t):
    if not (WOW_AT <= t < 36.65):
        return
    a = 1 - ease(prog(t, 36.35, 0.3))
    for n, (i, j) in enumerate(E10):
        r.line(*P10[i], *P10[j], COLS[n % 6], a * 0.75, 4, ease_out(prog(t, WOW_AT + n * 0.009, 0.3)))
    people(r, a)
    s = ease_back(prog(t, WOW_AT, 0.4))
    r.circle(CX, CY, 165, (0.02, 0.02, 0.03), 0.85 * a)
    r.glow(CX, CY, 330, YELLOW, 0.35 * a)
    r.math_row([("45", YELLOW)], CX, CY, 230 * max(s, 0.01), a)
    p = prog(t, WOW_AT, 1.4)
    if 0 < p < 1:
        for i in range(70):
            ang = i * 2.399963
            d = ease_out(p) * (320 + (i * 97 % 380))
            r.circle(CX + math.cos(ang) * d, CY + math.sin(ang) * d, 7 * (1 - p) + 2, COLS[i % 6], (1 - p) * 0.9)


def classroom(r, t):
    if not (36.5 <= t < 45.95):
        return
    a = win(t, 36.5, 45.95, 0.3)
    shown = 435 * ease(prog(t, 39.7, 4.0))
    for n in range(int(shown)):
        i, j = E30[n]
        r.line(*P30[i], *P30[j], COLS[(j - i) % 6], a * 0.38, 2)
    for i, (x, y) in enumerate(P30):
        s = ease_back(prog(t, 36.6 + i * 0.06, 0.3))
        r.circle(x, y, 15 * max(s, 0), COLS[i % 6], a)
    if t < 39.7:
        r.math_row([("30", YELLOW)], CX, 620, 200, a * ease(prog(t, 37.8, 0.35)))
    parts = [("30", CYAN), (" × ", DIM), ("29", ORANGE)]
    if t >= 42.1:
        parts += [(" ÷ ", DIM), ("2", PINK)]
    r.math_row(parts, CX, 1080, 120, a * ease(prog(t, 39.75, 0.4)))
    q = ease_back(prog(t, 43.6, 0.4))
    if q > 0:
        r.glow(CX, 1260, 300, YELLOW, 0.2 * a)
        r.math_row([("= ", DIM), ("435", YELLOW)], CX, 1260, 160 * max(q, 0.01), a)


def final_formula(r, t):
    if t < QUESTION_AT:
        return
    a = ease(prog(t, QUESTION_AT + 0.05, 0.5))
    pts = ring(10, 215, 560)
    for n, (i, j) in enumerate(E10):
        r.line(*pts[i], *pts[j], COLS[n % 6], a * 0.5, 3)
    for i, (x, y) in enumerate(pts):
        r.circle(x, y, 15, COLS[i % 6], a)
    r.glow(CX, 900, 380, GREEN, 0.14 * a)
    r.math_row([("n", CYAN), (" × ", DIM), ("(n − 1)", ORANGE), (" ÷ ", DIM), ("2", PINK)], CX, 900, 105, a)


def end_brand(r, t):
    if t >= VOICE_END:
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, ease(prog(t, VOICE_END + 0.05, 0.4)), "Inter", bold=True)


def visuals(r, t):
    for f in (hook, wrong, secret, one_person, pair, divide, wow, classroom, final_formula, end_brand):
        f(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.12 * i, 0.4, i) for i in range(10)]
    ev += [("whoosh", 2.0, 0.35), ("chime", 5.4, 0.5, 5), ("whoosh", 7.2, 0.4), ("pop", 9.3, 0.8, 2),
           ("boom", 10.4, 0.45), ("whoosh", 12.1, 0.4), ("chime", 14.4, 0.4, 7), ("whoosh", 17.1, 0.4)]
    ev += [("click", 17.6 + i * 0.24, 0.5, i) for i in range(9)]
    ev += [("whoosh", 20.5, 0.45), ("pop", 21.0, 0.6, 3), ("chime", 22.8, 0.55, 7), ("whoosh", 24.3, 0.4),
           ("whoosh", 25.0, 0.3), ("whoosh", 26.0, 0.3), ("pop", 27.8, 0.6, 3), ("pop", 28.3, 0.6, 6),
           ("chime", 29.4, 0.5, 9), ("whoosh", 30.5, 0.4), ("pop", 32.4, 0.6, 4), ("pop", 33.6, 0.6, 7),
           ("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
           ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", 36.4, 0.4), ("pop", 37.8, 0.6, 4),
           ("whoosh", 39.6, 0.4), ("click", 39.8, 0.5), ("click", 42.1, 0.5, 4), ("chime", 43.6, 0.7, 12),
           ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
           ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "10 പേർ കൈ കൊടുത്താൽ എത്ര ഹസ്തദാനം? 90 അല്ല! 🤯 #shorts"
CAPTION = """10 പേർ പരസ്പരം ഓരോ തവണ കൈ കൊടുത്താൽ ആകെ എത്ര ഹസ്തദാനം? 90 അല്ല! 🤝🤯

10 × 9 = 90, പക്ഷേ ഓരോ ഹസ്തദാനവും 2 തവണ എണ്ണിപ്പോയി.
അതുകൊണ്ട് 90 ÷ 2 = 45 ✅
30 പേരുള്ള ക്ലാസ്സിൽ: 30 × 29 ÷ 2 = 435

📌 സൂത്രവാക്യം: n × (n − 1) ÷ 2 (സേവ് ചെയ്തോളൂ)

🧠 100 പേർ ഉണ്ടെങ്കിൽ എത്ര ഹസ്തദാനം? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #handshakeproblem #mathtricks #keralapsc #psc #srjedu #learnmaths #reels"
