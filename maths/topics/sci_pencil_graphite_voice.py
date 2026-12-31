"""Science voice reel (Suraj's Malayalam voice, 53.5 s): pencil lead is graphite (carbon); diamond vs graphite allotropes; fullerene Q.
Scene cuts from silencedetect, +-0.3 s."""
import math, random
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, YELLOW, GREEN, PINK, VIOLET, clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

TAG = "പെൻസിലിലെ രഹസ്യം"
DURATION = 53.4
WOW_AT = 9.76
MUSIC_SEED = 23
QUESTION_AT = 41.6
QUESTION = "ഫുട്ബോൾ ആകൃതിയിലുള്ള കാർബൺ?"

CAPTIONS = [
    ("പെൻസിലിനുള്ളിൽ ഈയമാണോ?", 0.0, 2.6),
    ("അല്ല!", 3.28, 3.75),
    ("അത് ഈയമേ അല്ല", 4.09, 5.15),
    ("പെൻസിലിനുള്ളിൽ ഗ്രാഫൈറ്റ്, അതായത് കാർബൺ", 6.0, 8.95),
    ("ഇനിയാണ് അത്ഭുതം", 9.76, 10.6),
    ("വജ്രവും കാർബൺ തന്നെ!", 11.3, 12.9),
    ("ഒരേ മൂലകം", 13.8, 14.55),
    ("ഒന്ന് ഏറ്റവും കഠിനം", 14.9, 16.75),
    ("മറ്റേത് മൃദുവും", 17.0, 19.1),
    ("എന്തുകൊണ്ട്?", 20.05, 20.65),
    ("വജ്രത്തിൽ ഓരോ ആറ്റവും 4 ആറ്റങ്ങളുമായി ബന്ധം", 21.4, 25.8),
    ("ഗ്രാഫൈറ്റിൽ ആറ്റങ്ങൾ പാളികളായി", 26.7, 30.7),
    ("പാളികൾ എളുപ്പം വഴുതും", 29.05, 30.7),
    ("അതാണ് കടലാസിലെ എഴുത്ത്", 31.5, 33.8),
    ("ഇത്തരം രൂപങ്ങൾ: അലോട്രോപ്പുകൾ", 34.9, 39.05),
    ("ഇനി ഒരു ചോദ്യം", 40.05, 40.7),
    ("ഫുട്ബോൾ ആകൃതിയിലുള്ള കാർബണിന്റെ പേര്?", 41.55, 44.8),
    ("ഉത്തരം കമന്റ് ചെയ്യൂ", 45.7, 46.65),
    ("പെൻസിലിനെ ഈയം എന്ന് വിളിക്കുന്ന 2 കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ", 47.55, 50.8),
    ("ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ", 51.7, 53.3),
]

GR = (0.55, 0.58, 0.65)


def pencil(r, x, y, ang, L, a):
    dx, dy = math.cos(ang), math.sin(ang)
    r.line(x - dx * L / 2, y - dy * L / 2, x + dx * L / 2 * 0.72, y + dy * L / 2 * 0.72, YELLOW, a, lw=64)
    r.line(x + dx * L / 2 * 0.72, y + dy * L / 2 * 0.72, x + dx * L / 2, y + dy * L / 2, GR, a, lw=22)
    r.line(x - dx * L / 2, y - dy * L / 2, x - dx * L / 2 + dx * 60, y - dy * L / 2 + dy * 60, PINK, a, lw=64)


def lattice(r, cx, cy, a, t0, t, col, n=3, s=130):
    pts = [(cx + (i - (n - 1) / 2) * s + (j % 2) * s / 2, cy + (j - (n - 1) / 2) * s * 0.9) for j in range(n) for i in range(n)]
    for k, (x, y) in enumerate(pts):
        for (x2, y2) in pts[k + 1:]:
            if (x - x2) ** 2 + (y - y2) ** 2 < (s * 1.1) ** 2:
                r.line(x, y, x2, y2, col, a * 0.8, lw=7)
    for k, (x, y) in enumerate(pts):
        r.circle(x, y, 26, col, a)


def layers(r, cx, cy, a, t):
    for i in range(4):
        off = 0 if i % 2 == 0 else 0
        slide = math.sin(t * 2.2 + i) * 70 * (i % 2 * 2 - 1) * (1 if i else 0)
        y = cy - 270 + i * 180
        r.line(cx - 330 + slide, y, cx + 330 + slide, y, GR, a, lw=14)
        for k in range(7):
            r.circle(cx - 330 + k * 110 + slide, y, 22, CYAN, a)


def ball(r, cx, cy, rad, a, t):
    r.circle(cx, cy, rad, (0.95, 0.95, 0.95), a * 0.95)
    for k in range(5):
        ang = k * 1.2566 + t * 0.6
        r.circle(cx + math.cos(ang) * rad * 0.55, cy + math.sin(ang) * rad * 0.55, rad * 0.27, (0.1, 0.1, 0.12), a)
    r.circle(cx, cy, rad * 0.27, (0.1, 0.1, 0.12), a)


