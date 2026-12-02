"""Topic 5: why the area of a circle is pi r^2 (Malayalam voice-over version, Suraj's voice, 2026-12-02).

Facts checked in Python: circle cut into n wedges (8, 16, 64: wedge angles 45, 22.5, 5.625 degrees); wedges laid
alternately up/down form a near-rectangle of width = half the circumference = pi*r and height r, so area = pi r * r = pi r^2;
r = 7 cm: 22/7 x 7 x 7 = 154 (exact pi gives 153.94); viewer question r = 14 cm: 22/7 x 14 x 14 = 616.
Scene timings: silencedetect on the recorded voice + DP on sentence length (the middle is estimated, +-1.5 s).
"""
import math
from fractions import Fraction as Fr
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET, MATH,
                          clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

assert Fr(22, 7) * 7 * 7 == 154 and Fr(22, 7) * 14 * 14 == 616
assert [360 / n for n in (8, 16, 64)] == [45.0, 22.5, 5.625]

TITLE = "വൃത്തത്തിന്റെ വിസ്തീർണം"
TAG = "വൃത്തത്തിന്റെ വിസ്തീർണം"
VOICE_END = 92.43
DURATION = 95.0
WOW_AT = 53.73
MUSIC_SEED = 2
QUESTION_AT = 74.06
QUESTION = "ആരം 14 ആയാൽ വിസ്തീർണം?"

CAPTIONS = [
    ("ഈ ഫോർമുല എവിടെ നിന്ന് വന്നു?", 0.0, 9.2),
    ("വൃത്തത്തെ 8 കഷണങ്ങളായി മുറിക്കാം", 9.48, 15.8),
    ("കഷണങ്ങൾ മാറി മാറി നിരത്താം", 16.09, 22.9),
    ("16, 64 കഷണങ്ങളായാൽ ഇത് ചതുരമാകുന്നു", 23.05, 33.2),
    ("ചതുരത്തിന്റെ ഉയരം = വൃത്തത്തിന്റെ ആരം", 33.44, 38.96),
    ("നീളം = ചുറ്റളവിന്റെ പകുതി", 39.22, 46.78),
    ("വിസ്തീർണം = നീളം × ഉയരം", 46.95, 53.58),
    ("അങ്ങനെ വൃത്തത്തിന്റെ വിസ്തീർണം!", 53.73, 58.52),
    ("ഉദാഹരണം: ആരം 7 സെ.മീ", 58.84, 66.0),
    ("22/7 × 7 × 7 = 154 ചതുരശ്ര സെ.മീ", 66.2, 73.9),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 74.5, 83.8),
    ("ലൈക്ക്, ഷെയർ, ഫോളോ ചെയ്യൂ", 83.96, 92.4),
]

CX, CY, R = 540.0, 840.0, 240.0
EVEN_Y, ODD_Y = CY + R / 2, CY - R / 2          # row: apex of up-wedges / down-wedges
T_SLICE, T_MOVE0, T_MOVE1 = 9.9, 16.4, 19.6
BG = (0.02, 0.02, 0.03)


def win(t, a, b, f=0.3):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def wedge(r, apex, phi, n, col, alpha, rad=R):
    """Wedge of half-angle pi/n, apex at `apex`, pointing up rotated by phi."""
    c = r.ctx
    al = math.pi / n
    c.save()
    c.translate(*apex); c.rotate(phi)
    c.new_path(); c.move_to(0, 0); c.arc(0, 0, rad, -math.pi / 2 - al, -math.pi / 2 + al); c.close_path()
    c.set_source_rgba(*col, alpha); c.fill_preserve()
    c.set_source_rgba(*BG, min(1, alpha)); c.set_line_width(2 if n < 40 else 0.8); c.stroke()
    c.restore()


def row_x(i, n):
    step = math.pi * R / n
    return CX - (n - 1) * step / 2 + i * step


