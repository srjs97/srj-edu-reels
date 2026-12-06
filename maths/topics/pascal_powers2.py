"""Topic 12: Pascal's triangle row sums are powers of 2 (Malayalam voice-over version, Suraj's voice, 2026-12-06).

Facts checked in Python (math.comb): rows 0-4 are 1 | 1 1 | 1 2 1 | 1 3 3 1 | 1 4 6 4 1 with sums 1, 2, 4, 8, 16
= 2^0..2^4; 3 + 3 = 6 and 1 + 3 = 4 (row 3 -> row 4); every entry of row n is added into two entries of row n+1,
so sum(row n+1) = 2 x sum(row n), e.g. 8 x 2 = 16. Closing question: row starting 1, 10 (row 10:
1 10 45 120 210 252 210 120 45 10 1) sums to 1024 = 2^10.
Scene timings come from the pauses of the recorded voice (13 script sentences; every spoken number is its own
burst between pauses, so the matching is unambiguous).
"""
import math
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

TITLE = "പാസ്കൽ ത്രികോണവും രണ്ടിന്റെ ഘാതങ്ങളും"
TAG = "പാസ്കൽ ത്രികോണം"
VOICE_END = 55.04
DURATION = 57.4
WOW_AT = 41.75
MUSIC_SEED = 0  # topic 12 mod 3
QUESTION_AT = 45.79
QUESTION = "1, 10, 45 … വരിയുടെ തുക = ?"

S = [(0.0, 4.36), (5.01, 6.34), (7.2, 10.76), (11.44, 13.79), (14.75, 17.86), (18.83, 21.85), (22.77, 26.4),
     (27.3, 31.9), (32.85, 35.49), (36.38, 41.02), (41.75, 44.86), (45.79, 49.93), (50.71, 55.04)]

CAPTIONS = [
    ("ഓരോ വരിയും കൂട്ടിനോക്കൂ!", 0.0, 4.36),
    ("പാസ്കൽ ത്രികോണം", 5.01, 6.34),
    ("മുകളിലെ രണ്ട് സംഖ്യകളുടെ തുക", 7.2, 10.76),
    ("ആദ്യ വരിയുടെ തുക 1", 11.44, 13.79),
    ("രണ്ടാം വരിയുടെ തുക 2", 14.75, 17.86),
    ("മൂന്നാം വരിയുടെ തുക 4", 18.83, 21.85),
    ("നാലാം വരിയുടെ തുക 8", 22.77, 26.4),
    ("അഞ്ചാം വരിയുടെ തുക 16", 27.3, 31.9),
    ("ഓരോ വരിയിലും തുക ഇരട്ടി!", 32.85, 35.49),
    ("ഓരോ സംഖ്യയും താഴെ രണ്ട് തവണ കൂട്ടപ്പെടുന്നു", 36.38, 41.02),
    ("തുക = രണ്ടിന്റെ ഘാതങ്ങൾ", 41.75, 44.86),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 45.79, 49.93),
    ("ലൈക്ക് ചെയ്യൂ, ഷെയർ ചെയ്യൂ, ഫോളോ ചെയ്യൂ", 50.71, 55.04),
]

ROWS = [[math.comb(n, k) for k in range(n + 1)] for n in range(5)]
SUMS = [sum(r) for r in ROWS]
assert ROWS[4] == [1, 4, 6, 4, 1] and SUMS == [1, 2, 4, 8, 16] == [2 ** n for n in range(5)]
assert sum(math.comb(10, k) for k in range(11)) == 1024 and math.comb(10, 2) == 45
ROW_COL = [ORANGE, CYAN, PINK, GREEN, VIOLET]

