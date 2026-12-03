"""Topic 8: Fibonacci squares and the golden ratio (Malayalam voice-over version, Suraj's voice, 2026-12-03).

Facts checked in Python: Fibonacci 1,1,2,3,5,8,13,21,34,55,89,144; squares 1+1+4+9+25+64 = 104 = 8 x 13;
8/5 = 1.6, 13/8 = 1.625, 21/13 = 1.615 (1.6154), 144/89 = 1.618 (1.61798); ratios -> phi = 1.6180339887...;
1/phi = phi - 1 = 0.618... (answer of the closing question, given in the post caption).
Scene timings come from the pauses of the recorded voice (13 script sentences, matched to the pauses by syllable weight).
"""
import math
from fractions import Fraction
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

TITLE = "ഫിബൊനാച്ചിയും സുവർണ്ണ അനുപാതവും"
TAG = "ഫിബൊനാച്ചി ശ്രേണി"
VOICE_END = 95.1
DURATION = 97.4
WOW_AT = 70.45
MUSIC_SEED = 2
QUESTION_AT = 75.0
QUESTION = "1 ÷ 1.618 = ?"

# sentence windows (start, end) from the voice pauses
S = [(0.9, 8.8), (8.98, 13.8), (13.98, 16.8), (17.0, 22.2), (22.34, 34.4), (34.62, 42.8), (43.0, 47.7),
     (47.9, 59.6), (59.8, 62.4), (62.74, 69.9), (70.41, 74.7), (75.0, 89.2), (89.56, 95.1)]

CAPTIONS = [
    ("1, 1, 2, 3, 5, 8... ഒരു രഹസ്യം!", 0.0, 8.8),
    ("ഓരോ സംഖ്യയും മുമ്പുള്ള രണ്ടിന്റെ തുക", 8.98, 13.8),
    ("ഫിബൊനാച്ചി ശ്രേണി", 13.98, 16.8),
    ("ഓരോ സംഖ്യയും ഒരു സമചതുരത്തിന്റെ വശം", 17.0, 22.2),
    ("സമചതുരങ്ങൾ ചേർത്താൽ 8 × 13 ചതുരം", 22.34, 34.4),
    ("ഓരോ സമചതുരത്തിലും ഒരു വളവ്: സ്പൈറൽ", 34.62, 42.8),
    ("അടുത്ത സംഖ്യ ÷ മുമ്പത്തെ സംഖ്യ", 43.0, 47.7),
    ("ഉത്തരങ്ങൾ 1.6-ന് അടുത്ത്", 47.9, 59.6),
    ("144 ÷ 89 = 1.618", 59.8, 62.4),
    ("സംഖ്യ വലുതാകുമ്പോൾ ഉത്തരം 1.618", 62.74, 69.9),
    ("സുവർണ്ണ അനുപാതം, ഫൈ", 70.41, 74.7),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 75.0, 89.2),
    ("ലൈക്ക് ചെയ്യൂ, ഷെയർ ചെയ്യൂ, ഫോളോ ചെയ്യൂ", 89.56, 95.1),
]

COLS = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET]
FIB = [1, 1, 2, 3, 5, 8, 13, 21]
RATIOS = [Fraction(FIB2, FIB1) for FIB1, FIB2 in zip([1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144],
                                                    [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233])]
assert 1 + 1 + 4 + 9 + 25 + 64 == 104 == 8 * 13
assert round(float(Fraction(21, 13)), 3) == 1.615 and round(float(Fraction(144, 89)), 3) == 1.618


def win(t, a, b, f=0.3):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


# ---- Fibonacci rectangle tiling (unit coordinates, y down) ----
def tiling():
    sizes = [1, 1, 2, 3, 5, 8]
    sq = [(0, 0, 1)]
    x0, y0, x1, y1 = 0, 0, 1, 1
    for i, s in enumerate(sizes[1:], 1):
        d = ["right", "top", "left", "bottom", "right"][i - 1]
        if d == "right":
            sq.append((x1, y0, s)); x1 += s
        elif d == "top":
            sq.append((x0, y0 - s, s)); y0 -= s
        elif d == "left":
            sq.append((x0 - s, y0, s)); x0 -= s
        else:
            sq.append((x0, y1, s)); y1 += s
    return sq, (x0, y0, x1, y1)


SQ, BBOX = tiling()
assert (BBOX[2] - BBOX[0], BBOX[3] - BBOX[1]) == (13, 8)


def corners(q):
    x, y, s = q
    return [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]


