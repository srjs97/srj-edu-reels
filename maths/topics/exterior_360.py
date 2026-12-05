"""Topic 9: Exterior angles of any convex polygon add up to 360 degrees (Malayalam voice-over version, Suraj's voice, 2026-12-05).

Facts checked in Python: regular n-gon exterior angle = 360/n: n=4 -> 90, n=5 -> 72, n=6 -> 60, n=12 -> 30;
n x (360/n) = 360 for every n; interior = 180 - exterior (108 for the pentagon, shown only through the wedge geometry);
closing question: 360 / 30 = 12 sides (answer for the post caption).
Scene timings come from the pauses of the recorded voice (12 script sentences matched to the pauses by length).
"""
import math
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

TITLE = "പുറം കോണുകളുടെ തുക എപ്പോഴും 360°"
TAG = "പുറം കോണുകൾ"
VOICE_END = 53.2
DURATION = 55.7
WOW_AT = 24.45
MUSIC_SEED = 0          # topic 9 mod 3
QUESTION_AT = 43.85
QUESTION = "360 ÷ 30 = ?"

S = [(0.0, 5.09), (5.94, 9.36), (10.05, 13.56), (14.16, 18.13), (18.84, 22.54), (23.2, 25.53),
     (26.14, 28.87), (29.44, 33.85), (34.30, 38.67), (39.17, 43.14), (43.85, 49.28), (49.88, 53.2)]

CAPTIONS = [
    ("ഏത് ബഹുഭുജത്തിലും പുറം കോണുകളുടെ തുക?", 0.0, 5.09),
    ("വശം നീട്ടിയാൽ കിട്ടുന്ന കോൺ: പുറം കോൺ", 5.94, 9.36),
    ("ഒരു ഉറുമ്പ് വശങ്ങളിലൂടെ നടക്കുന്നു", 10.05, 13.56),
    ("ഓരോ മൂലയിലും പുറം കോണിന്റെ അത്ര തിരിവ്", 14.16, 18.13),
    ("തുടങ്ങിയിടത്ത് തിരിച്ചെത്തുമ്പോൾ ഒരു വട്ടം", 18.84, 22.54),
    ("ഒരു മുഴുവൻ വട്ടം = 360 ഡിഗ്രി", 23.2, 25.53),
    ("സമചതുരം: 4 × 90 = 360 ഡിഗ്രി", 26.14, 29.1),
    ("സമപഞ്ചഭുജം: 5 × 72 = 360 ഡിഗ്രി", 29.44, 34.1),
    ("സമഷഡ്ഭുജം: 6 × 60 = 360 ഡിഗ്രി", 34.30, 38.9),
    ("വശങ്ങൾ കൂടിയാലും ഉത്തരം 360 ഡിഗ്രി", 39.17, 43.5),
    ("30 ഡിഗ്രി ആയാൽ എത്ര വശങ്ങൾ?", 43.85, 49.28),
    ("ലൈക്ക്, ഷെയർ, ഫോളോ ചെയ്യൂ", 49.88, 53.2),
]

COLS = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET]
for n_, e_ in ((4, 90), (5, 72), (6, 60), (12, 30)):
    assert 360 / n_ == e_ and n_ * e_ == 360
assert 360 // 30 == 12


def win(t, a, b, f=0.3):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def rad(d):
    return math.radians(d)


class Poly:
    """Regular n-gon, vertices clockwise on screen starting at angle phi (degrees, screen coordinates)."""

    def __init__(self, n, cx, cy, R, phi=-90):
        self.n, self.cx, self.cy, self.R, self.phi = n, cx, cy, R, phi
        self.e = 360 / n

    def v(self, i):
        a = rad(self.phi + (i % self.n) * self.e)
        return self.cx + self.R * math.cos(a), self.cy + self.R * math.sin(a)

    def head(self, i):  # heading (degrees) of the edge leaving vertex i
        return self.phi + i * self.e + 90 + self.e / 2


def outline(r, P, a, col=WHITE, lw=7, frac=1.0):
    """Draw the polygon outline; frac in 0..1 reveals it edge by edge."""
    tot = frac * P.n
    for i in range(P.n):
        p = max(0.0, min(1.0, tot - i))
        if p <= 0:
            break
        x0, y0 = P.v(i); x1, y1 = P.v(i + 1)
        r.line(x0, y0, x1, y1, col, a, lw, p)


