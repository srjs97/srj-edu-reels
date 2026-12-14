"""Topic 15: Birthday paradox, 23 people give 50.7% (Malayalam voice-over, Suraj's voice, 2026-12-14).

Facts checked in Python (365 days, uniform): P(shared) n=23: 0.50730 (50.7%); n=30: 0.70632 (70.6%); n=57: 0.99012 (99.0%);
n=70: 0.99916 (99.9%, asked, never shown). C(23,2) = 253. Product of 364/365 ... 343/365 = 0.49270 (0.493).
Sentence cuts from silencedetect + syllable-length check (no Malayalam ASR), +-0.3 s.
"""
import math
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET,
                          clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

TITLE = "Birthday paradox: 23 people, 50.7%"
TAG = "ജന്മദിന വിരോധാഭാസം"
VOICE_END = 55.64
DURATION = 58.3
WOW_AT = 45.4
MUSIC_SEED = 0
QUESTION_AT = 47.2
QUESTION = "70 പേർ: സാധ്യത എത്ര?"

CAPTIONS = [
    ("23 പേർ മതി: ഒരേ ജന്മദിനം 50% സാധ്യത!", 0.0, 7.6),
    ("ഒരാളെ അല്ല, എല്ലാ ജോഡികളെയും നോക്കണം", 9.0, 11.5),
    ("23 പേരിൽ നിന്ന് 253 ജോഡികൾ", 12.5, 16.5),
    ("എളുപ്പവഴി: ആർക്കും ഒരേ ദിവസം ഇല്ലാത്ത സാധ്യത", 17.4, 21.3),
    ("ഓരോ ആളെയും ചേർത്ത് സാധ്യതകൾ ഗുണിക്കുന്നു", 22.4, 29.9),
    ("23 പേർ: ഗുണനഫലം ഏകദേശം 0.493", 30.95, 35.4),
    ("ഒരേ ജന്മദിനം വരാനുള്ള സാധ്യത 50.7%", 36.0, 40.2),
    ("30 പേർ: 70%, 57 പേർ: 99%", 41.2, 46.5),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 47.9, 50.6),
    ("ലൈക്ക്, ഷെയർ, ഫോളോ ചെയ്യൂ", 51.4, 55.5),
]

NMAX = 60
GX0, GX1, GY0, GY1 = 150, 930, 930, 450  # plot box: n 0..60 -> x, p 0..1 -> y


def pm(n):
    p = 1.0
    for i in range(n):
        p *= (365 - i) / 365
    return 1 - p


PM = [pm(n) for n in range(0, 80)]


def gx(n):
    return lerp(GX0, GX1, n / NMAX)


def gy(p):
    return lerp(GY0, GY1, p)


def pf(n):
    i = int(n); f = n - i
    return lerp(PM[i], PM[min(i + 1, 79)], f)


COLS = [CYAN, PINK, YELLOW, GREEN, ORANGE, VIOLET]
RC, RX, RY = 270, 540, 720
DOTS = [(RX + RC * math.sin(2 * math.pi * i / 23), RY - RC * math.cos(2 * math.pi * i / 23)) for i in range(23)]
PAIRS = [(i, j) for i in range(23) for j in range(i + 1, 23)]
assert len(PAIRS) == 253


def ring(r, t, a):
    lp = ease(prog(t, 9.0, 2.6))
    nl = int(len(PAIRS) * lp)
    c = r.ctx
    if nl > 0:
        c.new_path()
        for i, j in PAIRS[:nl]:
            c.move_to(*DOTS[i]); c.line_to(*DOTS[j])
        c.set_source_rgba(*CYAN, 0.28 * a); c.set_line_width(2); c.stroke()
    for i, (x, y) in enumerate(DOTS):
        s = 1.0
        r.glow(x, y, 46, COLS[i % 6], 0.25 * a * s)
        r.circle(x, y, 20 * s, COLS[i % 6], a)


def curve(r, nend, a, col=ORANGE):
    c = r.ctx
    c.new_path()
    n = 0.0
    c.move_to(gx(0), gy(0))
    k = 1
    while k <= nend:
        c.line_to(gx(k), gy(PM[k])); k += 1
    if nend > k - 1:
        c.line_to(gx(nend), gy(pf(nend)))
    c.set_source_rgba(*col, a); c.set_line_width(8); c.set_line_cap(1); c.set_line_join(1); c.stroke()


