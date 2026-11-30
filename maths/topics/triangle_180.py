"""Topic: the angles of every triangle add to 180 degrees, shown by tearing off the three corners
and lining them up on a straight line.

Facts checked (computed, not typed from memory):
  triangles shown (A, B, C in degrees): 50+60+70 = 180, 90+35+55 = 180, 30+40+110 = 180, 55+65+60 = 180;
  every triangle is built from its base angles A, B with the law of sines (AC = AB sin B / sin C), and the
  drawn apex angle is measured back from the coordinates and asserted equal to 180 - A - B;
  on the line: A fills 0..55, C turned 180 degrees fills 55..115, B fills 115..180, so together 180 = a
  straight angle (C's wedge points from 180+A to 360-B; turned 180 it points from A to 180-B).
  Ending question: the angles of a quadrilateral add to 2 x 180 = 360 (two triangles).
"""
import math
from maths.engine import (W, H, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, SANS, MATH,
                          clamp, prog, ease, ease_out, ease_back, lerp, window)

TITLE = "Every triangle hides a straight line"
DURATION = 36.0
WOW_AT = 20.4
MUSIC_SEED = 1          # topic n = 4

COL_A, COL_B, COL_C = ORANGE, CYAN, PINK
BX0, BX1, BY = 240.0, 840.0, 1060.0      # triangle base
KEYS = [(50, 60), (90, 35), (30, 40), (55, 65)]   # base angles (A, B); C = 180 - A - B
# hold windows: K1 until 5.4, morph 5.4-6.1, K2 until 8.1, morph 8.1-8.8, K3 until 10.8, morph 10.8-11.5, K4
MORPHS = [(5.4, 6.1), (8.1, 8.8), (10.8, 11.5)]
SUM_AT = [4.4, 7.0, 9.7]                 # when "= 180°" lands for K1..K3
LINE_Y, PX = 1330.0, W / 2               # the straight line the corners land on
RW = 120.0                               # torn corner radius
MOVES = {"A": (13.0, 14.6), "B": (15.2, 16.8), "C": (17.6, 20.2)}
TEAR_T = 11.8
END_T = 24.6


def tri(a, b):
    """Vertices (screen coords) of the triangle with base angles a, b (degrees)."""
    ra, rb = math.radians(a), math.radians(b)
    ac = (BX1 - BX0) * math.sin(rb) / math.sin(ra + rb)
    return (BX0, BY), (BX1, BY), (BX0 + ac * math.cos(ra), BY - ac * math.sin(ra))


def _angle_at(p, q, s):
    v1 = (q[0] - p[0], q[1] - p[1]); v2 = (s[0] - p[0], s[1] - p[1])
    cos = (v1[0] * v2[0] + v1[1] * v2[1]) / (math.hypot(*v1) * math.hypot(*v2))
    return math.degrees(math.acos(cos))


for _a, _b in KEYS:
    _A, _B, _C = tri(_a, _b)
    assert abs(_angle_at(_A, _B, _C) - _a) < 1e-9 and abs(_angle_at(_B, _A, _C) - _b) < 1e-9
    assert abs(_angle_at(_C, _A, _B) - (180 - _a - _b)) < 1e-9 and 180 - _a - _b > 0
assert [a + b + (180 - a - b) for a, b in KEYS] == [180] * 4
assert 55 + 60 + 65 == 180 and 2 * 180 == 360
FA, FB = KEYS[-1]
FC = 180 - FA - FB                       # 60


def cur_angles(t):
    k = 0
    for i, (t0, t1) in enumerate(MORPHS):
        if t >= t1:
            k = i + 1
        elif t >= t0:
            p = ease(prog(t, t0, t1 - t0))
            (a0, b0), (a1, b1) = KEYS[i], KEYS[i + 1]
            return lerp(a0, a1, p), lerp(b0, b1, p), None
    return KEYS[k][0], KEYS[k][1], k


def sector(r, cx, cy, rad, th0, th1, col, alpha, fill=True, lw=3):
    """Wedge at (cx, cy) between maths angles th0..th1 (degrees, counter-clockwise, y up)."""
    if alpha <= 0.001:
        return
    c = r.ctx
    c.new_path()
    c.move_to(cx, cy)
    c.arc(cx, cy, rad, math.radians(-th1), math.radians(-th0))
    c.close_path()
    c.set_source_rgba(*col, alpha)
    if fill:
        c.fill()
    else:
        c.set_line_width(lw); c.stroke()


