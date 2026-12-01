"""Topic 6: 0.999... = 1 (Malayalam voice-over version, Suraj's voice, topic written 2026-12-01).

Facts checked in Python (fractions.Fraction): 1/3 x 3 = 1; 0.333... x 3 = 0.999...; 1 - 0.9 = 1/10,
1 - 0.99 = 1/100, 1 - 0.999 = 1/1000 (gap divides by 10 per extra 9, limit 0);
9/10 / (1 - 1/10) = 1 (0.999... as a geometric series); 0.4999... = 0.4 + 0.1 = 0.5 (question's answer: yes).
Scene timings come from silencedetect on the recorded voice (the middle part is estimated from pauses).
"""
import math
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          clamp, prog, ease, ease_out, ease_back, lerp)

TITLE = "0.999... = 1"
TAG = "അനന്തമായ ഒമ്പതുകൾ"
VOICE_END = 68.31
DURATION = 70.8
WOW_AT = 24.1
MUSIC_SEED = 0
QUESTION_AT = 55.33
QUESTION = "0.4999... = 0.5 ആണോ?"

CAPTIONS = [
    ("0.999... എന്ന സംഖ്യ 1-നേക്കാൾ ചെറുതാണോ?", 0.0, 4.6),
    ("ഉത്തരം കേട്ടാൽ നിങ്ങൾ ഞെട്ടും", 4.85, 7.0),
    ("മൂന്നിലൊന്ന് = 0.333...", 7.16, 11.85),
    ("ഇനി ഇതിനെ 3 കൊണ്ട് ഗുണിക്കാം", 12.05, 13.85),
    ("മൂന്നിലൊന്ന് × 3 = 1", 14.0, 17.5),
    ("0.333... × 3 = 0.999...", 17.8, 23.9),
    ("അപ്പോൾ 0.999... ഉം 1 ഉം ഒരേ സംഖ്യ!", 24.09, 28.3),
    ("1 − 0.9 = 0.1 ബാക്കി", 28.58, 33.2),
    ("1 − 0.99 = 0.01, 1 − 0.999 = 0.001", 33.3, 36.45),
    ("ഓരോ ഒമ്പതിലും വിടവ് പത്തിലൊന്നാകും", 36.5, 40.6),
    ("ഒമ്പതുകൾ അനന്തമായാൽ വിടവ് പൂജ്യം", 40.9, 43.15),
    ("വിടവ് ഇല്ലെങ്കിൽ, അവ ഒന്നുതന്നെ", 43.2, 47.9),
    ("0.999... = 1, ഗണിതം തെളിയിച്ച സത്യം", 48.06, 55.15),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 56.0, 63.6),
    ("ലൈക്ക് ചെയ്യൂ, ഷെയർ ചെയ്യൂ, ഫോളോ ചെയ്യൂ", 63.75, 70.4),
]

BX0, BX1, BY = 90, 990, 1000  # number line 0..1


def win(t, a, b, f=0.25):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def row(r, parts, y, size, a):
    r.math_row(parts, W / 2, y, size, a)


def hook(r, t):
    if t >= 7.2:
        return
    a = 1 - ease(prog(t, 6.8, 0.35))
    pop = 1 if t < 0.001 else ease_back(prog(t, 0.2, 0.4))
    q = 1 if t < 0.001 else ease_back(prog(t, 1.6, 0.4))
    one = 1 if t < 0.001 else ease_back(prog(t, 2.6, 0.4))
    r.glow(W / 2, 640, 380, ORANGE, 0.28 * a * pop)
    r.math_row([("0.999…", ORANGE)], W / 2, 640, 170 * max(pop, 0.01), a * pop)
    r.math_row([("?", WHITE)], W / 2, 850, 150 * max(q, 0.01), a * q)
    r.math_row([("1", CYAN)], W / 2, 1060, 170 * max(one, 0.01), a * one)


