"""Topic 32: Thales' theorem, the angle in a semicircle is 90 degrees (Malayalam voice-over, Suraj's voice, 2026-12-13).

Facts checked in Python: for 5 random points P on a circle, angle APB with AB a diameter = 90.000000 degrees every time;
with P at central angle theta from B, angle at A = theta/2 and angle at B = (180-theta)/2, so alpha + beta = 90
(2 alpha + 2 beta = 180 = angle sum of triangle APB, angle at P = alpha + beta).
Scene cuts from silencedetect on the voice plus syllable-length DP (no Malayalam ASR); +-1 s in the middle.
"""
import math
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

TITLE = "Thales: angle in a semicircle = 90"
TAG = "താലിസിന്റെ സിദ്ധാന്തം"
VOICE_END = 58.23
DURATION = 60.6
WOW_AT = 43.84
MUSIC_SEED = 2
QUESTION_AT = 48.77
QUESTION = "കോൺ എത്ര ഡിഗ്രി?"

CAPTIONS = [
    ("വൃത്തത്തിലെ ഏത് ബിന്ദുവിലും ഈ കോൺ 90 ഡിഗ്രി!", 0.0, 5.0),
    ("ഒരു വൃത്തവും അതിന്റെ വ്യാസവും", 6.62, 10.3),
    ("അറ്റങ്ങൾ ഒരു ബിന്ദുവിലേക്ക് യോജിപ്പിക്കൂ", 11.05, 15.45),
    ("ബിന്ദു നീക്കിയാലും കോൺ 90 ഡിഗ്രി തന്നെ", 16.7, 19.5),
    ("കേന്ദ്രത്തിൽ നിന്ന് ഒരു വര: രണ്ട് സമപാർശ്വ ത്രികോണങ്ങൾ", 21.0, 26.2),
    ("അടിയിലെ കോണുകൾ തുല്യം: ആൽഫ, ബീറ്റ", 27.05, 30.45),
    ("വലിയ ത്രികോണത്തിന്റെ കോണുകളുടെ തുക 180 ഡിഗ്രി", 31.7, 34.8),
    ("രണ്ട് ആൽഫ + രണ്ട് ബീറ്റ = 180 ഡിഗ്രി", 35.45, 38.7),
    ("ആൽഫ + ബീറ്റ = 90 ഡിഗ്രി", 39.5, 42.95),
    ("അർദ്ധവൃത്തത്തിലെ കോൺ എപ്പോഴും 90 ഡിഗ്രി", 43.9, 48.2),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 49.6, 52.6),
    ("ലൈക്ക്, ഷെയർ, ഫോളോ ചെയ്യൂ", 53.6, 58.1),
]

CX, CY, R = 540, 640, 300
AX, AY, BX, BY = CX - R, CY, CX + R, CY
TH0 = math.radians(62)


def theta(t):
    if t < 5.3:
        return math.radians(70 + 32 * math.sin(1.3 * t))
    if 16.65 <= t < 20.3:
        u = prog(t, 16.65, 3.65)
        return math.radians(90 + 70 * math.sin(2 * math.pi * u - 0.4115))
    if t >= WOW_AT:
        return math.radians(90 + 70 * math.sin(2 * math.pi * (t - WOW_AT) / 6.5 - 0.4115))
    return TH0


def pt(th):
    return CX + R * math.cos(th), CY - R * math.sin(th)


def unit(dx, dy):
    d = math.hypot(dx, dy) or 1
    return dx / d, dy / d


def bis(v, q1, q2):
    u1 = unit(q1[0] - v[0], q1[1] - v[1]); u2 = unit(q2[0] - v[0], q2[1] - v[1])
    return unit(u1[0] + u2[0], u1[1] + u2[1])


def arc(r, v, q1, q2, rad, col, a, lw=5):
    if a <= 0.01:
        return
    a1 = math.atan2(q1[1] - v[1], q1[0] - v[0]); a2 = math.atan2(q2[1] - v[1], q2[0] - v[0])
    d = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
    c = r.ctx
    c.new_path(); c.set_source_rgba(*col, a); c.set_line_width(lw)
    (c.arc if d >= 0 else c.arc_negative)(v[0], v[1], rad, a1, a1 + d)
    c.stroke()


def poly(r, pts, col, a):
    if a <= 0.01:
        return
    c = r.ctx
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path(); c.set_source_rgba(*col, a); c.fill()


def right_marker(r, P, A, B, s, col, a):
    u = unit(A[0] - P[0], A[1] - P[1]); v = unit(B[0] - P[0], B[1] - P[1])
    p1 = (P[0] + u[0] * s, P[1] + u[1] * s); p3 = (P[0] + v[0] * s, P[1] + v[1] * s)
    p2 = (p1[0] + v[0] * s, p1[1] + v[1] * s)
    r.line(*p1, *p2, col, a, 6); r.line(*p2, *p3, col, a, 6)