def visuals(r, t):
    cx = W / 2
    if t < 3.2:  # hook
        a = ease(prog(t, 0, 0.3)) * (1 - ease(prog(t, 2.9, 0.3)))
        r.glow(cx, 650, 420, ORANGE, 0.3 * a)
        pencil(r, cx, 650, -0.5, 620, a)
        r.text("Pb ?", cx, 1000, 200 * max(ease_back(prog(t, 0.4, 0.5)), 0.01), WHITE, a, "Inter", bold=True)
    if 3.2 <= t < 5.9:  # no
        a = ease(prog(t, 3.28, 0.2)) * (1 - ease(prog(t, 5.6, 0.3)))
        r.glow(cx, 650, 420, PINK, 0.3 * a)
        r.text("Pb", cx, 650, 300, DIM, a * 0.8, "Inter", bold=True)
        q = ease_out(prog(t, 3.4, 0.4))
        r.line(cx - 280, 520, cx - 280 + 560 * q, 780, PINK, a, lw=24)
        r.line(cx + 280, 520, cx + 280 - 560 * q, 780, PINK, a, lw=24)
    if 5.9 <= t < 9.7:  # graphite = carbon
        a = ease(prog(t, 6.0, 0.3)) * (1 - ease(prog(t, 9.4, 0.3)))
        r.glow(cx, 620, 400, CYAN, 0.25 * a)
        r.circle(cx, 620, 240, GR, a)
        r.text("C", cx, 620, 320 * max(ease_back(prog(t, 7.9, 0.5)), 0.01), WHITE, a, "Inter", bold=True)
        mtext(r, "ഗ്രാഫൈറ്റ് = കാർബൺ", cx, 1050, 64, YELLOW, a * ease(prog(t, 6.6, 0.4)), maxw=900)
    if 9.7 <= t < 11.2:  # wow
        a = ease(prog(t, 9.76, 0.2)) * (1 - ease(prog(t, 10.9, 0.3)))
        r.glow(cx, 650, 450, VIOLET, 0.45 * a)
        r.text("!", cx, 650, 560 * max(ease_back(prog(t, 9.8, 0.4)), 0.01), YELLOW, a, "Inter", bold=True)
    if 11.2 <= t < 13.7:  # diamond is carbon
        a = ease(prog(t, 11.3, 0.3)) * (1 - ease(prog(t, 13.4, 0.3)))
        r.glow(cx, 600, 400, CYAN, 0.4 * a)
        pts = [(cx, 400), (cx + 230, 560), (cx, 900), (cx - 230, 560)]
        for i in range(4):
            r.line(*pts[i], *pts[(i + 1) % 4], CYAN, a, lw=14)
        r.line(cx - 230, 560, cx + 230, 560, CYAN, a * 0.7, lw=8)
        r.text("C", cx, 640, 220, WHITE, a, "Inter", bold=True)
    if 13.7 <= t < 19.8:  # hard vs soft
        a = ease(prog(t, 13.8, 0.3)) * (1 - ease(prog(t, 19.5, 0.3)))
        r.text("C", cx, 330, 180 * max(ease_back(prog(t, 13.9, 0.4)), 0.01), WHITE, a, "Inter", bold=True)
        if t >= 14.9:
            k = ease(prog(t, 14.9, 0.4))
            lattice(r, cx, 760, a * k, 0, t, CYAN, n=3)
            mtext(r, "വജ്രം: ഏറ്റവും കഠിനം", cx, 1080, 56, CYAN, a * k, maxw=900)
        if t >= 17.0:
            k = ease(prog(t, 17.0, 0.4))
            r.rect(0, 640, W, 640, (0.04, 0.04, 0.08), a * k)
            pencil(r, cx, 820, -0.35, 560, a * k)
            mtext(r, "ഗ്രാഫൈറ്റ്: മൃദുവായത്", cx, 1180, 56, YELLOW, a * k, maxw=900)
    if 19.9 <= t < 21.2:  # why
        a = ease(prog(t, 20.0, 0.2)) * (1 - ease(prog(t, 20.9, 0.3)))
        r.text("?", cx, 650, 480 * (1 + 0.05 * math.sin(t * 8)), ORANGE, a, "Inter", bold=True)
    if 21.3 <= t < 26.4:  # diamond 4 bonds
        a = ease(prog(t, 21.4, 0.3)) * (1 - ease(prog(t, 26.1, 0.3)))
        r.glow(cx, 650, 420, CYAN, 0.3 * a)
        lattice(r, cx, 650, a, 21.4, t, CYAN, n=3, s=170)
        r.text("4", cx, 1100, 200 * max(ease_back(prog(t, 23.0, 0.5)), 0.01), YELLOW, a, "Inter", bold=True)
    if 26.4 <= t < 31.3:  # graphite layers slide
        a = ease(prog(t, 26.7, 0.3)) * (1 - ease(prog(t, 31.0, 0.3)))
        layers(r, cx, 650, a, t)
        mtext(r, "പാളികൾ വഴുതുന്നു", cx, 1150, 56, YELLOW, a * ease(prog(t, 29.0, 0.4)), maxw=900)
    if 31.3 <= t < 34.7:  # writing
        a = ease(prog(t, 31.5, 0.3)) * (1 - ease(prog(t, 34.4, 0.3)))
        p = ease(prog(t, 31.8, 2.2))
        r.rect(140, 500, 800, 520, (0.95, 0.94, 0.88), a, r=24)
        r.line(220, 760, 220 + 640 * p, 760 + 60 * math.sin(p * 9), (0.2, 0.2, 0.25), a, lw=12)
        pencil(r, 220 + 640 * p + 120, 700 + 60 * math.sin(p * 9), -0.6, 380, a)
    if 34.7 <= t < 39.8:  # allotropes
        a = ease(prog(t, 34.9, 0.3)) * (1 - ease(prog(t, 39.5, 0.3)))
        r.glow(cx, 620, 420, VIOLET, 0.3 * a)
        r.circle(cx - 250, 620, 120, GR, a)
        r.circle(cx + 250, 620, 120, CYAN, a)
        r.text("C", cx - 250, 620, 150, WHITE, a, "Inter", bold=True)
        r.text("C", cx + 250, 620, 150, WHITE, a, "Inter", bold=True)
        mtext(r, "അലോട്രോപ്പുകൾ", cx, 1000, 76, YELLOW, a * ease(prog(t, 36.2, 0.4)), maxw=950)
    if 40.0 <= t < 41.5:  # question intro
        a = ease(prog(t, 40.05, 0.2)) * (1 - ease(prog(t, 41.2, 0.3)))
        r.text("?", cx, 650, 420 * max(ease_back(prog(t, 40.1, 0.4)), 0.01), YELLOW, a, "Inter", bold=True)
    if 41.4 <= t < 45.6:  # football carbon (answer hidden)
        a = ease(prog(t, 41.5, 0.3)) * (1 - ease(prog(t, 45.3, 0.3)))
        r.glow(cx, 600, 400, GREEN, 0.3 * a)
        ball(r, cx, 600, 230, a, t)
        r.text("?", cx, 960, 170, YELLOW, a * 0.85, "Inter", bold=True)
    if t >= 45.6:  # comment, tag, follow
        a = ease(prog(t, 45.7, 0.3))
        r.glow(cx, 600, 380, YELLOW, 0.3 * a)
        pencil(r, cx - 140, 520, 0.5, 400, a)
        pencil(r, cx + 140, 520, -0.5, 400, a)
        r.text("2", cx, 840, 220 * max(ease_back(prog(t, 47.6, 0.5)), 0.01), YELLOW, a * (1 if t > 47.5 else 0), "Inter", bold=True)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    return [("pop", 0.3, 0.5, 5), ("whoosh", 3.2, 0.35), ("whoosh", 5.9, 0.35), ("pop", 7.9, 0.5, 7), ("riser", WOW_AT - 0.1, 0.6),
            ("sparkle", WOW_AT + 0.05, 0.5, 12), ("chime", 11.4, 0.5, 9), ("whoosh", 13.7, 0.35), ("whoosh", 17.0, 0.35),
            ("whoosh", 21.3, 0.35), ("pop", 23.0, 0.5, 5), ("whoosh", 26.5, 0.35), ("click", 31.6, 0.4), ("whoosh", 34.7, 0.35),
            ("pop", 36.2, 0.5, 9), ("pop", 40.1, 0.5, 5), ("pop", QUESTION_AT, 0.5, 7), ("chime", 47.6, 0.5, 12)]


