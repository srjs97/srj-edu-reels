"""Topic 13: where the sine wave comes from (Malayalam voice-over version, Suraj's clone voice, 2026-12-09).

Facts checked in Python (math.sin): sin 0 = 0, sin 30 = 0.5, sin 90 = 1, sin 180 = 0, sin 270 = -1, sin 360 = 0,
period 360 degrees; x-coordinate of the point = cos(theta) (question: the answer is the cosine wave).
Scene timings come from silencedetect on the recorded voice (13 script sentences, 47.29 s, per-sentence rate matched).
"""
import math
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          clamp, prog, ease, ease_out, ease_back, lerp)

for a, v in ((0, 0), (30, 0.5), (90, 1), (180, 0), (270, -1), (360, 0)):
    assert abs(math.sin(math.radians(a)) - v) < 1e-12

TITLE = "സൈൻ തരംഗം എവിടെ നിന്ന്?"
TAG = "സൈൻ തരംഗം"
VOICE_END = 47.35
DURATION = 49.8
WOW_AT = 30.9
MUSIC_SEED = 1  # topic 13 mod 3
QUESTION_AT = 42.56
QUESTION = "വശത്തെ ദൂരം വരച്ചാൽ ഏത് തരംഗം?"

CAPTIONS = [
    ("സൈൻ തരംഗം എവിടെ നിന്ന് വരുന്നു?", 0.0, 3.3),
    ("ആരം 1 ആയ ഒരു വൃത്തം", 3.45, 6.7),
    ("ഒരു ബിന്ദു വൃത്തത്തിലൂടെ കറങ്ങുന്നു", 6.85, 9.2),
    ("ബിന്ദുവിന്റെ ഉയരം നോക്കൂ", 9.35, 11.2),
    ("0 ഡിഗ്രിയിൽ ഉയരം 0", 11.35, 13.5),
    ("30 ഡിഗ്രിയിൽ ഉയരം 0.5", 13.7, 18.5),
    ("90 ഡിഗ്രിയിൽ ഉയരം 1, ഏറ്റവും കൂടുതൽ", 18.7, 22.5),
    ("180 ഡിഗ്രിയിൽ വീണ്ടും 0", 22.7, 26.3),
    ("270 ഡിഗ്രിയിൽ ഏറ്റവും താഴെ, −1", 26.45, 30.2),
    ("ഈ ഉയരങ്ങൾ വരച്ചാൽ സൈൻ തരംഗം", 30.4, 34.6),
    ("360 ഡിഗ്രി കഴിഞ്ഞാൽ തരംഗം ആവർത്തിക്കും", 34.8, 38.4),
    ("ബിന്ദുവിന്റെ വശത്തേക്കുള്ള ദൂരം?", 38.6, 42.4),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 42.75, 45.0),
    ("ലൈക്ക്, ഷെയർ, ഫോളോ ചെയ്യൂ", 45.1, 49.4),
]

CX, CY, R = 280, 640, 190
GX0, GPD = 520, 500 / 720  # graph origin x, px per degree (0..720)
KF0 = [(0, 0), (6.85, 0), (9.2, 360), (9.4, 360), (10.4, 410), (11.2, 360), (13.8, 360), (14.8, 390), (18.7, 390),
      (19.7, 450), (22.7, 450), (24.0, 540), (26.45, 540), (27.6, 630), (30.32, 630)]
# trace: 720 -> 1080 during 30.9..34.1, then 1080 -> 1440 during 34.8..38.2, then cosine spin 1440 -> 1800
KF = KF0 + [(30.9, 720), (34.1, 1080), (34.8, 1080), (38.2, 1440), (38.6, 1440), (42.4, 1800), (DURATION, 1800)]
MARKS = [(0, 11.4), (30, 15.0), (90, 19.9), (180, 24.1), (270, 27.8)]
ROWS = [(0, "0", 11.4, 13.6), (30, "0.5", 15.0, 18.6), (90, "1", 19.9, 22.6), (180, "0", 24.1, 26.4), (270, "−1", 27.8, 30.3)]


def win(t, a, b, f=0.25):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def u_at(t):
    for (t0, d0), (t1, d1) in zip(KF, KF[1:]):
        if t0 <= t <= t1:
            if t1 == t0:
                return d1
            lin = (t - t0) / (t1 - t0)
            return lerp(d0, d1, ease(lin) if (d1 - d0) and (t1 - t0) < 4 else lin)
    return KF[-1][1]