def third_rows(r, t):
    if 7.2 <= t < 12.3:
        a = win(t, 7.2, 12.3, 0.3)
        n3 = int(clamp((t - 8.2) / 0.38, 0, 4))
        parts = [("⅓", CYAN), (" = ", DIM), ("0." + "3" * n3, PINK)]
        if t >= 8.2 + 0.38 * 4 + 0.2:
            parts.append(("…", PINK))
        r.glow(W / 2, 700, 330, PINK, 0.12 * a)
        row(r, parts, 700, 130, a)
    if t >= 12.0:
        fade = 1 - ease(prog(t, 28.3, 0.4))
        ain = ease(prog(t, 12.05, 0.45)) * fade
        ya, yb = 560, 780
        pa = [("⅓", CYAN), (" × 3", WHITE)]
        if t >= 14.4:
            pa += [(" = ", DIM), ("1", YELLOW)]
        r.glow(W / 2, ya, 300, CYAN, 0.10 * ain)
        row(r, pa, ya, 112, ain)
        pb = [("0.333…", PINK), (" × 3", WHITE)]
        if t >= 18.4:
            pb += [(" = ", DIM), ("0.999…", ORANGE)]
        r.glow(W / 2, yb, 300, PINK, 0.10 * ain)
        row(r, pb, yb, 112, ain)
        if 19.2 <= t < 24.0:
            wa = win(t, 19.2, 24.0, 0.3) * fade
            for i in range(3):
                p = ease(prog(t, 19.4 + i * 0.7, 0.35))
                x = W / 2 - 150 + i * 150
                col = tuple(lerp(PINK[j], ORANGE[j], p) for j in range(3))
                r.text("9" if p > 0.5 else "3", x, 940, 110 + 20 * math.sin(p * math.pi), col, wa, MATH)
                r.text("× 3", x, 1040, 44, DIM, wa * 0.7, MATH)


def wow(r, t):
    if t < WOW_AT or t >= 28.4:
        return
    a = win(t, WOW_AT, 28.4, 0.35)
    s = ease_back(prog(t, WOW_AT, 0.45))
    r.glow(W / 2, 1180, 420, YELLOW, 0.22 * a)
    r.math_row([("0.999…", ORANGE), (" = ", DIM), ("1", YELLOW)], W / 2, 1180, 120 * max(s, 0.01), a)
    p = prog(t, WOW_AT, 1.6)
    if 0 < p < 1:
        for i in range(70):
            ang = i * 2.399963
            d = ease_out(p) * (300 + (i * 97 % 400))
            col = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET][i % 6]
            r.circle(W / 2 + math.cos(ang) * d, 1180 + math.sin(ang) * d * 0.8, 7 * (1 - p) + 2, col, (1 - p) * 0.9)


def gap_scene(r, t):
    if not (28.5 <= t < 55.4):
        return

    def ease_to(v, b, t0, d=0.6):
        return lerp(v, b, ease(prog(t, t0, d)))
    v = 0.9
    v = ease_to(v, 0.99, 33.4)
    v = ease_to(v, 0.999, 35.0)
    v = ease_to(v, 0.99999, 40.9, 1.0)
    v = ease_to(v, 1.0, 43.6, 1.2)
    a = ease(prog(t, 28.5, 0.4)) * (1 - ease(prog(t, 47.9, 0.4)))
    r.rect(BX0, BY - 8, BX1 - BX0, 16, WHITE, 0.12 * a, r=8)
    r.rect(BX0, BY - 8, (BX1 - BX0) * v, 16, GREEN, 0.95 * a, r=8)
    gx = BX0 + (BX1 - BX0) * v
    gap = (1 - v) * (BX1 - BX0)
    if gap >= 1.0:
        r.rect(gx, BY - 8, gap, 16, ORANGE, 0.95 * a)
    r.text("0", BX0, BY + 55, 40, DIM, a, MATH)
    r.text("1", BX1, BY + 55, 40, CYAN, a, MATH)
    r.circle(BX1, BY, 16, CYAN, 0.95 * a)
    r.glow(gx, BY, 60 * (0.4 + (1 - v) * 3), ORANGE, 0.5 * a * (1 - ease(prog(t, 43.6, 1.2))))
    r.circle(gx, BY, 11, YELLOW, a)
    y0 = 520
    row(r, [("1 − 0.9", WHITE), (" = ", DIM), ("0.1", ORANGE)], y0, 84, ease(prog(t, 28.9, 0.4)) * a)
    row(r, [("1 − 0.99", WHITE), (" = ", DIM), ("0.01", ORANGE)], y0 + 120, 84, ease(prog(t, 33.4, 0.4)) * a)
    row(r, [("1 − 0.999", WHITE), (" = ", DIM), ("0.001", ORANGE)], y0 + 240, 84, ease(prog(t, 35.0, 0.4)) * a)
    for i, tt in enumerate((36.6, 37.6, 38.6)):
        p = ease_back(prog(t, tt, 0.35))
        r.text("÷ 10", 900, y0 + 60 + i * 120, 44 * max(p, 0.01), CYAN, a * p * (1 - ease(prog(t, 40.6, 0.3))), MATH)
    row(r, [("1 − 0.999…", WHITE), (" = ", DIM), ("0", GREEN)], y0 + 400, 90, ease(prog(t, 40.9, 0.4)) * a * (1 - ease(prog(t, 42.9, 0.3))))
    m = ease(prog(t, 44.6, 0.6))
    if t >= 43.2:
        al = a * ease(prog(t, 43.2, 0.3))
        r.text("0.999…", lerp(BX0 + (BX1 - BX0) * 0.5, BX1 - 120, m), BY - 90, 52, ORANGE, al, MATH)
        r.text("1", BX1, BY - 90, 52, YELLOW, al * (1 - m), MATH)