YT_TITLE = "പെൻസിലിൽ ഈയമല്ല! വജ്രവും പെൻസിലും ഒന്ന് തന്നെ? ✏️💎 #shorts"
CAPTION_FB = ("പെൻസിലിൽ ഈയമല്ല! ✏️ പെൻസിലിനുള്ളിൽ ഗ്രാഫൈറ്റാണ്, അത് കാർബണാണ്. വജ്രവും അതേ കാർബൺ തന്നെ, പക്ഷേ വജ്രം ഏറ്റവും കഠിനം, ഗ്രാഫൈറ്റ് മൃദുവും. "
              "കാരണം ആറ്റങ്ങളുടെ ക്രമീകരണം വ്യത്യസ്തമാണ്. കാർബണിന്റെ ഫുട്ബോൾ ആകൃതിയിലുള്ള രൂപത്തിന്റെ പേര് കമന്റ് ചെയ്യൂ 👇 "
              "പെൻസിലിനെ ഈയം എന്ന് വിളിക്കുന്ന 2 കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ. ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ.\n\n#science #chemistry #srjeduapp")
CAPTION_IG = ("പെൻസിലിൽ ഈയമല്ല! ✏️ വജ്രവും പെൻസിലിലെ ഗ്രാഫൈറ്റും ഒരേ മൂലകം, പക്ഷേ ഒന്ന് ഏറ്റവും കഠിനം, മറ്റേത് മൃദുവും. "
              "കാർബണിന്റെ ഫുട്ബോൾ ആകൃതിയിലുള്ള രൂപത്തിന്റെ പേര് കമന്റ് ചെയ്യൂ 👇 പെൻസിലിനെ ഈയം എന്ന് വിളിക്കുന്ന 2 കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ. ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ.\n\n#science #chemistry #srjeduapp")