def wedge(r, P, i, a, col, size=1.0, label=None):
    """Exterior angle at vertex i: dashed extension of the incoming edge, filled wedge to the outgoing edge."""
    c = r.ctx
    x, y = P.v(i)
    hin, hout = P.head(i - 1), P.head(i)
    rr = 88 * size
    ext = 120 * size
    # dashed extension
    for k in range(5):
        s0, s1 = k * ext / 5 + 4, k * ext / 5 + ext / 10 + 4
        r.line(x + math.cos(rad(hin)) * s0, y + math.sin(rad(hin)) * s0,
               x + math.cos(rad(hin)) * s1, y + math.sin(rad(hin)) * s1, col, 0.9 * a, 4)
    c.save()
    c.new_path(); c.move_to(x, y)
    c.arc(x, y, rr, rad(hin), rad(hout)); c.close_path()
    c.set_source_rgba(*col, 0.32 * a); c.fill_preserve()
    c.set_source_rgba(*col, 0.95 * a); c.set_line_width(5); c.stroke()
    c.restore()
    if label:
        mid = rad((hin + hout) / 2)
        r.text(label, x + math.cos(mid) * (rr + 52), y + math.sin(mid) * (rr + 52), 40 * size, col, a, MATH, bold=True)


# ---------- scene 1: hook ----------
P1 = Poly(5, 540, 720, 285)


def hook(r, t):
    if t >= 5.5:
        return
    tt = 3.4 if t < 0.001 else t
    a = 1 - ease(prog(tt, 5.0, 0.45))
    outline(r, P1, a, frac=ease(prog(tt, 0.1, 1.3)))
    for i in range(5):
        p = ease_back(prog(tt, 1.0 + i * 0.45, 0.4))
        if p > 0:
            wedge(r, P1, i, a * min(p, 1), COLS[i], size=max(p, 0.01))
    q = ease(prog(tt, 3.3, 0.4))
    pul = 1 + 0.05 * math.sin(tt * 6)
    r.glow(540, 720, 240, YELLOW, 0.14 * a * q)
    qa = a * q * (1 - ease(prog(tt, 4.2, 0.3)))
    r.text("?", 540, 720, 200 * pul, YELLOW, qa, MATH, bold=True)
    ra = a * ease(prog(tt, 4.35, 0.4))
    r.text("360°", 540, 720, 120 * (0.9 + 0.1 * ease_back(prog(tt, 4.35, 0.5))), YELLOW, ra, MATH, bold=True)
    r.math_row([("5 × 72° = ?", WHITE)], 540, 1180, 62, a * ease(prog(tt, 2.8, 0.5)))


# ---------- scene 2: what is an exterior angle ----------
P2 = Poly(5, 540, 700, 285)


def define(r, t):
    if not (5.94 <= t < 10.2):
        return
    a = win(t, 5.94, 10.2, 0.3)
    outline(r, P2, a)
    ext = ease(prog(t, 6.6, 0.8))
    x, y = P2.v(1)
    h0 = P2.head(0)
    # extension drawn growing
    r.line(x, y, x + math.cos(rad(h0)) * 260, y + math.sin(rad(h0)) * 260, CYAN, 0.9 * a, 6, ext)
    if t >= 7.5:
        p = ease_back(prog(t, 7.5, 0.5))
        wedge(r, P2, 1, a * min(p, 1), ORANGE, size=1.5 * max(p, 0.01), label="72°")
        mtext(r, "പുറം കോൺ", 790, 1090, 66, ORANGE, a * ease(prog(t, 8.0, 0.5)), maxw=700)
        r.line(790, 1040, 740, 780, ORANGE, 0.6 * a * ease(prog(t, 8.0, 0.5)), 4)
    mtext(r, "വശം നീട്ടുക", 220, 400, 46, CYAN, a * ease(prog(t, 6.9, 0.5)), maxw=380)


# ---------- scenes 3-6: the ant ----------
P3 = Poly(5, 540, 690, 270)
T0, SEG, WALK = 10.3, 2.4, 1.6   # five segments up to 22.3


