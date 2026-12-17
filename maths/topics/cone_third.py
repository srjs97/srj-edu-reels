"""Topic 21: a cone is exactly 1/3 of a cylinder (Malayalam voice-over, script 2026-12-17).

Facts checked in Python: r=3, h=4: pi*r^2*h = pi*9*4 = 36 pi; cone = 36 pi / 3 = 12 pi; 36 / 12 = 3;
a pyramid with the same base and height as a cube is 1/3 of the cube (answer to the question).
Scene cuts come from silencedetect on the recorded voice (9 sentences, clear pauses)."""
import math
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          clamp, prog, ease, ease_out, ease_back, lerp)

TITLE = "കോൺ = സിലിണ്ടറിന്റെ ⅓"
TAG = "കോൺ, സിലിണ്ടർ, ഗണിതം"
VOICE_END = 45.76
DURATION = 47.5
WOW_AT = 9.15
MUSIC_SEED = 0
QUESTION_AT = 40.2
QUESTION = "പിരമിഡ് = ക്യൂബിന്റെ എത്ര ഭാഗം?"

CAPTIONS = [
    ("കോൺ നിറയെ വെള്ളം, സിലിണ്ടറിലേക്ക്", 0.0, 3.9),
    ("എത്ര തവണ വേണം നിറയാൻ?", 4.1, 6.1),
    ("ഉത്തരം: കൃത്യം 3 തവണ!", 6.9, 9.7),
    ("സിലിണ്ടറിന്റെ വ്യാപ്തം കണ്ടുപിടിക്കാം", 10.4, 15.0),
    ("ആരം 3 സെ.മീ, ഉയരം 4 സെ.മീ", 15.9, 19.6),
    ("സിലിണ്ടറിന്റെ വ്യാപ്തം = 36 പൈ", 19.7, 21.9),
    ("അതേ അളവുള്ള കോൺ = 12 പൈ", 22.5, 25.4),
    ("36-നെ 12 കൊണ്ട് ഹരിച്ചാൽ 3", 26.0, 28.7),
    ("കോൺ = സിലിണ്ടറിന്റെ മൂന്നിലൊന്ന്", 29.4, 33.5),
    ("പിരമിഡ് ക്യൂബിന്റെ എത്ര ഭാഗം?", 34.2, 40.0),
    ("ലൈക്ക് ചെയ്യൂ, ഷെയർ ചെയ്യൂ, ഫോളോ ചെയ്യൂ", 40.9, 45.9),
]

RX, RY = 170, 46
CYL_H = 420
YB = 1150


def win(t, a, b, f=0.3):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def ell(c, cx, cy, rx, ry, a0=0, a1=2 * math.pi):
    c.save(); c.translate(cx, cy); c.scale(rx, ry); c.arc(0, 0, 1, a0, a1); c.restore()


def cyl(r, cx, yb, rx, ry, h, col, fill, a, lw=5):
    c = r.ctx
    if a <= 0.01:
        return
    yt = yb - h
    c.new_path(); c.rectangle(cx - rx, yt, 2 * rx, h)
    c.set_source_rgba(*col, 0.12 * a); c.fill()
    if fill > 0.001:
        ly = yb - fill * h
        c.new_path(); c.rectangle(cx - rx, ly, 2 * rx, yb - ly); c.set_source_rgba(*CYAN, 0.55 * a); c.fill()
        c.new_path(); ell(c, cx, yb, rx, ry); c.set_source_rgba(*CYAN, 0.55 * a); c.fill()
        c.new_path(); ell(c, cx, ly, rx, ry); c.set_source_rgba(*CYAN, 0.85 * a); c.fill()
    c.set_line_width(lw); c.set_source_rgba(*col, a)
    c.new_path(); c.move_to(cx - rx, yt); c.line_to(cx - rx, yb); c.stroke()
    c.new_path(); c.move_to(cx + rx, yt); c.line_to(cx + rx, yb); c.stroke()
    c.new_path(); ell(c, cx, yb, rx, ry, 0, math.pi); c.stroke()
    c.new_path(); ell(c, cx, yt, rx, ry); c.set_source_rgba(*col, 0.25 * a); c.fill_preserve()
    c.set_source_rgba(*col, a); c.stroke()