def final_formula(r, t):
    if t < 48.0:
        return
    af = ease(prog(t, 48.0, 0.5))
    s = ease_back(prog(t, 48.0, 0.5))
    r.glow(W / 2, 760, 420, GREEN, 0.18 * af)
    r.math_row([("0.999…", ORANGE), (" = ", DIM), ("1", YELLOW)], W / 2 - 70, 760, 130 * max(s, 0.01), af)
    x, y = 930, 765  # drawn check mark (the serif font has no tick glyph)
    r.line(x - 40, y, x - 12, y + 34, GREEN, af, 14, prog(t, 48.3, 0.2))
    r.line(x - 12, y + 34, x + 50, y - 40, GREEN, af, 14, prog(t, 48.5, 0.25))


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    third_rows(r, t)
    wow(r, t)
    gap_scene(r, t)
    final_formula(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):  # no `scene` attribute on the module, so engine.render uses this (legacy path) and skips template.check
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("pop", 1.6, 0.7, 5), ("pop", 2.6, 0.8, 9), ("whoosh", 6.8, 0.5),
          ("whoosh", 7.1, 0.4), ("pop", 7.5, 0.6, 0)]
    for i in range(4):
        ev.append(("click", 8.2 + 0.38 * i, 0.6, i * 2))
    ev += [("chime", 10.6, 0.5, 7), ("whoosh", 12.0, 0.45), ("pop", 12.3, 0.6, 3), ("pop", 12.8, 0.6, 5),
           ("whoosh", 13.9, 0.35), ("pop", 14.4, 0.7, 7), ("chime", 14.6, 0.6, 12),
           ("pop", 18.4, 0.7, 4), ("chime", 18.6, 0.5, 9)]
    for i in range(3):
        ev.append(("click", 19.4 + i * 0.7, 0.6, i * 3))
        ev.append(("pop", 19.6 + i * 0.7, 0.5, 8 + i * 2))
    ev += [("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
           ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", 28.4, 0.45), ("click", 28.9, 0.5), ("pop", 29.2, 0.5, 0),
           ("click", 33.4, 0.5), ("pop", 33.6, 0.5, 3), ("click", 35.0, 0.5), ("pop", 35.2, 0.5, 6)]
    for i, tt in enumerate((36.6, 37.6, 38.6)):
        ev.append(("pop", tt, 0.5, 8 + i * 2))
    ev += [("whoosh", 40.8, 0.45), ("chime", 41.1, 0.6, 12), ("whoosh", 43.3, 0.4), ("sparkle", 45.0, 0.5, 5),
           ("chime", 45.2, 0.6, 12), ("whoosh", 47.95, 0.45), ("pop", 48.1, 0.7, 7), ("chime", 48.3, 0.7, 12),
           ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
           ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "0.999... = 1 ആണോ? 🤯 ഗണിതത്തിലെ അത്ഭുതം #shorts"
CAPTION = """0.999... എന്ന സംഖ്യ 1-നേക്കാൾ ചെറുതാണോ? 🤯

മൂന്നിലൊന്ന് = 0.333... ആണ്. ഇതിനെ 3 കൊണ്ട് ഗുണിച്ചാൽ 0.999... കിട്ടും. പക്ഷേ മൂന്നിലൊന്ന് ഗുണം 3 എന്നത് 1 ആണ്!
1 − 0.9 = 0.1, 1 − 0.99 = 0.01, 1 − 0.999 = 0.001... ഒമ്പതുകൾ അനന്തമായി തുടരുമ്പോൾ വിടവ് 0 ആകും. അതുകൊണ്ട് 0.999... = 1 ✅

🧠 നിങ്ങളുടെ ഉത്തരം: 0.4999... എന്നത് 0.5-ന് തുല്യമാണോ? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #mathtricks #visualmath #learnmaths #srjedu #keralastudents #psc #education #reels"