def geom(r, t, k):
    """k: dict of progress/alpha values."""
    a = k.get("a", 1.0)
    th = theta(t)
    P = pt(th); A = (AX, AY); B = (BX, BY); O = (CX, CY)
    cp = k.get("circ", 1.0)
    if cp > 0:
        c = r.ctx
        c.new_path(); c.arc(CX, CY, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * cp)
        c.set_source_rgba(*WHITE, 0.9 * a); c.set_line_width(6); c.stroke()
    r.line(AX, AY, BX, BY, WHITE, 0.9 * a, 6, k.get("diam", 1.0))
    la = k.get("lab", 1.0) * a
    for s, (x, y) in (("A", (AX - 38, AY + 12)), ("B", (BX + 38, BY + 12)), ("O", (CX, CY + 40))):
        r.text(s, x, y, 44, DIM, la, MATH)
    r.circle(CX, CY, 8, WHITE, 0.9 * la)
    pa_ = k.get("p", 1.0) * a
    if pa_ > 0.01:
        fa = k.get("fill", 0.0) * a
        poly(r, [O, A, P], CYAN, 0.13 * fa); poly(r, [O, P, B], PINK, 0.13 * fa)
        r.line(*A, *P, CYAN, 0.95 * a, 6, k.get("pa", 1.0)); r.line(*B, *P, PINK, 0.95 * a, 6, k.get("pb", 1.0))
        op = k.get("op", 0.0)
        r.line(*O, *P, YELLOW, 0.95 * a, 5, op)
        ta = k.get("tick", 0.0) * a
        if ta > 0.01:
            for Q in (A, P, B):
                m = ((O[0] + Q[0]) / 2, (O[1] + Q[1]) / 2)
                n = unit(-(Q[1] - O[1]), Q[0] - O[0])
                r.line(m[0] - n[0] * 14, m[1] - n[1] * 14, m[0] + n[0] * 14, m[1] + n[1] * 14, YELLOW, ta, 6)
        r.circle(P[0], P[1], 16 * ease_back(clamp(pa_)), ORANGE, a)
        ox, oy = unit(P[0] - CX, P[1] - CY)
        r.text("P", P[0] + ox * 44, P[1] + oy * 44 + 4, 44, ORANGE, pa_ * ease(clamp(pa_)), MATH)
        al = k.get("alpha", 0.0) * a
        if al > 0.01:
            for V, q1, q2 in ((A, B, P), (P, A, O)):
                arc(r, V, q1, q2, 44, CYAN, al)
                d = bis(V, q1, q2); r.text("α", V[0] + d[0] * 72, V[1] + d[1] * 72 + 4, 46, CYAN, al, MATH)
        be = k.get("beta", 0.0) * a
        if be > 0.01:
            for V, q1, q2 in ((B, A, P), (P, O, B)):
                arc(r, V, q1, q2, 44, PINK, be)
                d = bis(V, q1, q2); r.text("β", V[0] + d[0] * 72, V[1] + d[1] * 72 + 4, 46, PINK, be, MATH)
        mk = k.get("mark", 0.0) * a
        if mk > 0.01:
            right_marker(r, P, A, B, 34 * (1 + 0.5 * k.get("big", 0.0)), GREEN, mk)
        gl = k.get("glow", 0.0) * a
        if gl > 0.01:
            r.glow(P[0], P[1], 150, GREEN, 0.35 * gl)