def row_wedges(r, n, alpha, k=1.0):
    """Alternate up/down wedges (k=0 circle, k=1 row)."""
    for i in range(n):
        col = ORANGE if i % 2 == 0 else CYAN
        phi0 = i * 2 * math.pi / n
        tgt = 0.0 if i % 2 == 0 else math.pi
        d = (tgt - phi0 + math.pi) % (2 * math.pi) - math.pi
        phi = phi0 + d * k
        ax = lerp(CX, row_x(i, n), k)
        ay = lerp(CY, EVEN_Y if i % 2 == 0 else ODD_Y, k)
        wedge(r, (ax, ay), phi, n, col, alpha)


def hook(r, t):
    if t >= 9.7:
        return
    a = 1 - ease(prog(t, 9.2, 0.45))
    pop = 1 if t < 0.001 else ease_back(prog(t, 0.2, 0.45))
    q = 1 if t < 0.001 else ease_back(prog(t, 1.8, 0.4))
    r.glow(W / 2, 700, 400, ORANGE, 0.28 * a * pop)
    r.math_row([("πr", ORANGE), ("2", ORANGE, "sup")], W / 2, 700, 200 * max(pop, 0.01), a * pop)
    r.math_row([("?", WHITE)], W / 2, 930, 160 * max(q, 0.01), a * q)
    if t > 3.5:
        p = ease(prog(t, 3.6, 0.8))
        r.circle(W / 2, 1130, 130 * p, CYAN, a * 0.9, fill=False, lw=8)
        r.line(W / 2, 1130, W / 2 + 130 * p, 1130, YELLOW, a, 6)
        r.math_row([("r", YELLOW)], W / 2 + 65 * p, 1100, 56 * p, a * p)


def circle_and_row(r, t):
    # phase A: circle appears, gets sliced into 8 (9.5-15.8)
    if 9.48 <= t < 23.2:
        a = ease(prog(t, 9.48, 0.5)) * (1 - ease(prog(t, 22.7, 0.5)) * (t >= 22.7))
        k = ease(prog(t, T_MOVE0, T_MOVE1 - T_MOVE0)) if t >= T_MOVE0 else 0.0
        sl = ease(prog(t, T_SLICE, 0.9))
        if t < T_SLICE:
            r.glow(CX, CY, R * 1.5, CYAN, 0.12 * a)
            r.circle(CX, CY, R * ease(prog(t, 9.48, 0.7)), ORANGE, 0.9 * a)
            for tt, ang in ((10.2, 0), (10.6, 45)):  # slicing lines hint
                pass
        else:
            row_wedges(r, 8, a, k)
            if k == 0 and sl < 1:
                pass
        lab = ease(prog(t, 10.6, 0.4)) * a
        mtext(r, "8 കഷണങ്ങൾ", W / 2, 520, 56, YELLOW, lab)
        if T_SLICE - 0.6 <= t < T_SLICE + 0.4:
            for i in range(8):
                ang = math.radians(i * 45 - 90)
                p = ease(prog(t, T_SLICE - 0.6, 0.6))
                r.line(CX, CY, CX + R * math.cos(ang), CY + R * math.sin(ang), WHITE, 0.9 * a, 4, p)
    if t >= 23.05 and t < 59.3:
        # 16 and 64 rows
        a16 = ease(prog(t, 23.05, 0.5)) * (1 - ease(prog(t, 28.0, 0.6)))
        a64 = ease(prog(t, 28.0, 0.6))
        fin = 1 - ease(prog(t, 58.6, 0.5))
        if a16 > 0:
            row_wedges(r, 16, a16 * fin)
            mtext(r, "16 കഷണങ്ങൾ", W / 2, 520, 56, YELLOW, a16 * fin)
        if a64 > 0:
            row_wedges(r, 64, a64 * fin)
            mtext(r, "64 കഷണങ്ങൾ", W / 2, 520, 56, YELLOW, a64 * fin)
        # rectangle outline from 31
        ra = ease(prog(t, 30.8, 0.7)) * fin
        if ra > 0:
            w = math.pi * R
            r.rect(CX - w / 2, CY - R / 2, w, R, GREEN, 0.95 * ra, r=2, fill=False, lw=6)
        # r label (s5)
        la = ease(prog(t, 33.6, 0.5)) * fin
        if la > 0:
            x = CX + math.pi * R / 2 + 45
            p = ease(prog(t, 33.6, 0.5))
            r.line(x, CY - R / 2, x, CY + R / 2, YELLOW, la, 6, p)
            r.math_row([("r", YELLOW)], x + 50, CY, 80 * max(ease_back(prog(t, 34.0, 0.4)), 0.01), la)
        # pi r label (s6)
        pa = ease(prog(t, 39.4, 0.5)) * fin
        if pa > 0:
            y = CY + R / 2 + 50
            w = math.pi * R
            r.line(CX - w / 2, y, CX + w / 2, y, PINK, pa, 6, ease(prog(t, 39.4, 0.7)))
            r.math_row([("πr", PINK)], CX, y + 60, 80 * max(ease_back(prog(t, 40.2, 0.4)), 0.01), pa)
            fa = ease(prog(t, 42.5, 0.5)) * fin * (1 - ease(prog(t, 46.3, 0.5)))
            r.math_row([("½", WHITE), (" × 2πr", WHITE), (" = ", DIM), ("πr", PINK)], W / 2, 1230, 96, fa)
        # area = width x height (s7)
        ma = ease(prog(t, 47.1, 0.5)) * fin
        if ma > 0 and t < 59:
            r.math_row([("πr", PINK), (" × ", DIM), ("r", YELLOW)], W / 2, 1230, 110, ma * (1 - ease(prog(t, 53.4, 0.3))))