TX, TY0, DY, DX = 380, 440, 125, 118
SUM_X, POW_X = 720, 960
# spoken time of each number (one voice burst per number) and of each row sum
NUM_T = [[12.35], [15.54, 16.2], [18.9, 19.4, 19.9], [22.8, 23.4, 24.0, 24.82], [27.3, 27.96, 28.76, 29.47, 30.23]]
SUM_T = [13.57, 17.56, 21.55, 26.12, 31.48]
ROW_WIN = [S[3], S[4], S[5], S[6], S[7]]
X2_T = [33.2, 33.65, 34.1, 34.55]
POW_T = [WOW_AT + 0.05 + 0.3 * k for k in range(5)]
ARROW_T = [37.7, 38.5, 39.3, 40.1]


def pos(n, k):
    return TX + (k - n / 2) * DX, TY0 + n * DY


def win(t, a, b, f=0.3):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def row_alpha(t, n):
    if not (11.2 <= t < 32.6):
        return 1.0
    a, b = ROW_WIN[n]
    if a - 0.3 <= t < b + 0.6:
        return 1.0
    return 0.75 if t >= b else 0.35


def triangle(r, t):
    for n, row in enumerate(ROWS):
        ra = row_alpha(t, n)
        a, b = ROW_WIN[n]
        band = win(t, a - 0.3, b + 0.6, 0.3) if 11.2 <= t < 32.6 else 0
        if band > 0:
            x0, y = pos(n, 0)
            r.rect(x0 - 62, y - 50, (len(row) - 1) * DX + 124, 100, ROW_COL[n], 0.14 * band, r=40)
        for k, v in enumerate(row):
            x, y = pos(n, k)
            bump = 0.0
            if 11.2 <= t < 32.6:
                tt = NUM_T[n][k]
                bump = 0.35 * math.sin(math.pi * min(max((t - tt) / 0.4, 0), 1))
            col = ROW_COL[n] if bump > 0.01 else WHITE
            r.circle(x, y, 44 * (1 + bump * 0.5), ROW_COL[n], 0.16 * ra)
            r.text(str(v), x, y, 58 * (1 + bump), col, ra, MATH, bold=True)


def sums(r, t):
    q_a = 1 - ease(prog(t, 10.5, 0.4))
    for n in range(5):
        _, y = pos(n, 0)
        if q_a > 0:
            pul = 1 + 0.08 * math.sin(t * 6 + n)
            r.text("= ?", SUM_X + 70, y, 58 * pul, ORANGE, q_a, MATH, bold=True)
        p = ease_back(prog(t, SUM_T[n], 0.45))
        if p > 0:
            col = YELLOW if t >= 32.85 else ROW_COL[n]
            r.glow(SUM_X + 80, y, 90, col, 0.12 * min(p, 1))
            r.math_row([("= ", DIM), (str(SUMS[n]), col)], SUM_X + 70, y, 62 * max(p, 0.01), min(p, 1))


def title_card(r, t):
    if 5.01 <= t < 6.9:
        a = win(t, 5.01, 6.9, 0.3)
        s = ease_back(prog(t, 5.05, 0.5))
        r.glow(W / 2, 1180, 330, YELLOW, 0.16 * a)
        mtext(r, "പാസ്കൽ ത്രികോണം", W / 2, 1180, 84 * max(s, 0.01), YELLOW, a, maxw=980)


def rule(r, t):
    if not (7.2 <= t < 11.1):
        return
    a = win(t, 7.2, 11.1, 0.3)
    for (i, j, m, tt, y, col) in ((1, 2, 2, 7.8, 1130, CYAN), (0, 1, 1, 9.4, 1250, PINK)):
        p = ease(prog(t, tt, 0.4))
        if p <= 0:
            continue
        (x1, y1), (x2, y2), (x3, y3) = pos(3, i), pos(3, j), pos(4, m)
        r.circle(x1, y1, 50, col, a * p, fill=False, lw=5)
        r.circle(x2, y2, 50, col, a * p, fill=False, lw=5)
        q = ease(prog(t, tt + 0.4, 0.5))
        r.line(x1, y1 + 46, x3 - 14, y3 - 44, col, 0.9 * a, 5, q)
        r.line(x2, y2 + 46, x3 + 14, y3 - 44, col, 0.9 * a, 5, q)
        if q > 0.8:
            r.circle(x3, y3, 50, YELLOW, a, fill=False, lw=6)
        v1, v2 = ROWS[3][i], ROWS[3][j]
        assert v1 + v2 == ROWS[4][m]
        r.math_row([(f"{v1} + {v2}", col), (" = ", DIM), (str(v1 + v2), YELLOW)], W / 2, y, 84, a * p)