def visuals(r, t):
    # hook layer: whole picture + big 90 on frame 0
    if t < 6.0:
        ah = 1 - ease(prog(t, 5.2, 0.6))
        geom(r, t, dict(a=ah, mark=1.0, glow=0.6))
        r.glow(W / 2, 1130, 330, ORANGE, 0.22 * ah)
        r.math_row([("90°", ORANGE)], W / 2, 1130, 190, ah)
        return
    # main layer
    k = dict(circ=prog(t, 6.57, 1.6), diam=prog(t, 8.6, 1.2), lab=prog(t, 9.3, 0.4),
             p=prog(t, 11.4, 0.4), pa=prog(t, 12.6, 0.9), pb=prog(t, 13.8, 0.9),
             mark=prog(t, 16.65, 0.4) * (1 - 0.0), op=prog(t, 21.2, 0.8), tick=prog(t, 23.2, 0.5),
             fill=prog(t, 24.0, 0.6), alpha=prog(t, 27.2, 0.4), beta=prog(t, 28.7, 0.4))
    out = prog(t, WOW_AT, 0.4)
    for key in ("fill", "alpha", "beta", "tick", "op"):
        k[key] *= 1 - ease(out)
    k["glow"] = ease(prog(t, 39.6, 0.5)) * (1 - ease(prog(t, 42.8, 0.3))) + ease(prog(t, WOW_AT, 0.4)) * 0.8
    k["big"] = ease(prog(t, WOW_AT, 0.4))
    geom(r, t, k)
    # readout under the circle
    if 16.65 <= t < 20.6:
        a = ease(prog(t, 16.8, 0.3)) * (1 - ease(prog(t, 20.2, 0.35)))
        r.glow(W / 2, 1130, 300, GREEN, 0.18 * a)
        r.math_row([("90°", GREEN)], W / 2, 1130, 150, a)
    if 31.65 <= t < 35.4:
        a = ease(prog(t, 31.7, 0.4)) * (1 - ease(prog(t, 35.1, 0.3)))
        r.math_row([("α + β + (α + β) = 180°", WHITE)], W / 2, 1130, 62, a)
    if 35.45 <= t < 39.3:
        a = ease(prog(t, 35.5, 0.4)) * (1 - ease(prog(t, 39.0, 0.3)))
        r.math_row([("2α + 2β = 180°", WHITE)], W / 2, 1130, 92, a)
    if 39.45 <= t < 43.9:
        a = ease(prog(t, 39.5, 0.4)) * (1 - ease(prog(t, 43.6, 0.25)))
        r.glow(W / 2, 1130, 330, GREEN, 0.2 * a)
        r.math_row([("α + β = 90°", GREEN)], W / 2, 1130, 118, a)
    if WOW_AT <= t < 48.6:
        a = ease(prog(t, WOW_AT, 0.4)) * (1 - ease(prog(t, 48.3, 0.3)))
        r.glow(W / 2, 1130, 360, YELLOW, 0.22 * a)
        mtext(r, "ഏത് ബിന്ദുവും: 90 ഡിഗ്രി", W / 2, 1100, 70, YELLOW, a, maxw=940)
    if t >= VOICE_END:
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, ease(prog(t, VOICE_END + 0.05, 0.4)), "Inter", bold=True)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("whoosh", 5.4, 0.45), ("whoosh", 6.55, 0.4), ("whoosh", 8.55, 0.4),
          ("pop", 9.4, 0.5, 4), ("pop", 11.4, 0.7, 7), ("click", 12.6, 0.5), ("click", 13.8, 0.5),
          ("chime", 15.0, 0.5, 7), ("pop", 16.7, 0.6, 12), ("whoosh", 17.0, 0.4), ("whoosh", 18.2, 0.4),
          ("chime", 19.2, 0.5, 12), ("whoosh", 21.1, 0.4), ("click", 23.2, 0.5), ("click", 23.6, 0.5),
          ("click", 24.0, 0.5), ("pop", 27.3, 0.6, 3), ("pop", 28.8, 0.6, 6), ("whoosh", 31.6, 0.4),
          ("pop", 32.2, 0.6, 5), ("whoosh", 35.4, 0.4), ("pop", 35.6, 0.6, 7), ("whoosh", 39.4, 0.4),
          ("pop", 39.7, 0.7, 9), ("chime", 40.0, 0.7, 12), ("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8),
          ("sparkle", WOW_AT + 0.05, 0.55, 12), ("chime", WOW_AT + 0.1, 0.7, 12),
          ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
          ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "വൃത്തത്തിലെ ഈ കോൺ എപ്പോഴും 90°! 🤯 താലിസ് സിദ്ധാന്തം #shorts"
CAPTION = """വൃത്തത്തിലെ ഏത് ബിന്ദു എടുത്താലും ഈ കോൺ എപ്പോഴും 90° ആകും! 🤯

വ്യാസത്തിന്റെ രണ്ട് അറ്റങ്ങളെ വൃത്തത്തിലെ ഒരു ബിന്ദുവുമായി യോജിപ്പിച്ചാൽ രണ്ട് സമപാർശ്വ ത്രികോണങ്ങൾ കിട്ടും. അടിയിലെ കോണുകൾ α, β ആയാൽ 2α + 2β = 180°, അതായത് α + β = 90° ✅
ഇതാണ് താലിസിന്റെ സിദ്ധാന്തം.

🧠 നിങ്ങളുടെ ഉത്തരം: ബിന്ദു എവിടെ വച്ചാലും ആ കോൺ എത്ര ഡിഗ്രി? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #geometry #thales #visualmath #learnmaths #srjedu #keralastudents #psc #education #reels"