def ant_state(t):
    """Return position, heading (deg), turned total (deg), and index of the current phase."""
    tt = min(max(t, T0), T0 + 5 * SEG)
    i = min(int((tt - T0) // SEG), 4)
    u = tt - (T0 + i * SEG)
    x0, y0 = P3.v(i); x1, y1 = P3.v(i + 1)
    if u <= WALK:
        k = ease(u / WALK)
        return lerp(x0, x1, k), lerp(y0, y1, k), P3.head(i), i * 72.0, i, "walk", k
    k = ease((u - WALK) / (SEG - WALK))
    return x1, y1, P3.head(i) + 72 * k, (i + 1) * 72.0 - 72 * (1 - k), i, "turn", k


def ant(r, t):
    if not (10.05 <= t < 25.8):
        return
    a = win(t, 10.05, 25.8, 0.4)
    outline(r, P3, a * 0.75, WHITE, 6)
    # walked part in cyan
    x, y, h, turned, i, ph, k = ant_state(t)
    if t >= T0:
        for j in range(i):
            xa, ya = P3.v(j); xb, yb = P3.v(j + 1)
            r.line(xa, ya, xb, yb, CYAN, 0.95 * a, 8)
        xa, ya = P3.v(i)
        kk = k if ph == "walk" else 1
        xb, yb = P3.v(i + 1)
        r.line(xa, ya, xb, yb, CYAN, 0.95 * a, 8, kk)
        # wedges at corners already turned (and the one being turned)
        for j in range(i + (1 if ph == "turn" else 0)):
            pj = 1.0
            if ph == "turn" and j == i:
                pj = k
            vj = (j + 1) % 5
            hin, hout = P3.head(j), P3.head(j) + 72 * pj
            c = r.ctx
            vx, vy = P3.v(j + 1)
            r.line(vx, vy, vx + math.cos(rad(hin)) * 100, vy + math.sin(rad(hin)) * 100, COLS[j], 0.9 * a, 4)
            c.save(); c.new_path(); c.move_to(vx, vy); c.arc(vx, vy, 80, rad(hin), rad(hout)); c.close_path()
            c.set_source_rgba(*COLS[j], 0.35 * a); c.fill_preserve()
            c.set_source_rgba(*COLS[j], 0.95 * a); c.set_line_width(5); c.stroke(); c.restore()
    # ant: body + heading pointer
    ax, ay = (x, y) if t >= T0 else P3.v(0)
    hd = h if t >= T0 else P3.head(0)
    r.glow(ax, ay, 70, ORANGE, 0.35 * a)
    r.circle(ax, ay, 19, ORANGE, a)
    r.circle(ax + math.cos(rad(hd)) * 22, ay + math.sin(rad(hd)) * 22, 9, WHITE, a)
    # counter
    if t >= T0 - 0.2:
        shown = round(turned) if t < 22.4 else 360
        big = t >= WOW_AT
        if not big:
            mtext(r, "ഉറുമ്പ് തിരിഞ്ഞത്", 540, 1085, 42, DIM, a * ease(prog(t, T0 - 0.2, 0.4)), maxw=700)
            r.math_row([(f"{shown}°", YELLOW)], 540, 1190, 120, a * ease(prog(t, T0 - 0.2, 0.4)))
    # full circle + wow
    if 23.2 <= t:
        cp = ease(prog(t, 23.2, 1.2))
        c = r.ctx
        c.save(); c.new_path(); c.arc(540, 690, 395, rad(-90), rad(-90) + 2 * math.pi * cp)
        c.set_source_rgba(*YELLOW, 0.9 * a); c.set_line_width(8); c.set_line_cap(1); c.stroke(); c.restore()
    if t >= WOW_AT:
        s = ease_back(prog(t, WOW_AT, 0.5))
        r.glow(540, 1190, 330, YELLOW, 0.26 * a)
        r.math_row([("360°", YELLOW)], 540, 1190, 170 * max(s, 0.01), a)
        p = prog(t, WOW_AT, 1.6)
        if 0 < p < 1:
            for q in range(70):
                ang = q * 2.399963
                d = ease_out(p) * (300 + (q * 97 % 400))
                r.circle(540 + math.cos(ang) * d, 760 + math.sin(ang) * d * 0.8, 7 * (1 - p) + 2, COLS[q % 6], (1 - p) * 0.9)


# ---------- scenes 7-9: square, pentagon, hexagon ----------
SHAPES = [
    (26.14, 29.3, Poly(4, 540, 690, 300, -135), 90, 4, 26.6),
    (29.44, 34.2, Poly(5, 540, 690, 290, -90), 72, 5, 29.9),
    (34.30, 39.1, Poly(6, 540, 690, 290, -120), 60, 6, 34.7),
]


def shapes(r, t):
    for k, (a0, a1, P, deg, n, tw) in enumerate(SHAPES):
        if not (a0 <= t < a1):
            continue
        a = win(t, a0, a1, 0.3)
        outline(r, P, a, frac=ease(prog(t, a0 + 0.05, 0.5)))
        step = (a1 - 0.7 - tw) / n
        for i in range(n):
            p = ease_back(prog(t, tw + i * min(step, 0.5), 0.35))
            if p > 0:
                wedge(r, P, i, a * min(p, 1), COLS[i % 6], size=max(p, 0.01), label=f"{deg}°")
        pe = ease_back(prog(t, a0 + 1.5 if n == 4 else a0 + 2.0, 0.5))
        r.math_row([(f"{n}", WHITE), (" × ", DIM), (f"{deg}°", CYAN), (" = ", DIM), ("360°", YELLOW)],
                   540, 1170, 96 * max(pe, 0.01), a * min(pe, 1))


# ---------- scene 10: more sides, same total ----------
P10_N = [8, 12, 20, 40]
T10 = [39.3, 40.35, 41.4, 42.4]


def many(r, t):
    if not (39.17 <= t < 44.1):
        return
    a = win(t, 39.17, 44.1, 0.3)
    n = P10_N[0]
    for nn, tt in zip(P10_N, T10):
        if t >= tt:
            n = nn
    P = Poly(n, 540, 690, 290, -90)
    outline(r, P, a, WHITE, 5)
    for i in range(n):
        x, y = P.v(i)
        r.circle(x, y, 7, COLS[i % 6], a)
    mtext(r, f"{n} വശങ്ങൾ", 540, 1050, 52, CYAN, a)
    r.math_row([(f"{n}", WHITE), (" × ", DIM), (f"{360 // n if 360 % n == 0 else round(360 / n, 1)}°", CYAN),
                (" = ", DIM), ("360°", YELLOW)], 540, 1170, 84, a)


# ---------- end card ----------
P_END = Poly(12, 540, 640, 240, -90)


def endcard(r, t):
    if t < QUESTION_AT:
        return
    a = ease(prog(t, QUESTION_AT, 0.5))
    outline(r, P_END, a, WHITE, 5)
    for i in range(12):
        p = ease(prog(t, QUESTION_AT + 0.2 + i * 0.07, 0.3))
        if i == 0:
            wedge(r, P_END, 0, a * p, YELLOW, size=1.0, label="30°")
        else:
            x, y = P_END.v(i)
            r.circle(x, y, 7, COLS[i % 6], a * p)
    if t >= VOICE_END:
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, ease(prog(t, VOICE_END + 0.05, 0.4)), "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    define(r, t)
    ant(r, t)
    shapes(r, t)
    many(r, t)
    endcard(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):  # no `scene` attribute on the module: engine uses this path and skips template.check
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 1.0 + i * 0.45, 0.6, i * 2) for i in range(5)]
    ev += [("whoosh", 4.2, 0.4), ("chime", 4.4, 0.6, 12), ("whoosh", 5.8, 0.4),
           ("click", 6.6, 0.5), ("pop", 7.5, 0.7, 5), ("chime", 7.9, 0.5, 9), ("whoosh", 9.9, 0.4)]
    for i in range(5):
        ts = T0 + i * SEG
        ev += [("click", ts + 0.2, 0.4, i), ("click", ts + 0.8, 0.4, i + 1), ("pop", ts + WALK, 0.7, 2 + 2 * i),
               ("chime", ts + WALK + 0.2, 0.4, 5 + 2 * i)]
    ev += [("whoosh", 23.1, 0.45), ("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
           ("chime", WOW_AT + 0.1, 0.7, 12)]
    for (a0, a1, P, deg, n, tw) in SHAPES:
        ev.append(("whoosh", a0 - 0.05, 0.4))
        step = (a1 - 0.7 - tw) / n
        for i in range(n):
            ev.append(("pop", tw + i * min(step, 0.5), 0.6, 2 + i))
        ev.append(("chime", a0 + 2.0, 0.6, 12))
    ev.append(("whoosh", 39.1, 0.4))
    for tt in T10:
        ev.append(("pop", tt, 0.7, 7))
    ev += [("chime", 42.8, 0.6, 12), ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
           ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "ഏത് ബഹുഭുജത്തിലും പുറം കോണുകളുടെ തുക 360°! 🤯 #shorts"
CAPTION = """ഏത് ബഹുഭുജം വരച്ചാലും, അതിന്റെ പുറം കോണുകളുടെ തുക എപ്പോഴും 360° തന്നെ! 🤯

ഒരു ഉറുമ്പ് ബഹുഭുജത്തിന്റെ വശങ്ങളിലൂടെ നടന്ന് തുടങ്ങിയിടത്ത് തിരിച്ചെത്തുമ്പോൾ ഒരു മുഴുവൻ വട്ടം തിരിയുന്നു: 360° ✅
സമചതുരം 4 × 90° = 360°, സമപഞ്ചഭുജം 5 × 72° = 360°, സമഷഡ്ഭുജം 6 × 60° = 360°.

🧠 ഇനി നിങ്ങളുടെ ഊഴം: ഓരോ പുറം കോണും 30° ആയ സമബഹുഭുജത്തിന് എത്ര വശങ്ങൾ? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #geometry #polygon #visualmath #learnmaths #srjedu #keralastudents #psc #education #reels"