def polygon(r, pts, col, alpha, fill=False, lw=4):
    if alpha <= 0.001:
        return
    c = r.ctx
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    c.set_source_rgba(*col, alpha)
    if fill:
        c.fill()
    else:
        c.set_line_width(lw); c.stroke()


def wedge(r, cx, cy, rad, th0, th1, col, a, label=None):
    sector(r, cx, cy, rad, th0, th1, col, 0.55 * a)
    sector(r, cx, cy, rad, th0, th1, col, 0.95 * a, fill=False, lw=3)
    if label:
        mid = math.radians((th0 + th1) / 2)
        r.text(label, cx + math.cos(mid) * rad * 0.62, cy - math.sin(mid) * rad * 0.62, 30, WHITE, a, SANS, bold=True)


def corner_ranges(a, b):
    """Wedge angle ranges at A, B, C (maths degrees)."""
    return (0, a), (180 - b, 180), (180 + a, 360 - b)


def draw_triangle(r, t):
    fade = 1 - ease(prog(t, END_T, 0.6))
    if fade <= 0:
        return
    a, b, _ = cur_angles(t)
    A, B, C = tri(a, b)
    rA, rB, rC = corner_ranges(a, b)
    polygon(r, [A, B, C], WHITE, 0.06 * fade, fill=True)
    polygon(r, [A, B, C], WHITE, 0.9 * fade, lw=5)
    grow = ease(prog(t, TEAR_T, 0.8))
    rad = lerp(70, RW, grow)
    for key, P, rng, col in (("A", A, rA, COL_A), ("B", B, rB, COL_B), ("C", C, rC, COL_C)):
        t0 = MOVES[key][0]
        if t >= t0:   # torn away: leave a dashed ghost
            sector(r, P[0], P[1], rad, rng[0], rng[1], col, 0.35 * fade, fill=False, lw=2)
            continue
        lift = 0.25 * window(t, TEAR_T + 0.2, t0, 0.3) * (0.5 + 0.5 * math.sin(t * 6))
        wedge(r, P[0], P[1], rad, rng[0], rng[1], col, fade * (1 if t > 0.001 else 1) + lift)
    # vertex letters (hook + exploration)
    la = 1 - ease(prog(t, TEAR_T, 0.5))
    for L, P, col, d in (("A", A, COL_A, (-38, 28)), ("B", B, COL_B, (38, 28)), ("C", C, COL_C, (0, -44))):
        r.text(L, P[0] + d[0], P[1] + d[1], 46, col, la * fade, MATH, italic=True)


def piece_pose(key, t):
    """Centre, rotation (deg) and progress of a torn corner on its way to the line."""
    A, B, C = tri(FA, FB)
    start = {"A": A, "B": B, "C": C}[key]
    rot_end = 180 if key == "C" else 0
    t0, t1 = MOVES[key]
    p = ease(prog(t, t0, t1 - t0))
    x = lerp(start[0], PX, p)
    y = lerp(start[1], LINE_Y, p) - math.sin(p * math.pi) * 120   # small arc in flight
    return x, y, rot_end * p, p


def draw_pieces(r, t):
    if t < MOVES["A"][0]:
        return
    fade = 1 - ease(prog(t, END_T, 0.6))
    rA, rB, rC = corner_ranges(FA, FB)
    # the straight line
    la = ease(prog(t, MOVES["A"][0], 0.6)) * fade
    wow = ease(prog(t, WOW_AT, 0.3))
    r.line(PX - 300, LINE_Y, PX + 300, LINE_Y, YELLOW if wow > 0 else DIM, la * lerp(0.6, 1, wow), lw=lerp(3, 7, wow))
    if wow > 0:
        r.glow(PX, LINE_Y, 360, YELLOW, 0.18 * wow * fade)
    for key, rng, col, val in (("A", rA, COL_A, FA), ("B", rB, COL_B, FB), ("C", rC, COL_C, FC)):
        if t < MOVES[key][0]:
            continue
        x, y, rot, p = piece_pose(key, t)
        wedge(r, x, y, RW, rng[0] + rot, rng[1] + rot, col, fade, f"{val}°" if p >= 1 else None)
    if wow > 0:
        c = r.ctx
        c.new_path(); c.arc(PX, LINE_Y, RW + 24, math.pi, 2 * math.pi)
        c.set_source_rgba(*YELLOW, 0.9 * wow * fade); c.set_line_width(4); c.stroke()
        r.text("180°", PX, LINE_Y - RW - 70, lerp(40, 60, ease_back(prog(t, WOW_AT, 0.4))), YELLOW, wow * fade, MATH, bold=True)