def graph(r, t, a):
    r.rect(GX0, GY1, GX1 - GX0, GY0 - GY1, WHITE, 0.04 * a)
    r.line(GX0, GY0, GX1, GY0, WHITE, 0.8 * a, 4)
    r.line(GX0, GY0, GX0, GY1 - 10, WHITE, 0.8 * a, 4)
    # 50% dashed line
    y5 = gy(0.5)
    for x in range(GX0, GX1, 36):
        r.line(x, y5, x + 20, y5, DIM, 0.7 * a, 3)
    r.text("50%", GX0 - 14, y5, 34, DIM, 0.9 * a, align="right")
    r.text("100%", GX0 - 14, GY1, 34, DIM, 0.9 * a, align="right")
    r.text("0", GX0 - 14, GY0, 34, DIM, 0.9 * a, align="right")
    for n in (0, 10, 40, 50):
        r.text(str(n), gx(n), GY0 + 40, 34, DIM, 0.9 * a)
    # curve: 0..23 in S6, 23..30 later, 30..57 at S8
    if t < 41.2:
        ne = 23 * ease(prog(t, 31.2, 3.4))
    elif t < 43.4:
        ne = 23 + 7 * ease(prog(t, 41.3, 1.2))
    else:
        ne = 30 + 27 * ease(prog(t, 43.5, WOW_AT - 43.5))
    ne = clamp(ne, 0, 57)
    curve(r, ne, a)
    x, y = gx(ne), gy(pf(ne))
    r.glow(x, y, 50, ORANGE, 0.5 * a)
    r.circle(x, y, 13, WHITE, a)
    if t >= 35.0:
        pa = ease(prog(t, 35.0, 0.4))
        r.circle(gx(23), gy(PM[23]), 15, GREEN, pa * a)
        r.text("23", gx(23), GY0 + 40, 36, GREEN, pa * a, bold=True)
    if t >= 42.1:
        pa = ease(prog(t, 42.1, 0.4))
        r.circle(gx(30), gy(PM[30]), 15, YELLOW, pa * a)
        r.text("30", gx(30), GY0 + 40, 36, YELLOW, pa * a, bold=True)
    if t >= WOW_AT:
        pa = ease(prog(t, WOW_AT, 0.3))
        r.glow(gx(57), gy(PM[57]), 130, GREEN, 0.4 * pa * a)
        r.circle(gx(57), gy(PM[57]), 17, GREEN, pa * a)
        r.text("57", gx(57), GY0 + 40, 36, GREEN, pa * a, bold=True)