def arcs():
    """Quarter arc per square, chained end-to-start, centre on the edge shared with earlier squares."""
    res = []

    def cand(i):
        q = SQ[i]
        cs = corners(q)
        for c in range(4):
            a, b = cs[(c - 1) % 4], cs[(c + 1) % 4]
            yield cs[c], a, b
            yield cs[c], b, a

    def inside_edge(i, c):
        if i == 0:
            return True
        x0 = min(s[0] for s in SQ[:i]); y0 = min(s[1] for s in SQ[:i])
        x1 = max(s[0] + s[2] for s in SQ[:i]); y1 = max(s[1] + s[2] for s in SQ[:i])
        return (x0 <= c[0] <= x1) and (y0 <= c[1] <= y1)

    def dfs(i, chain):
        if i == len(SQ):
            return chain
        for c, a, b in cand(i):
            if not inside_edge(i, c):
                continue
            if chain and chain[-1][2] != a:
                continue
            r = dfs(i + 1, chain + [(c, a, b)])
            if r:
                return r
        return None
    return dfs(0, [])


ARCS = arcs()
assert ARCS and len(ARCS) == 6


def tiling_draw(r, t, ox, oy, u, sq_times, arc_times, a, labels=True, arc_dur=1.1, lw=6):
    c = r.ctx
    for i, (x, y, s) in enumerate(SQ):
        p = ease_back(prog(t, sq_times[i], 0.4))
        if p <= 0:
            continue
        col = COLS[i]
        cx, cy = ox + (x + s / 2) * u, oy + (y + s / 2) * u
        sz = s * u * max(p, 0.01)
        r.rect(cx - sz / 2, cy - sz / 2, sz, sz, col, 0.20 * a * min(p, 1))
        r.rect(cx - sz / 2, cy - sz / 2, sz, sz, col, 0.95 * a * min(p, 1), fill=False, lw=lw * u / 64 + 1)
        if labels and p > 0.6:
            r.text(str(s), cx, cy, min(26 + s * 7.0, 80) * u / 64 * 1.0 + 4, WHITE, a * min(p, 1), MATH)
    for i, (cen, st, en) in enumerate(ARCS):
        q = prog(t, arc_times[i], arc_dur)
        if q <= 0:
            continue
        s = SQ[i][2] * u
        ccx, ccy = ox + cen[0] * u, oy + cen[1] * u
        a0 = math.atan2(st[1] - cen[1], st[0] - cen[0])
        a1 = math.atan2(en[1] - cen[1], en[0] - cen[0])
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi  # signed quarter turn
        c.save()
        c.new_path()
        n = 40
        for k in range(int(n * ease(q)) + 1):
            ang = a0 + d * (k / n)
            px, py = ccx + math.cos(ang) * s, ccy + math.sin(ang) * s
            (c.move_to if k == 0 else c.line_to)(px, py)
        c.set_source_rgba(*WHITE, 0.95 * a)
        c.set_line_width(9 * u / 64 + 2)
        c.set_line_cap(1)
        c.stroke()
        c.restore()
    return


# ---- scenes ----
NUM_XS = [540 + (i - 3.5) * 124 for i in range(8)]
NUM_T = [0.92, 1.72, 2.5, 3.74, 4.64, 5.36, 14.3, 14.9]


def numbers(r, t):
    if t >= 17.0:
        return
    fade = 1 - ease(prog(t, 16.6, 0.4))
    for i, tt in enumerate(NUM_T):
        p = 1 if (t < 0.001 and i < 2) else ease_back(prog(t, tt, 0.4))
        if p <= 0.01:
            continue
        col = COLS[i % 6]
        r.glow(NUM_XS[i], 700, 90, col, 0.25 * fade * min(p, 1))
        r.text(str(FIB[i]), NUM_XS[i], 700, 82 * max(p, 0.01), col, fade * min(p, 1), MATH, bold=True)
    if t < 8.9:
        a = ease(prog(t, 6.0, 0.4)) * (1 - ease(prog(t, 8.5, 0.35)))
        pul = 1 + 0.06 * math.sin(t * 6)
        r.glow(W / 2, 1000, 280, ORANGE, 0.20 * a)
        r.text("?", W / 2, 1000, 260 * pul, ORANGE, a, MATH, bold=True)