def particles(r, t, t0, cx, cy):
    p = prog(t, t0, 1.6)
    if p <= 0 or p >= 1:
        return
    cols = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET]
    for i in range(70):
        ang = i * 2.399963
        sp = 300 + (i * 97 % 400)
        d = ease_out(p) * sp
        r.circle(cx + math.cos(ang) * d, cy + math.sin(ang) * d, 7 * (1 - p) + 2, cols[i % 6], (1 - p) * 0.9)


def top_equation(r, t):
    y = 340
    if t < 3.6:   # hook (frame 0 = thumbnail)
        out = ease(prog(t, 3.0, 0.5))
        qa = (1 if t < 0.001 else ease_back(prog(t, 1.2, 0.35))) * (1 - out)
        r.math_row([("A", COL_A), (" + ", DIM), ("B", COL_B), (" + ", DIM), ("C", COL_C)], W / 2, y, 96, 1 - out)
        r.glow(W / 2, y + 125, 160, ORANGE, 0.3 * qa)
        r.math_row([("= ?", ORANGE)], W / 2, y + 125, 104 * max(qa, 0.01), qa)
    elif t < TEAR_T - 0.2:
        a, b, k = cur_angles(t)
        al = ease(prog(t, 3.6, 0.4)) * (1 - ease(prog(t, TEAR_T - 0.6, 0.4)))
        if k is None or k > 2:
            ia, ib = round(a), round(b)
            r.math_row([(f"{ia}°", COL_A), (" + ", DIM), (f"{ib}°", COL_B), (" + ", DIM), ("…", COL_C)],
                       W / 2, y, 76, al * 0.6)
            return
        A_, B_, C_ = KEYS[k][0], KEYS[k][1], 180 - KEYS[k][0] - KEYS[k][1]
        r.math_row([(f"{A_}°", COL_A), (" + ", DIM), (f"{B_}°", COL_B), (" + ", DIM), (f"{C_}°", COL_C)],
                   W / 2, y, 76, al)
        s = ease_back(prog(t, SUM_AT[k], 0.35))
        if s > 0:
            r.math_row([("= ", DIM), ("180°", YELLOW)], W / 2, y + 100, 80 * max(s, 0.01), al * clamp(s))
    elif t < END_T + 0.2:
        al = ease(prog(t, TEAR_T, 0.4)) * (1 - ease(prog(t, END_T - 0.2, 0.4)))
        parts = [("A", COL_A)]
        if t >= MOVES["B"][1]:
            parts += [(" + ", DIM), ("B", COL_B)]
        if t >= MOVES["C"][1]:
            parts += [(" + ", DIM), ("C", COL_C)]
        if t >= MOVES["A"][1]:
            r.math_row(parts, W / 2, y, 86, al)
        if MOVES["C"][1] <= t < WOW_AT:
            r.math_row([("= ?", ORANGE)], W / 2, y + 100, 80, al * (0.6 + 0.4 * math.sin(t * 8)))
        rv = ease(prog(t, WOW_AT, 0.25))
        if rv > 0:
            r.math_row([("= ", DIM), ("180°", YELLOW)], W / 2, y + 100,
                       lerp(60, 96, ease_back(prog(t, WOW_AT, 0.4))), al * rv)