def wow(r, t):
    if t < WOW_AT or t >= 59.0:
        return
    a = win(t, WOW_AT, 59.0, 0.4)
    s = ease_back(prog(t, WOW_AT, 0.45))
    r.glow(W / 2, 1230, 420, YELLOW, 0.22 * a)
    r.math_row([("A = ", DIM), ("πr", ORANGE), ("2", ORANGE, "sup")], W / 2, 1230, 130 * max(s, 0.01), a)
    p = prog(t, WOW_AT, 1.6)
    if 0 < p < 1:
        for i in range(70):
            ang = i * 2.399963
            d = ease_out(p) * (300 + (i * 97 % 400))
            col = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET][i % 6]
            r.circle(W / 2 + math.cos(ang) * d, 1230 + math.sin(ang) * d * 0.8, 7 * (1 - p) + 2, col, (1 - p) * 0.9)


def example(r, t):
    if not (58.9 <= t < QUESTION_AT + 0.4):
        return
    a = ease(prog(t, 58.9, 0.5)) * (1 - ease(prog(t, QUESTION_AT - 0.2, 0.5)))
    cx, cy, rad = W / 2, 560, 170
    r.glow(cx, cy, 260, CYAN, 0.14 * a)
    r.circle(cx, cy, rad, CYAN, 0.30 * a)
    r.circle(cx, cy, rad, CYAN, a, fill=False, lw=6)
    r.line(cx, cy, cx + rad, cy, YELLOW, a, 7)
    r.circle(cx, cy, 8, WHITE, a)
    r.math_row([("r = 7", YELLOW)], cx + rad / 2, cy - 38, 54, a)
    y0 = 880
    r.math_row([("A = πr", WHITE), ("2", WHITE, "sup")], W / 2, y0, 84, ease(prog(t, 62.0, 0.4)) * a)
    r.math_row([("= ", DIM), ("22/7", ORANGE), (" × 7 × 7", WHITE)], W / 2, y0 + 130, 84, ease(prog(t, 64.6, 0.4)) * a)
    ra = ease_back(prog(t, 70.4, 0.5))
    r.glow(W / 2, y0 + 270, 300, GREEN, 0.2 * ra * a)
    r.math_row([("= ", DIM), ("154", GREEN)], W / 2, y0 + 270, 120 * max(ra, 0.01), a * min(1, ra))
    mtext(r, "ചതുരശ്ര സെ.മീ", W / 2, y0 + 400, 46, WHITE, a * ease(prog(t, 70.8, 0.4)))