def cone(r, cx, yb, rx, ry, h, col, fill, a, lw=5, flip=False):
    c = r.ctx
    if a <= 0.01:
        return
    c.save(); c.translate(cx, yb)
    if flip:
        c.scale(1, -1)
    c.new_path(); c.move_to(0, -h); c.line_to(-rx, 0); c.line_to(rx, 0); c.close_path()
    c.set_source_rgba(*col, 0.12 * a); c.fill()
    if fill > 0.001:
        w = rx * (1 - fill)
        c.new_path(); c.move_to(-w, -fill * h); c.line_to(-rx, 0); c.line_to(rx, 0); c.line_to(w, -fill * h); c.close_path()
        c.set_source_rgba(*CYAN, 0.6 * a); c.fill()
        c.new_path(); ell(c, 0, 0, rx, ry); c.set_source_rgba(*CYAN, 0.5 * a); c.fill()
    c.set_line_width(lw); c.set_source_rgba(*col, a)
    c.new_path(); c.move_to(0, -h); c.line_to(-rx, 0); c.stroke()
    c.new_path(); c.move_to(0, -h); c.line_to(rx, 0); c.stroke()
    c.new_path(); ell(c, 0, 0, rx, ry, 0, math.pi); c.stroke()
    c.new_path(); ell(c, 0, 0, rx, ry, math.pi, 2 * math.pi); c.set_dash([10, 10]); c.set_source_rgba(*col, 0.5 * a); c.stroke()
    c.restore()


def row(r, parts, y, size, a):
    r.math_row(parts, W / 2, y, size, a)


def hook(r, t):
    if t >= 6.9:
        return
    a = 1 - ease(prog(t, 6.4, 0.45))
    pop = 1 if t < 0.001 else ease_back(prog(t, 0.2, 0.45))
    pop2 = 1 if t < 0.001 else ease_back(prog(t, 0.9, 0.45))
    q = 1 if t < 0.001 else ease_back(prog(t, 1.8, 0.4))
    r.glow(300, 880, 260, CYAN, 0.16 * a * pop)
    r.glow(780, 880, 260, ORANGE, 0.16 * a * pop2)
    fill = ease(prog(t, 3.0, 1.2)) * 0
    cone(r, 300, 1100, 140, 40, 380, CYAN, 1.0, a * pop)
    cyl(r, 780, 1100, 140, 40, 380, ORANGE, 0.0, a * pop2)
    r.math_row([("?", YELLOW)], 540, 700, 220 * max(q, 0.01), a * q)
    r.text("× ?", 540, 1100, 70, WHITE, a * q * 0.9, MATH)


def pour(r, t):
    if not (6.9 <= t < 10.6):
        return
    a = win(t, 6.9, 10.6, 0.3)
    lv = 0
    for i, t0 in enumerate((7.55, 8.3, 9.0)):
        lv += ease(prog(t, t0 + 0.1, 0.5)) / 3
    cyl(r, 540, YB, RX, RY, CYL_H, ORANGE, lv, a)
    surf = YB - lv * CYL_H
    for i, t0 in enumerate((7.55, 8.3, 9.0)):
        on = prog(t, t0, 0.65)
        if 0 < on < 1:
            sa = a * math.sin(on * math.pi)
            cone(r, 540, 470, 80, 22, 120, CYAN, 1 - ease(prog(t, t0 + 0.1, 0.5)), a * min(1, sa * 3), flip=True)
            r.line(540, 590, 540, surf, CYAN, 0.9 * sa, 9)
        p = ease_back(prog(t, t0, 0.35))
        if t >= t0:
            r.text(str(i + 1), 880, 470 + i * 0, 90 * max(p, 0.01), CYAN, a * p * (1 - ease(prog(t, t0 + 0.7, 0.25))) if i < 2 else a * p, MATH)
    if t >= WOW_AT:
        s = ease_back(prog(t, WOW_AT, 0.45))
        r.glow(540, 880, 380, YELLOW, 0.22 * a)
        r.text("3", 540, 1300, 200 * max(s, 0.01), YELLOW, a * s, MATH)
        p = prog(t, WOW_AT, 1.6)
        if 0 < p < 1:
            for i in range(70):
                ang = i * 2.399963
                d = ease_out(p) * (300 + (i * 97 % 400))
                col = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET][i % 6]
                r.circle(540 + math.cos(ang) * d, 880 + math.sin(ang) * d * 0.8, 7 * (1 - p) + 2, col, (1 - p) * 0.9)