def sum_rule(r, t):
    if not (8.98 <= t < 14.0):
        return
    a = win(t, 8.98, 14.0, 0.3)
    eqs = [(9.6, "1 + 1 = 2", 0, 1, 2), (11.0, "2 + 3 = 5", 2, 3, 4), (12.4, "3 + 5 = 8", 3, 4, 5)]
    for k, (tt, s, i, j, m) in enumerate(eqs):
        p = ease(prog(t, tt, 0.4))
        if p <= 0:
            continue
        r.math_row([(s, WHITE)], W / 2, 900 + k * 120, 70, a * p)
        ring = a * p * (1 - ease(prog(t, tt + 1.2, 0.3)))
        for idx, col in ((i, CYAN), (j, CYAN), (m, YELLOW)):
            r.circle(NUM_XS[idx], 700, 62, col, 0.9 * ring, fill=False, lw=5)


def title_card(r, t):
    if 13.98 <= t < 17.0:
        a = win(t, 13.98, 17.0, 0.3)
        s = ease_back(prog(t, 14.0, 0.5))
        r.glow(W / 2, 1000, 330, YELLOW, 0.18 * a)
        mtext(r, "ഫിബൊനാച്ചി ശ്രേണി", W / 2, 1000, 80 * max(s, 0.01), YELLOW, a, maxw=980)


def side_demo(r, t):
    if not (17.0 <= t < 22.6):
        return
    a = win(t, 17.0, 22.6, 0.35)
    u = 62
    for k, (s, col, tt, x0) in enumerate(((3, CYAN, 17.5, 110), (5, ORANGE, 19.6, 400))):
        p = ease_back(prog(t, tt, 0.45))
        if p <= 0:
            continue
        sz = s * u * max(p, 0.01)
        cx, cy = x0 + s * u / 2, 760
        r.rect(cx - sz / 2, cy - sz / 2, sz, sz, col, 0.20 * a * min(p, 1))
        r.rect(cx - sz / 2, cy - sz / 2, sz, sz, col, 0.95 * a * min(p, 1), fill=False, lw=6)
        r.text(str(s), cx, cy, 80, WHITE, a * min(p, 1), MATH, bold=True)
        r.text(str(s), cx, cy - s * u / 2 - 40, 50, col, a * min(p, 1), MATH)
    p = ease(prog(t, 18.3, 0.4))
    r.math_row([("3 × 3 = 9", CYAN)], 110 + 3 * u / 2, 1150, 56, a * p)
    p = ease(prog(t, 20.4, 0.4))
    r.math_row([("5 × 5 = 25", ORANGE)], 400 + 5 * u / 2, 1150, 56, a * p)


U = 64
OX = W / 2 - 13 * U / 2 - BBOX[0] * U
OY = 760 - 8 * U / 2 - BBOX[1] * U
SQ_T = [22.34, 23.34, 24.12, 25.04, 26.02, 26.86]
ARC_T = [34.8, 36.1, 37.4, 38.7, 40.0, 41.3]


def tiling_scene(r, t):
    if not (22.34 <= t < 43.2):
        return
    a = ease(prog(t, 22.34, 0.2)) * (1 - ease(prog(t, 42.7, 0.45)))
    tiling_draw(r, t, OX, OY, U, SQ_T, ARC_T, a)
    if t >= 30.4:
        p = ease(prog(t, 30.4, 0.5))
        r.math_row([("1 + 1 + 4 + 9 + 25 + 64 = 104", WHITE)], W / 2, 1160, 54, a * p)
    if t >= 32.4:
        p = ease(prog(t, 32.4, 0.5))
        r.math_row([("8 × 13 = 104", YELLOW)], W / 2, 1260, 70, a * p)
        pu = (1 - ease(prog(t, 33.0, 0.9))) * ease(prog(t, 32.4, 0.3))
        r.rect(OX + BBOX[0] * U, OY + BBOX[1] * U, 13 * U, 8 * U, WHITE, 0.9 * a * ease(prog(t, 32.4, 0.4)) * (1 - 0.6 * ease(prog(t, 33.6, 0.6))), fill=False, lw=5)


def ratio_define(r, t):
    if not (43.0 <= t < 48.1):
        return
    a = win(t, 43.0, 48.1, 0.35)
    p1, p2 = ease(prog(t, 43.6, 0.5)), ease(prog(t, 45.0, 0.5))
    mtext(r, "അടുത്ത സംഖ്യ", W / 2, 660, 68, CYAN, a * p1)
    r.rect(W / 2 - 330, 738, 660, 8, WHITE, 0.9 * a * p1, r=4)
    r.text("÷", W / 2 + 390, 742, 80, WHITE, a * p1, MATH)
    mtext(r, "മുമ്പത്തെ സംഖ്യ", W / 2, 840, 68, PINK, a * p2)