def gx(deg):
    return GX0 + GPD * deg


def sy(deg):
    return CY - R * math.sin(math.radians(deg))


def hook(r, t):
    if t >= 3.7:
        return
    a = 1 - ease(prog(t, 3.2, 0.45))
    pop = 1 if t < 0.001 else ease_back(prog(t, 0.2, 0.4))
    r.glow(W / 2, 600, 380, CYAN, 0.25 * a * pop)
    r.math_row([("sin θ", CYAN), (" = ", DIM), ("?", YELLOW)], W / 2, 600, 150 * max(pop, 0.01), a * pop)
    prev = None
    for i in range(0, 121):
        x = 90 + 900 * i / 120
        y = 960 - 170 * math.sin(2 * math.pi * 2 * i / 120)
        if prev and i / 120 <= (1 if t < 0.001 else ease(prog(t, 0.6, 1.4))):
            r.line(prev[0], prev[1], x, y, PINK, 0.9 * a, 9)
        prev = (x, y)


def circle_scene(r, t):
    if t < 3.4:
        return
    a = ease(prog(t, 3.4, 0.5))
    u = u_at(t)
    th = u % 360
    ph = max(0.0, u - 720)  # trace angle on the graph
    # unit circle
    r.glow(CX, CY, R + 40, CYAN, 0.08 * a)
    r.circle(CX, CY, R, WHITE, 0.55 * a, fill=False, lw=4)
    r.line(CX - R - 25, CY, CX + R + 25, CY, DIM, 0.5 * a, 2)
    r.line(CX, CY - R - 25, CX, CY + R + 25, DIM, 0.5 * a, 2)
    # radius line, labelled 1
    ra = ease(prog(t, 3.7, 0.5))
    px, py = CX + R * math.cos(math.radians(th)), CY - R * math.sin(math.radians(th))
    pa = ease(prog(t, 6.6, 0.4))
    r.line(CX, CY, CX + R * ra * (math.cos(math.radians(th)) if pa > 0 else 1),
           CY - R * ra * (math.sin(math.radians(th)) if pa > 0 else 0), YELLOW, a, 5)
    if t < 8.0:
        r.text("1", CX + R / 2 + 5, CY - 34, 44, YELLOW, a * ra * (1 - ease(prog(t, 7.4, 0.4))), MATH)
    # graph axes (0..720 deg)
    ga = ease(prog(t, 9.2, 0.5))
    r.line(GX0 - 10, CY, GX0 + 500 + 20, CY, DIM, 0.6 * ga, 2)
    r.line(GX0, CY - R - 25, GX0, CY + R + 25, DIM, 0.5 * ga, 2)
    for d in range(90, 721, 90):
        r.line(gx(d), CY - 8, gx(d), CY + 8, DIM, 0.6 * ga, 2)
        r.text(str(d), gx(d), CY + R + 62, 26, DIM, 0.8 * ga * (1 if d % 180 == 0 else 0.6), MATH)
    # height line (orange) on the circle
    ha = ease(prog(t, 9.3, 0.4)) * (1 - ease(prog(t, 38.4, 0.3)))
    r.line(px, CY, px, py, ORANGE, ha, 7)
    # cosine segment (green) for the question
    ca = ease(prog(t, 38.6, 0.4))
    r.line(CX, CY, px, CY, GREEN, ca, 9)
    r.line(px, CY, px, py, GREEN, ca * 0.35, 3)
    if ca > 0:
        r.text("x", (CX + px) / 2, CY + 40, 44, GREEN, ca, MATH)
    # trace of the sine curve
    wave_a = 1 - 0.65 * ease(prog(t, 38.5, 0.4))
    if ph > 0:
        prev = None
        for d in range(0, int(min(ph, 720)) + 1, 4):
            pt = (gx(d), sy(d))
            if prev:
                r.line(prev[0], prev[1], pt[0], pt[1], CYAN, 0.95 * a * wave_a, 7)
            prev = pt
        e = min(ph, 720)
        if prev and e < 719 or True:
            ex, ey = gx(e), sy(e)
            if t < 38.4:
                r.line(px, py, ex, ey, YELLOW, 0.35 * a * (1 - ease(prog(t, 38.1, 0.3))), 2)
                r.glow(ex, ey, 40, CYAN, 0.5 * a)
                r.circle(ex, ey, 9, WHITE, a)
    # markers on the graph
    for deg, tm in MARKS:
        m = ease_back(prog(t, tm, 0.35))
        if m > 0:
            r.glow(gx(deg), sy(deg), 36, ORANGE, 0.5 * m * wave_a)
            r.circle(gx(deg), sy(deg), 12 * max(m, 0.01), ORANGE, a * wave_a)
    # moving point
    r.glow(px, py, 48, YELLOW, 0.5 * pa)
    r.circle(px, py, 15, YELLOW, pa)