def draw_ending(r, t):
    if t < END_T + 0.4:
        return
    a = ease(prog(t, END_T + 0.5, 0.5))
    # small triangle with its three coloured corners
    s = 0.42
    A, B, C = tri(FA, FB)
    cx, top = W / 2, 330
    def m(P):
        return (cx + (P[0] - W / 2) * s, top + (P[1] - C[1]) * s)
    mA, mB, mC = m(A), m(B), m(C)
    rA, rB, rC = corner_ranges(FA, FB)
    polygon(r, [mA, mB, mC], WHITE, 0.08 * a, fill=True)
    polygon(r, [mA, mB, mC], WHITE, 0.9 * a, lw=4)
    for P, rng, col in ((mA, rA, COL_A), (mB, rB, COL_B), (mC, rC, COL_C)):
        wedge(r, P[0], P[1], 46, rng[0], rng[1], col, a)
    r.glow(W / 2, 820, 420, ORANGE, 0.16 * a)
    r.math_row([("A", COL_A), (" + ", DIM), ("B", COL_B), (" + ", DIM), ("C", COL_C), (" = ", DIM), ("180°", YELLOW)],
               W / 2, 780, 92, a)
    r.text("in EVERY triangle", W / 2, 890, 44, DIM, a * ease(prog(t, END_T + 1.2, 0.5)), SANS, bold=True)


def scene(r, t):
    draw_triangle(r, t)
    draw_pieces(r, t)
    particles(r, t, WOW_AT, PX, LINE_Y - 60)
    top_equation(r, t)
    draw_ending(r, t)


TAG = "TRIANGLE  ×  ANGLE SUM"
QUESTION_AT = 31.6
QUESTION = "A quadrilateral's angles add to?"
CAPTIONS = [
    ("Any triangle. Add its 3 angles. Same total?", 0.0, 3.3),
    ("Thin, wide or right-angled...", 3.6, 8.0),
    ("...the total is always 180°", 8.1, 11.4),
    ("But WHY? Tear off the 3 corners!", 11.7, 12.9),
    ("Put corner A on a straight line...", 13.0, 15.0),
    ("...then corner B on the other end...", 15.2, 17.4),
    ("...turn corner C and drop it in the gap", 17.6, WOW_AT),
    ("A straight line! A + B + C = 180°", WOW_AT + 0.2, 24.4),
    ("Every triangle, every shape: 180°", 25.2, 28.4),
    ("The torn corners always make a line", 28.5, 31.4),
]


def sfx():
    ev = [("click", 0.1, 0.6, 0), ("click", 0.35, 0.6, 4), ("click", 0.6, 0.6, 7), ("pop", 1.2, 0.8, 0),
          ("whoosh", 3.0, 0.5)]
    for i, t0 in enumerate(SUM_AT):
        ev += [("chime", t0, 0.6, [0, 4, 7][i])]
    for t0, _ in MORPHS:
        ev.append(("whoosh", t0, 0.45))
    ev += [("sparkle", TEAR_T, 0.5, 2)]
    for i, key in enumerate(("A", "B", "C")):
        t0, t1 = MOVES[key]
        ev += [("whoosh", t0, 0.55), ("pop", t1, 0.7, [2, 5, 9][i])]
    ev += [("click", MOVES["A"][1] + 0.05, 0.5, 2), ("click", MOVES["B"][1] + 0.05, 0.5, 5),
           ("riser", WOW_AT, 0.75), ("boom", WOW_AT, 0.95), ("sparkle", WOW_AT + 0.05, 0.6, 12),
           ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", END_T, 0.4), ("chime", END_T + 0.55, 0.6, 0),
           ("pop", END_T + 1.2, 0.5, 7)]
    return ev


YT_TITLE = "Every triangle hides a straight line 🤯 Angle sum = 180° #shorts"
CAPTION = """Why do the angles of EVERY triangle add up to 180°? 🤯

Thin, wide or right-angled: 50+60+70, 90+35+55, 30+40+110, all 180°.
Tear off the three corners and put them side by side: A, then B, and turn C into the gap.
They fit exactly on a straight line, and a straight line is 180° ✅
So A + B + C = 180° in every triangle.

🧠 Your turn: what do the 4 angles of a quadrilateral add to? Comment below 👇

📌 Save this for your next maths exam
🔔 Follow @srj_edu_app for a new maths visual every night"""
HASHTAGS = "#maths #math #mathematics #geometry #triangle #anglesumproperty #visualmath #mathproof #learnmaths #srjedu #keralastudents #psc #education #reels"