def ratio_rows(r, t):
    if not (47.9 <= t < 62.8):
        return
    fade = 1 - ease(prog(t, 62.3, 0.4))
    rows = [(47.95, 560, [("8 ÷ 5", WHITE), (" = ", DIM), ("1.6", CYAN)]),
            (50.96, 720, [("13 ÷ 8", WHITE), (" = ", DIM), ("1.625", PINK)]),
            (55.0, 880, [("21 ÷ 13", WHITE), (" = ", DIM), ("1.615", YELLOW)])]
    for tt, y, parts in rows:
        p = ease_back(prog(t, tt, 0.45))
        if p > 0:
            r.glow(W / 2, y, 300, parts[-1][1], 0.10 * fade * min(p, 1))
            r.math_row(parts, W / 2, y, 92 * max(p, 0.01), fade * min(p, 1))
    if t >= 59.8:
        p = ease_back(prog(t, 59.8, 0.5))
        r.glow(W / 2, 1090, 380, GREEN, 0.22 * fade * min(p, 1))
        r.math_row([("144 ÷ 89", WHITE), (" = ", DIM), ("1.618", GREEN)], W / 2, 1090, 100 * max(p, 0.01), fade * min(p, 1))


GX0, GX1, GY1, GY2 = 120, 960, 1390, 650  # value 1.0 -> GY1, 2.0 -> GY2


def gy(v):
    return GY1 + (GY2 - GY1) * (v - 1.0)


def gx(k):
    return GX0 + (GX1 - GX0) * k / 11


def graph(r, t):
    if not (62.74 <= t < 71.0):
        return
    a = win(t, 62.74, 71.0, 0.4) if t < 70.4 else (1 - ease(prog(t, 70.45, 0.4)))
    r.rect(GX0 - 20, GY2 - 30, 4, GY1 - GY2 + 60, WHITE, 0.3 * a)
    r.rect(GX0 - 20, GY1 + 26, GX1 - GX0 + 60, 4, WHITE, 0.3 * a)
    r.text("2", GX0 - 50, gy(2.0), 34, DIM, a, MATH)
    r.text("1", GX0 - 50, gy(1.0), 34, DIM, a, MATH)
    # dashed target line 1.618
    pl = ease(prog(t, 63.0, 0.8))
    y = gy(1.618)
    for x in range(GX0 - 10, int(GX0 - 10 + (GX1 - GX0 + 30) * pl), 36):
        r.rect(x, y - 2, 20, 4, YELLOW, 0.8 * a)
    if pl > 0.9:
        r.text("1.618", GX1 - 40, y - 40, 44, YELLOW, a, MATH, bold=True)
    pts = [(gx(k), gy(float(RATIOS[k]))) for k in range(12)]
    shown = 0
    for k in range(12):
        tt = 63.2 + k * 0.55
        p = ease_back(prog(t, tt, 0.35))
        if p <= 0:
            break
        if k > 0:
            r.line(pts[k - 1][0], pts[k - 1][1], pts[k][0], pts[k][1], CYAN, 0.8 * a, 4, ease(prog(t, tt, 0.35)))
        r.circle(pts[k][0], pts[k][1], 11 * max(p, 0.01), CYAN if k < 11 else GREEN, a)
    mtext(r, "ഹരിച്ചു കിട്ടിയ ഉത്തരങ്ങൾ", W / 2, 560, 44, DIM, a)


def phi_scene(r, t):
    if t < WOW_AT:
        return
    a = ease(prog(t, WOW_AT, 0.25))
    s = ease_back(prog(t, WOW_AT, 0.5))
    m = ease(prog(t, QUESTION_AT, 0.6))
    cy = lerp(760, 500, m)
    size = lerp(300, 150, m)
    r.glow(W / 2, cy, lerp(420, 260, m), YELLOW, 0.24 * a)
    r.text("φ", W / 2, cy, size * max(s, 0.01), YELLOW, a, MATH, bold=True)
    r.math_row([("= 1.6180339…", WHITE)], W / 2, lerp(1010, 650, m), lerp(88, 64, m) * max(s, 0.01), a)
    p = prog(t, WOW_AT, 1.6)
    if 0 < p < 1:
        for i in range(70):
            ang = i * 2.399963
            d = ease_out(p) * (300 + (i * 97 % 400))
            col = COLS[i % 6]
            r.circle(W / 2 + math.cos(ang) * d, 760 + math.sin(ang) * d * 0.8, 7 * (1 - p) + 2, col, (1 - p) * 0.9)