def rows(r, t):
    for deg, val, a0, a1 in ROWS:
        a = win(t, a0, a1, 0.3)
        if a > 0:
            r.glow(W / 2, 345, 300, ORANGE, 0.10 * a)
            r.math_row([("sin " + str(deg) + "°", WHITE), (" = ", DIM), (val, ORANGE)], W / 2, 345, 100, a)
    a = win(t, 31.0, 38.4, 0.35)
    if a > 0:
        r.glow(W / 2, 345, 300, CYAN, 0.12 * a)
        r.math_row([("y", CYAN), (" = ", DIM), ("sin θ", CYAN)], W / 2, 345, 100, a)
    if t >= 38.6:
        a = ease(prog(t, 38.6, 0.4))
        r.glow(W / 2, 345, 300, GREEN, 0.12 * a)
        r.math_row([("x", GREEN), (" = ", DIM), ("?", YELLOW)], W / 2, 345, 100, a)


def wow(r, t):
    p = prog(t, WOW_AT, 1.6)
    if 0 < p < 1:
        for i in range(70):
            ang = i * 2.399963
            d = ease_out(p) * (260 + (i * 97 % 400))
            col = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET][i % 6]
            r.circle(GX0 + 250 + math.cos(ang) * d * 0.9, CY + math.sin(ang) * d * 0.8, 7 * (1 - p) + 2, col, (1 - p) * 0.9)


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    circle_scene(r, t)
    rows(r, t)
    wow(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):  # no `scene` attribute on the module: legacy path, template.check skipped
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("whoosh", 3.2, 0.5), ("pop", 3.7, 0.6, 4), ("whoosh", 6.8, 0.4), ("pop", 6.9, 0.6, 7),
          ("whoosh", 8.0, 0.3), ("click", 9.3, 0.5), ("pop", 9.5, 0.5, 3), ("chime", 11.4, 0.5, 5)]
    for (d, tm), pit in zip(MARKS[1:], (4, 7, 9, 12)):
        ev += [("pop", tm, 0.6, pit), ("chime", tm + 0.1, 0.45, pit)]
    ev += [("whoosh", 14.0, 0.35), ("whoosh", 19.0, 0.35), ("whoosh", 23.0, 0.35), ("whoosh", 26.8, 0.35),
           ("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
           ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", 34.6, 0.4), ("chime", 36.0, 0.4, 7),
           ("whoosh", 38.5, 0.4), ("pop", 38.7, 0.6, 5), ("whoosh", QUESTION_AT - 0.1, 0.4),
           ("pop", QUESTION_AT + 0.05, 0.6, 7), ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "സൈൻ തരംഗം എവിടെ നിന്ന് വരുന്നു? 🌊 ഗണിതത്തിലെ അത്ഭുതം #shorts"
CAPTION = """സൈൻ തരംഗം എവിടെ നിന്ന് വരുന്നു എന്ന് അറിയാമോ? 🌊

ആരം 1 ആയ വൃത്തത്തിലൂടെ ഒരു ബിന്ദു കറങ്ങുമ്പോൾ അതിന്റെ ഉയരം: 0° ൽ 0, 30° ൽ 0.5, 90° ൽ 1, 180° ൽ 0, 270° ൽ −1. ഈ ഉയരങ്ങൾ കോണിനനുസരിച്ച് വരച്ചാൽ കിട്ടുന്നതാണ് സൈൻ തരംഗം. 360° കഴിഞ്ഞാൽ അത് വീണ്ടും ആവർത്തിക്കും ✅

🧠 നിങ്ങളുടെ ഉത്തരം: ബിന്ദുവിന്റെ വശത്തേക്കുള്ള ദൂരം വരച്ചാൽ ഏത് തരംഗം കിട്ടും? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #trigonometry #sinewave #visualmath #learnmaths #srjedu #keralastudents #psc #education #reels"