def formula(r, t):
    if not (10.4 <= t < 22.3):
        return
    a = win(t, 10.4, 22.3, 0.35)
    cyl(r, 540, YB, RX, RY, CYL_H, ORANGE, 0, a)
    pi_a = ease(prog(t, 10.5, 0.4))
    r_a = ease(prog(t, 12.6, 0.4))
    h_a = ease(prog(t, 13.7, 0.4))
    parts = [("V = ", WHITE), ("π", YELLOW)]
    if t >= 12.6:
        parts += [(" × r", CYAN), ("2", CYAN, "sup")]
    if t >= 13.7:
        parts += [(" × h", PINK)]
    r.glow(540, 540, 330, YELLOW, 0.10 * a)
    row(r, parts, 540, 100, a * pi_a)
    # radius and height markers
    ya = YB - CYL_H
    r.line(540, ya, 540 + RX, ya, CYAN, a * r_a, 7)
    r.circle(540, ya, 9, CYAN, a * r_a)
    r.line(540 + RX + 55, ya, 540 + RX + 55, YB, PINK, a * h_a, 7)
    r.text("r", 540 + RX / 2, ya - 50, 56, CYAN, a * r_a, MATH, italic=True)
    r.text("h", 540 + RX + 95, YB - CYL_H / 2, 56, PINK, a * h_a, MATH, italic=True)
    if t >= 16.5:
        va = ease(prog(t, 16.6, 0.4))
        r.text("3", 540 + RX / 2, ya + 85, 60 * max(ease_back(prog(t, 16.6, 0.4)), 0.01), CYAN, a * va, MATH)
    if t >= 18.5:
        ha = ease_back(prog(t, 18.6, 0.4))
        r.text("4", 540 + RX + 130, YB - CYL_H / 2 + 80, 72 * max(ha, 0.01), PINK, a * min(1, ha), MATH)
    if t >= 19.5:
        row(r, [("π", YELLOW), (" × 3", CYAN), ("2", CYAN, "sup"), (" × 4", PINK)], 1290, 84, a * ease(prog(t, 19.6, 0.4)) * (1 - ease(prog(t, 20.9, 0.3))))
    if t >= 20.9:
        s = ease_back(prog(t, 20.9, 0.4))
        r.glow(540, 1290, 300, ORANGE, 0.2 * a)
        row(r, [("= ", DIM), ("36π", ORANGE)], 1290, 130 * max(s, 0.01), a * min(1, s))


def compare(r, t):
    if not (22.45 <= t < 34.0):
        return
    a = win(t, 22.45, 34.0, 0.35)
    ca = ease(prog(t, 22.5, 0.5))
    cxL, cxR = 300, 780
    cyl(r, cxL, 1050, 120, 34, 300, ORANGE, 0, a * ca)
    cone(r, cxR, 1050, 120, 34, 300, CYAN, 0.0, a * ca)
    r.glow(cxL, 1250, 200, ORANGE, 0.15 * a)
    r.text("36π", cxL, 1250, 100, ORANGE, a * ease(prog(t, 20.9, 0.3)) * 0 + a * ca, MATH)
    if t >= 24.5:
        s = ease_back(prog(t, 24.55, 0.4))
        r.glow(cxR, 1250, 200, CYAN, 0.2 * a)
        r.text("12π", cxR, 1250, 100 * max(s, 0.01), CYAN, a * min(1, s), MATH)
    if 26.0 <= t < 33.8:
        ra = ease(prog(t, 26.0, 0.4)) * (1 - ease(prog(t, 29.0, 0.3)))
        parts = [("36π", ORANGE), (" ÷ ", DIM), ("12π", CYAN)]
        if t >= 28.1:
            parts += [(" = ", DIM), ("3", YELLOW)]
        row(r, parts, 560, 100, a * ra)
    if t >= 29.4:
        fa = ease(prog(t, 29.4, 0.4))
        s = ease_back(prog(t, 29.4, 0.45))
        r.glow(540, 560, 360, GREEN, 0.2 * fa * a)
        r.text("⅓", 540, 470, 190 * max(s, 0.01), GREEN, a * fa, MATH)
        r.text("12π = 36π ÷ 3", 540, 630, 56, WHITE, a * ease(prog(t, 31.0, 0.4)), MATH)