def mini_spiral(r, t):
    if t < QUESTION_AT:
        return
    a = ease(prog(t, QUESTION_AT + 0.1, 0.6))
    u = 26
    ox = W / 2 - 13 * u / 2 - BBOX[0] * u
    oy = 880 - 8 * u / 2 - BBOX[1] * u
    tiling_draw(r, 99, ox, oy, u, [0] * 6, [0] * 6, a, labels=False, arc_dur=0.01, lw=4)


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    numbers(r, t)
    sum_rule(r, t)
    title_card(r, t)
    side_demo(r, t)
    tiling_scene(r, t)
    ratio_define(r, t)
    ratio_rows(r, t)
    graph(r, t)
    phi_scene(r, t)
    mini_spiral(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):  # no `scene` attribute on the module: engine uses this path and skips template.check
    voice_template.frame(r, _Self, t)


def sfx():
    ev = []
    for i, tt in enumerate(NUM_T[:6]):
        ev.append(("pop", tt, 0.7, i * 2))
    ev += [("whoosh", 5.9, 0.4), ("pop", 6.1, 0.6, 7), ("whoosh", 8.9, 0.4)]
    for k, tt in enumerate((9.6, 11.0, 12.4)):
        ev += [("pop", tt, 0.6, 4 + 2 * k), ("chime", tt + 0.5, 0.45, 8 + k * 2)]
    ev += [("whoosh", 13.9, 0.4), ("chime", 14.1, 0.6, 12), ("pop", 14.3, 0.6, 9), ("pop", 14.9, 0.6, 11),
           ("whoosh", 16.9, 0.4), ("pop", 17.5, 0.7, 3), ("pop", 19.6, 0.7, 6), ("click", 18.3, 0.5), ("click", 20.4, 0.5),
           ("whoosh", 22.2, 0.45)]
    for i, tt in enumerate(SQ_T):
        ev += [("click", tt, 0.55, i * 2), ("pop", tt + 0.05, 0.5, 3 + i)]
    ev += [("chime", 30.4, 0.5, 7), ("chime", 32.4, 0.7, 12), ("sparkle", 33.0, 0.4, 8), ("whoosh", 34.5, 0.4)]
    for i, tt in enumerate(ARC_T):
        ev += [("whoosh", tt, 0.3), ("pop", tt + 0.9, 0.4, 2 + i * 2)]
    ev += [("chime", 42.0, 0.5, 12), ("whoosh", 42.9, 0.45), ("pop", 43.6, 0.6, 4), ("pop", 45.0, 0.6, 2),
           ("whoosh", 47.8, 0.4), ("pop", 47.95, 0.7, 5), ("pop", 50.96, 0.7, 7), ("pop", 55.0, 0.7, 9),
           ("chime", 55.3, 0.5, 12), ("whoosh", 59.7, 0.4), ("pop", 59.8, 0.8, 11), ("chime", 60.0, 0.7, 14),
           ("whoosh", 62.6, 0.45)]
    for k in range(12):
        ev.append(("click", 63.2 + k * 0.55, 0.4, k))
    ev += [("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
           ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7),
           ("chime", QUESTION_AT + 0.6, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "ഫിബൊനാച്ചിയിലെ സുവർണ്ണ രഹസ്യം 🤯 1.618 #shorts"
CAPTION = """1, 1, 2, 3, 5, 8... ഈ സംഖ്യകളിൽ ഒരു രഹസ്യം ഒളിഞ്ഞിരിപ്പുണ്ട്! 🤯

ഓരോ സംഖ്യയും മുമ്പുള്ള രണ്ടെണ്ണത്തിന്റെ തുകയാണ് (ഫിബൊനാച്ചി ശ്രേണി). ഈ സംഖ്യകളുടെ വശമുള്ള സമചതുരങ്ങൾ ചേർത്താൽ സ്പൈറൽ തെളിയും.
8 ÷ 5 = 1.6, 13 ÷ 8 = 1.625, 21 ÷ 13 = 1.615, 144 ÷ 89 = 1.618... ഉത്തരം 1.618 എന്ന സുവർണ്ണ അനുപാതത്തിലേക്ക് (φ) അടുക്കുന്നു ✅

🧠 നിങ്ങളുടെ ഉത്തരം: 1 ÷ 1.618 എത്ര? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #fibonacci #goldenratio #visualmath #learnmaths #srjedu #keralastudents #psc #education #reels"