def question_scene(r, t):
    if t < QUESTION_AT:
        return
    a = ease(prog(t, QUESTION_AT, 0.5))
    cx, cy, rad = W / 2, 560, 200
    r.glow(cx, cy, 300, YELLOW, 0.14 * a)
    r.circle(cx, cy, rad, YELLOW, 0.22 * a)
    r.circle(cx, cy, rad, YELLOW, a, fill=False, lw=6)
    r.line(cx, cy, cx + rad, cy, CYAN, a, 7)
    r.circle(cx, cy, 8, WHITE, a)
    r.math_row([("r = 14", CYAN)], cx + rad / 2, cy - 42, 58, a)
    r.math_row([("A = ?", WHITE)], cx, cy + 80, 84, a * ease(prog(t, QUESTION_AT + 0.5, 0.4)))


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    circle_and_row(r, t)
    wow(r, t)
    example(r, t)
    question_scene(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("pop", 1.8, 0.7, 5), ("pop", 3.6, 0.6, 9), ("whoosh", 9.2, 0.5),
          ("pop", 9.6, 0.6, 3), ("click", 10.6, 0.5, 4)]
    for i in range(8):
        ev.append(("click", T_SLICE - 0.5 + 0.08 * i, 0.4, i))
        ev.append(("pop", T_MOVE0 + 0.1 * i, 0.4, i))
    ev += [("whoosh", T_MOVE0, 0.45), ("chime", 20.0, 0.5, 7), ("whoosh", 23.0, 0.45), ("pop", 23.2, 0.6, 5),
           ("whoosh", 27.9, 0.4), ("pop", 28.1, 0.6, 9), ("chime", 31.5, 0.6, 12), ("pop", 33.6, 0.7, 4),
           ("chime", 34.2, 0.5, 9), ("pop", 39.5, 0.7, 6), ("chime", 40.4, 0.5, 11), ("pop", 42.6, 0.6, 3),
           ("chime", 45.0, 0.5, 8), ("pop", 47.2, 0.7, 5), ("chime", 49.5, 0.5, 10), ("whoosh", WOW_AT - 0.3, 0.4),
           ("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
           ("chime", WOW_AT + 0.1, 0.7, 12), ("whoosh", 58.7, 0.45), ("pop", 59.1, 0.6, 2), ("pop", 62.1, 0.6, 5),
           ("pop", 64.7, 0.6, 7), ("chime", 70.5, 0.7, 12), ("sparkle", 70.6, 0.5, 8),
           ("whoosh", QUESTION_AT - 0.1, 0.4), ("pop", QUESTION_AT + 0.05, 0.6, 7), ("pop", QUESTION_AT + 0.6, 0.6, 9),
           ("chime", QUESTION_AT + 1.2, 0.5, 12), ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "വൃത്തത്തിന്റെ വിസ്തീർണം πr² എങ്ങനെ വന്നു? 🤯 #shorts"
CAPTION = """πr² ഈ ഫോർമുല നമ്മൾ കാണാതെ പഠിച്ചു, പക്ഷേ ഇത് എവിടെ നിന്ന് വന്നു? 🤔

വൃത്തത്തെ പിസ്സ പോലെ കഷണങ്ങളാക്കി മാറി മാറി നിരത്തിയാൽ ഒരു ചതുരം കിട്ടും. നീളം = ചുറ്റളവിന്റെ പകുതി = πr, ഉയരം = r. അപ്പോൾ വിസ്തീർണം = πr × r = πr² ✅
ഉദാഹരണം: r = 7 സെ.മീ ആയാൽ 22/7 × 7 × 7 = 154 ചതുരശ്ര സെ.മീ.

🧠 നിങ്ങളുടെ ഊഴം: r = 14 സെ.മീ ആയാൽ വിസ്തീർണം എത്ര? ഉത്തരം കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #circle #geometry #visualmath #learnmaths #srjedu #keralastudents #psc #education #reels"