def row_eq(r, t):
    if not (11.44 <= t < 32.5):
        return
    for n in range(5):
        a, b = ROW_WIN[n]
        al = win(t, a, b + 0.6, 0.3)
        if al <= 0:
            continue
        parts = []
        for k, v in enumerate(ROWS[n]):
            if t >= NUM_T[n][k]:
                if parts:
                    parts.append((" + ", DIM))
                parts.append((str(v), WHITE))
        if parts and t >= SUM_T[n]:
            parts += [(" = ", DIM), (str(SUMS[n]), ROW_COL[n])]
        if parts:
            r.math_row(parts, W / 2, 1180, 84, al)


def doubling(r, t):
    if not (32.85 <= t < 41.75):
        return
    a = ease(prog(t, 32.85, 0.3)) * (1 - ease(prog(t, 41.3, 0.4)))
    for k, tt in enumerate(X2_T):
        p = ease_back(prog(t, tt, 0.4))
        if p <= 0:
            continue
        _, y0 = pos(k, 0)
        _, y1 = pos(k + 1, 0)
        c = r.ctx
        c.save(); c.new_path()
        c.arc(SUM_X + 150, (y0 + y1) / 2, DY / 2 - 12, -math.pi / 2, -math.pi / 2 + math.pi * ease(prog(t, tt, 0.5)))
        c.set_source_rgba(*GREEN, 0.9 * a); c.set_line_width(5); c.stroke(); c.restore()
        r.text("×2", POW_X + 30, (y0 + y1) / 2, 50 * max(p, 0.01), GREEN, a * min(p, 1), MATH, bold=True)
    if t < 36.3:
        b = win(t, 33.0, 36.3, 0.3)
        r.math_row([("1 → 2 → 4 → 8 → 16", GREEN)], W / 2, 1180, 84, b)


def reason(r, t):
    if not (36.38 <= t < 41.6):
        return
    a = win(t, 36.38, 41.6, 0.3)
    for k, tt in enumerate(ARROW_T):
        q = ease(prog(t, tt, 0.5))
        if q <= 0:
            continue
        col = [ORANGE, CYAN, PINK, YELLOW][k]
        x, y = pos(3, k)
        r.circle(x, y, 50, col, a * min(1, q * 2), fill=False, lw=5)
        for m in (k, k + 1):
            x2, y2 = pos(4, m)
            sgn = -1 if m == k else 1
            r.line(x + sgn * 20, y + 40, x2 - sgn * 8, y2 - 42, col, 0.95 * a, 6, q)
            if q > 0.95:
                r.circle(x2 - sgn * 8, y2 - 42, 7, col, a)
    p = ease_back(prog(t, 40.3, 0.45))
    if p > 0:
        r.math_row([("8 × 2", WHITE), (" = ", DIM), ("16", YELLOW)], W / 2, 1180, 96 * max(p, 0.01), a * min(p, 1))