def visuals(r, t):
    # hook + ring (0 - 17.3)
    if t < 17.4:
        a = 1 - ease(prog(t, 16.7, 0.6))
        ring(r, t, a)
        if t < 9.0:
            ah = (1 - ease(prog(t, 8.3, 0.5)))
            r.glow(W / 2, 1130, 330, ORANGE, 0.22 * ah)
            r.math_row([("23 = 50%", ORANGE)], W / 2, 1130, 160, ah)
        if 13.4 <= t < 17.4:
            f = ease(prog(t, 13.4, 0.5)) * (1 - ease(prog(t, 16.8, 0.5)))
            r.math_row([("23 × 22 ÷ 2 = 253", YELLOW)], W / 2, 1130, 84, f)
    # S4: complement idea
    if 17.4 <= t < 22.3:
        a = ease(prog(t, 17.4, 0.5)) * (1 - ease(prog(t, 21.8, 0.4)))
        r.glow(W / 2, 760, 330, YELLOW, 0.14 * a)
        mtext(r, "ഒരേ ദിവസം", W / 2, 640, 66, ORANGE, a, maxw=940)
        r.math_row([("= 1 −", WHITE)], W / 2, 770, 120, a)
        mtext(r, "ആർക്കും ഇല്ല", W / 2, 910, 66, CYAN, a, maxw=940)
    # S5: fractions
    if 22.3 <= t < 30.9:
        fo = 1 - ease(prog(t, 30.2, 0.5))
        a1 = ease(prog(t, 23.2, 0.4)) * fo
        a2 = ease(prog(t, 26.2, 0.4)) * fo
        a3 = ease(prog(t, 29.0, 0.4)) * fo
        mtext(r, "രണ്ടാമത്തെ ആൾ", W / 2, 520, 38, DIM, a1)
        r.math_row([("364/365", CYAN)], W / 2, 620, 130, a1)
        mtext(r, "മൂന്നാമത്തെ ആൾ", W / 2, 790, 38, DIM, a2)
        r.math_row([("× 363/365", PINK)], W / 2, 890, 130, a2)
        r.math_row([("× 362/365 × ...", YELLOW)], W / 2, 1060, 110, a3)
    # graph (30.9 -> end)
    if t >= 30.4:
        ga = ease(prog(t, 30.6, 0.5))
        graph(r, t, ga)
        if 33.0 <= t < 36.0:
            a = ease(prog(t, 33.0, 0.4)) * (1 - ease(prog(t, 35.7, 0.3)))
            r.math_row([("0.493", YELLOW)], W / 2, 370, 120, a)
        if 36.0 <= t < 41.0:
            a = ease(prog(t, 36.0, 0.4)) * (1 - ease(prog(t, 40.6, 0.4)))
            r.glow(W / 2, 370, 300, GREEN, 0.2 * a)
            r.math_row([("1 − 0.493 = 50.7%", GREEN)], W / 2, 370, 96, a)
        if 41.6 <= t < 45.4:
            a = ease(prog(t, 41.6, 0.4)) * (1 - ease(prog(t, 45.0, 0.3)))
            r.math_row([("30 → 70.6%", YELLOW)], W / 2, 370, 100, a)
        if t >= WOW_AT:
            a = ease(prog(t, WOW_AT, 0.4))
            r.glow(W / 2, 370, 330, GREEN, 0.25 * a)
            r.math_row([("57 → 99.0%", GREEN)], W / 2, 370, 108, a)
    if t >= VOICE_END:
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, ease(prog(t, VOICE_END + 0.05, 0.4)), "Inter", bold=True)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("pop", 0.6, 0.5, 4), ("pop", 1.0, 0.5, 7), ("whoosh", 8.8, 0.45),
          ("click", 9.5, 0.4), ("click", 10.0, 0.4), ("click", 10.5, 0.4), ("click", 11.0, 0.4),
          ("whoosh", 12.3, 0.4), ("pop", 13.6, 0.6, 5), ("chime", 16.0, 0.6, 12),
          ("whoosh", 17.3, 0.4), ("pop", 17.6, 0.6, 3), ("pop", 19.4, 0.6, 7),
          ("whoosh", 22.2, 0.4), ("click", 23.4, 0.6), ("click", 26.4, 0.6), ("click", 29.2, 0.6),
          ("whoosh", 30.7, 0.45), ("pop", 33.2, 0.6, 5), ("chime", 35.1, 0.6, 12),
          ("pop", 36.2, 0.7, 9), ("chime", 36.5, 0.6, 12), ("pop", 41.8, 0.6, 7), ("pop", 42.2, 0.5, 10),
          ("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
          ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", QUESTION_AT - 0.1, 0.4),
          ("pop", QUESTION_AT + 0.05, 0.6, 7), ("chime", QUESTION_AT + 0.6, 0.5, 12),
          ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "23 പേർ മതി, ഒരേ ജന്മദിനം 50%! 🤯 ജന്മദിന വിരോധാഭാസം #shorts"
CAPTION = """ഒരു മുറിയിൽ വെറും 23 പേർ മതി, രണ്ടുപേർക്ക് ഒരേ ജന്മദിനം വരാൻ 50.7% സാധ്യത! 🤯

23 പേരിൽ നിന്ന് 253 ജോഡികൾ ഉണ്ട്. ആർക്കും ഒരേ ജന്മദിനം അല്ലാത്ത സാധ്യത 364/365 × 363/365 × ... എന്നിങ്ങനെ ഗുണിച്ചാൽ ≈ 0.493, അതായത് ഒരേ ജന്മദിനം വരാൻ 50.7% ✅
30 പേർ: 70.6%, 57 പേർ: 99.0%.

🧠 നിങ്ങളുടെ ഉത്തരം: 70 പേർ ഉണ്ടെങ്കിൽ സാധ്യത എത്ര ശതമാനം? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #probability #birthdayparadox #visualmath #learnmaths #srjedu #keralastudents #psc #education #reels"