def question(r, t):
    if not (34.1 <= t < 40.4):
        return
    a = win(t, 34.1, 40.4, 0.35)
    # cube (square) and pyramid (triangle) with the same base and height
    s = 280
    x1, x2, yb = 270, 810, 900
    p1 = ease_back(prog(t, 34.3, 0.4)); p2 = ease_back(prog(t, 35.0, 0.4))
    r.rect(x1 - s / 2, yb - s, s, s, ORANGE, a * min(1, p1) * 0.15)
    r.rect(x1 - s / 2, yb - s, s, s, ORANGE, a * min(1, p1), fill=False, lw=6)
    c = r.ctx
    c.new_path(); c.move_to(x2, yb - s); c.line_to(x2 - s / 2, yb); c.line_to(x2 + s / 2, yb); c.close_path()
    c.set_source_rgba(*CYAN, 0.15 * a * min(1, p2)); c.fill_preserve()
    c.set_line_width(6); c.set_source_rgba(*CYAN, a * min(1, p2)); c.stroke()
    r.text("ക്യൂബ്", x1, yb + 70, 1, WHITE, 0)
    q = ease_back(prog(t, 36.4, 0.4))
    r.math_row([("?", YELLOW)], 540, 700, 200 * max(q, 0.01), a * min(1, q))
    r.glow(x2, 760, 200, CYAN, 0.12 * a)


def final(r, t):
    if t < 41.4:
        return
    a = ease(prog(t, 41.4, 0.5))
    s = ease_back(prog(t, 41.4, 0.5))
    r.glow(540, 700, 380, GREEN, 0.16 * a)
    r.math_row([("V", WHITE), (" = ", DIM), ("⅓", GREEN), (" π r", YELLOW), ("2", YELLOW, "sup"), (" h", PINK)],
               540, 700, 100 * max(s, 0.01), a)


def end_brand(r, t):
    if t >= VOICE_END:
        r.text("SRJ EDU APP", W / 2, 880, 76, YELLOW, ease(prog(t, VOICE_END + 0.05, 0.4)), "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    pour(r, t)
    formula(r, t)
    compare(r, t)
    question(r, t)
    final(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("pop", 0.9, 0.7, 5), ("pop", 1.8, 0.8, 9), ("whoosh", 6.5, 0.5)]
    for i, t0 in enumerate((7.55, 8.3, 9.0)):
        ev += [("whoosh", t0, 0.3), ("pop", t0 + 0.3, 0.6, 3 + i * 3)]
    ev += [("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12), ("chime", WOW_AT + 0.1, 0.7, 12),
           ("whoosh", 10.3, 0.45), ("pop", 10.6, 0.6, 0), ("pop", 12.7, 0.6, 4), ("pop", 13.8, 0.6, 7),
           ("pop", 16.7, 0.6, 4), ("pop", 18.7, 0.6, 7), ("click", 19.7, 0.5, 2), ("chime", 21.0, 0.7, 9),
           ("whoosh", 22.3, 0.45), ("pop", 22.6, 0.6, 0), ("pop", 24.6, 0.7, 7), ("whoosh", 26.0, 0.4),
           ("click", 27.5, 0.5, 3), ("chime", 28.2, 0.7, 12), ("whoosh", 29.3, 0.4), ("pop", 29.5, 0.7, 5),
           ("chime", 29.7, 0.6, 12), ("whoosh", 34.1, 0.4), ("pop", 34.4, 0.6, 2), ("pop", 35.1, 0.6, 6),
           ("pop", 36.5, 0.6, 9), ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
           ("chime", 41.5, 0.6, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "കോൺ = സിലിണ്ടറിന്റെ ⅓ ആണോ? 🤯 ഗണിതത്തിലെ രഹസ്യം #shorts"
CAPTION = """ഒരു കോൺ നിറയെ വെള്ളം, അതേ വലിപ്പമുള്ള സിലിണ്ടറിലേക്ക് ഒഴിച്ചാൽ എത്ര തവണ വേണം? 🤯

കൃത്യം 3 തവണ! ആരം 3, ഉയരം 4 ആണെങ്കിൽ സിലിണ്ടറിന്റെ വ്യാപ്തം π × 3² × 4 = 36π. കോണിന്റെ വ്യാപ്തം 12π. 36π ÷ 12π = 3 ✅
അതായത് കോണിന്റെ വ്യാപ്തം = ⅓ π r² h

🧠 നിങ്ങളുടെ ഉത്തരം: ഒരേ അടിത്തറയും ഉയരവുമുള്ള പിരമിഡിന്റെ വ്യാപ്തം ക്യൂബിന്റെ എത്ര ഭാഗം? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #mathtricks #visualmath #learnmaths #srjedu #keralastudents #psc #education #reels"