def powers(r, t):
    if t < WOW_AT:
        return
    for n, tt in enumerate(POW_T):
        p = ease_back(prog(t, tt, 0.4))
        if p <= 0:
            continue
        _, y = pos(n, 0)
        r.glow(POW_X + 20, y, 80, YELLOW, 0.15 * min(p, 1))
        r.math_row([("2", YELLOW), (str(n), YELLOW, "sup")], POW_X + 20, y, 70 * max(p, 0.01), min(p, 1))
    if t < QUESTION_AT:
        a = 1 - ease(prog(t, QUESTION_AT - 0.4, 0.4))
        s = ease_back(prog(t, WOW_AT + 1.6, 0.5))
        if s > 0:
            r.glow(W / 2, 1180, 300, YELLOW, 0.2 * a * min(s, 1))
            r.math_row([("1, 2, 4, 8, 16, 32, 64 …", YELLOW)], W / 2, 1180, 80 * max(s, 0.01), a * min(s, 1))
    p = prog(t, WOW_AT, 1.6)
    if 0 < p < 1:
        cols = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET]
        for i in range(60):
            ang = i * 2.399963
            d = ease_out(p) * (260 + (i * 97 % 380))
            r.circle(W / 2 + math.cos(ang) * d, 700 + math.sin(ang) * d * 0.8, 7 * (1 - p) + 2, cols[i % 6], (1 - p) * 0.9)


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1300, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    triangle(r, t)
    sums(r, t)
    title_card(r, t)
    rule(r, t)
    row_eq(r, t)
    doubling(r, t)
    reason(r, t)
    powers(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):  # no `scene` attribute on the module: engine uses this path and skips template.check
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("whoosh", 4.9, 0.4), ("chime", 5.1, 0.6, 12), ("whoosh", 7.1, 0.35),
          ("pop", 7.8, 0.6, 4), ("chime", 8.3, 0.5, 9), ("pop", 9.4, 0.6, 2), ("chime", 9.9, 0.5, 7), ("whoosh", 11.2, 0.4)]
    for n in range(5):
        for k, tt in enumerate(NUM_T[n]):
            ev.append(("click", tt, 0.45, n + k))
        ev.append(("chime", SUM_T[n], 0.55, 4 + 2 * n))
    ev.append(("whoosh", 32.7, 0.4))
    for k, tt in enumerate(X2_T):
        ev.append(("pop", tt, 0.6, 5 + 2 * k))
    ev.append(("whoosh", 36.2, 0.4))
    for k, tt in enumerate(ARROW_T):
        ev.append(("whoosh", tt, 0.3))
        ev.append(("pop", tt + 0.5, 0.45, 3 + k))
    ev += [("chime", 40.3, 0.6, 12), ("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12)]
    for k, tt in enumerate(POW_T):
        ev.append(("pop", tt, 0.5, 6 + 2 * k))
    ev += [("chime", WOW_AT + 1.6, 0.6, 14), ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
           ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "പാസ്കൽ ത്രികോണത്തിലെ രഹസ്യം 🤯 ഓരോ വരിയും ഇരട്ടി! #shorts"
CAPTION = """ഈ ത്രികോണത്തിലെ ഓരോ വരിയും കൂട്ടിനോക്കിയാൽ എന്ത് കിട്ടും? 🤯

പാസ്കൽ ത്രികോണത്തിൽ ഓരോ സംഖ്യയും മുകളിലെ രണ്ട് സംഖ്യകളുടെ തുകയാണ്.
വരികളുടെ തുക: 1, 2, 4, 8, 16... ഓരോ വരിയിലും ഇരട്ടി! ✅
കാരണം: മുകളിലെ ഓരോ സംഖ്യയും താഴത്തെ വരിയിൽ രണ്ട് തവണ കൂട്ടപ്പെടുന്നു. അതുകൊണ്ട് തുകകൾ രണ്ടിന്റെ ഘാതങ്ങൾ (2⁰, 2¹, 2², 2³, 2⁴...).

🧠 നിങ്ങളുടെ ഊഴം: 1, 10, 45... എന്ന് തുടങ്ങുന്ന വരിയുടെ തുക എത്ര? കമന്റ് ചെയ്യൂ 👇

👍 ലൈക്ക് ചെയ്യൂ, ഷെയർ ചെയ്യൂ, @srj_edu_app ഫോളോ ചെയ്യൂ!"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #pascalstriangle #visualmath #learnmaths #srjedu #keralastudents #psc #education #reels"
