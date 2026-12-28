"""Science voice reel (Suraj's Malayalam voice, 53.5 s): lightning is hotter than the Sun's surface.
Facts: Sun photosphere ~5,500 C; lightning channel 30,000 C (about 5x); sound ~340 m/s so ~3 s per km, light ~instant:
seconds between flash and thunder / 3 = km. Thunder = sudden expansion of the superheated air.
Scene cuts from silencedetect on the recorded voice; mapped to the script sentences, +-0.5 s."""
import math, random
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, YELLOW, GREEN, PINK, VIOLET, clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

TAG = "മിന്നലും സൂര്യനും"
DURATION = 54.2
WOW_AT = 33.6
MUSIC_SEED = 3
QUESTION_AT = 47.06
QUESTION = "ഇന്ന് എണ്ണി നോക്കൂ, എത്ര കിലോമീറ്റർ?"

CAPTIONS = [
    ("സൂര്യന്റെ ഉപരിതലത്തിൽ എത്ര ചൂടുണ്ട്?", 0.0, 2.9),
    ("ഏകദേശം 5,500 ഡിഗ്രി സെൽഷ്യസ്", 3.3, 6.2),
    ("ഇതിനെക്കാൾ ചൂടുള്ള ഒന്ന് ആകാശത്ത് വരാം", 6.74, 10.0),
    ("എന്താണെന്ന് പറയാമോ? ഉത്തരം അവസാനം", 10.28, 12.7),
    ("അതിനു മുമ്പ് ഒരു ചെറിയ പരീക്ഷണം", 13.24, 14.9),
    ("മിന്നൽ കണ്ടാൽ എണ്ണാൻ തുടങ്ങൂ", 15.42, 17.5),
    ("ഇടി കേൾക്കുമ്പോൾ നിർത്തൂ", 17.93, 19.4),
    ("എണ്ണത്തെ 3 കൊണ്ട് ഹരിക്കൂ", 19.82, 21.6),
    ("കിട്ടുന്നത് ദൂരം, കിലോമീറ്ററിൽ", 22.11, 24.0),
    ("വെളിച്ചം ഏതാണ്ട് തൽക്ഷണം എത്തും", 24.23, 27.9),
    ("ശബ്ദത്തിന് ഒരു കിലോമീറ്ററിന് 3 സെക്കൻഡ്", 28.34, 31.7),
    ("ഇനി ഉത്തരം...", 32.53, 33.4),
    ("മിന്നൽ!", 33.6, 34.5),
    ("മിന്നലിലെ വായു 30,000 ഡിഗ്രി വരെ ചൂടാകും", 35.01, 39.3),
    ("സൂര്യ ഉപരിതലത്തിന്റെ 5 ഇരട്ടിയിലധികം", 39.46, 42.0),
    ("വായു ഒറ്റയടിക്ക് വികസിക്കുന്നതാണ് ഇടിമുഴക്കം", 42.39, 46.9),
    ("എത്ര കിട്ടിയെന്ന് കമന്റ് ചെയ്യൂ", 47.5, 50.0),
    ("ഇതുപോലെ അറിയാൻ ഫോളോ ചെയ്യൂ", 50.45, 53.9),
]

BOLT = [(0, 0), (-40, 120), (30, 130), (-60, 290), (20, 300), (-90, 480)]  # relative zig-zag


def bolt(r, x, y, scale, col, alpha, p=1.0, lw=14):
    pts = [(x + a * scale, y + b * scale) for a, b in BOLT]
    n = len(pts) - 1
    for i in range(n):
        q = clamp(p * n - i)
        if q <= 0:
            break
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        r.line(x0, y0, x1, y1, col, alpha * 0.35, lw * 2.2, q)
        r.line(x0, y0, x1, y1, WHITE, alpha, lw, q)


def thermo(r, x, ytop, h, frac, col, alpha, label, val):
    r.rect(x - 40, ytop, 80, h, DIM, 0.25 * alpha, r=40)
    hh = h * frac
    r.rect(x - 40, ytop + h - hh, 80, hh, col, alpha, r=40)
    r.circle(x, ytop + h + 20, 62, col, alpha)
    mtext(r, label, x, ytop - 70, 44, WHITE, alpha, 400)
    r.text(val, x, ytop + h + 150, 52, col, alpha, "Inter", bold=True)


def visuals(r, t):
    cx = W / 2
    # 0-6.5 sun + 5,500
    if t < 6.8:
        a = ease(prog(t, 0, 0.35)) * (1 - ease(prog(t, 6.4, 0.4)))
        pulse = 1 + 0.04 * math.sin(t * 5)
        r.glow(cx, 640, 520 * pulse, ORANGE, 0.5 * a)
        r.circle(cx, 640, 190 * pulse, YELLOW, a)
        n = int(5500 * ease(prog(t, 3.0, 1.6)))
        if t >= 3.0:
            r.text(f"{n:,}°C", cx, 1050, 130, YELLOW, a * ease(prog(t, 3.0, 0.4)), "Inter", bold=True)
            mtext(r, "സൂര്യന്റെ ഉപരിതലം", cx, 1190, 48, DIM, a * ease(prog(t, 3.0, 0.4)))
    # 6.7-13 mystery
    if 6.5 <= t < 13.4:
        a = ease(prog(t, 6.6, 0.4)) * (1 - ease(prog(t, 13.0, 0.4)))
        r.glow(cx, 640, 380, VIOLET, 0.35 * a)
        r.text(">", cx - 230, 640, 150, YELLOW, a, "Inter", bold=True)
        r.circle(cx + 90, 640, 90, YELLOW, a * 0.8)
        r.text("5,500°C", cx + 90, 840, 60, DIM, a, "Inter", bold=True)
        k = ease_back(prog(t, 8.6, 0.6))
        r.text("?", cx - 40, 1000, 260 * max(k, 0.01), ORANGE, a * (0.75 + 0.25 * math.sin(t * 5)), "Inter", bold=True)
    # 13.2-24 experiment: flash, count, divide
    if 13.2 <= t < 24.6:
        a = ease(prog(t, 13.3, 0.4)) * (1 - ease(prog(t, 24.2, 0.4)))
        # cloud
        for i, dx in enumerate((-220, -90, 60, 200)):
            r.circle(cx + dx, 380 + 14 * math.sin(t * 1.5 + i), 110 - 8 * i % 3 * 6, (0.28, 0.3, 0.38), a * 0.9)
        if 15.4 <= t < 19.4:
            fl = prog(t, 15.4, 0.12)
            bolt(r, cx - 20, 480, 1.3, YELLOW, a * (1 - ease(prog(t, 15.7, 0.8))), p=fl)
            r.flash(0.4 * (1 - ease_out(prog(t, 15.4, 0.5))))
        if t >= 15.4:
            s = min(t, 19.0) - 15.4
            c = int(s / 3.6 * 9 + 0.0) if t < 19.0 else 9
            r.text(f"{min(c, 9)}", cx, 1040, 260, CYAN, a, "Inter", bold=True)
            mtext(r, "സെക്കൻഡ്", cx, 1190, 46, DIM, a)
        if t >= 19.82:
            b = ease(prog(t, 19.82, 0.4)) * a
            r.text("9 ÷ 3 = 3 km", cx, 760, 90, YELLOW, b, "Inter", bold=True)
    # 24.2-32.3 light vs sound
    if 24.2 <= t < 32.6:
        a = ease(prog(t, 24.3, 0.4)) * (1 - ease(prog(t, 32.2, 0.4)))
        y1, y2 = 600, 900
        r.line(120, y1, 960, y1, DIM, 0.4 * a, 4); r.line(120, y2, 960, y2, DIM, 0.4 * a, 4)
        mtext(r, "വെളിച്ചം", 190, y1 - 70, 44, YELLOW, a, 300)
        mtext(r, "ശബ്ദം", 160, y2 - 70, 44, CYAN, a, 300)
        xl = 120 + 840 * ease_out(prog(t, 24.6, 0.35))
        xs = 120 + 840 * clamp((t - 28.4) / 3.2)
        r.glow(xl, y1, 60, YELLOW, 0.6 * a); r.circle(xl, y1, 20, YELLOW, a)
        r.glow(xs, y2, 60, CYAN, 0.5 * a); r.circle(xs, y2, 20, CYAN, a)
        if t >= 28.4:
            r.text("1 km = 3 s", cx, 1150, 90, CYAN, a * ease(prog(t, 28.6, 0.4)), "Inter", bold=True)
    # 32.5-34.8 reveal
    if 32.5 <= t < 35.2:
        a = ease(prog(t, 32.5, 0.2)) * (1 - ease(prog(t, 34.9, 0.3)))
        r.glow(cx, 700, 500, YELLOW, 0.5 * a * (0.5 + 0.5 * math.sin(t * 30) ** 2 if t > WOW_AT else 0.3))
        bolt(r, cx - 20, 280, 1.9, YELLOW, a, p=ease_out(prog(t, WOW_AT - 0.1, 0.25)) if t > 33 else 0.0, lw=20)
    # 35-42 thermometers
    if 34.9 <= t < 42.4:
        a = ease(prog(t, 35.0, 0.4)) * (1 - ease(prog(t, 42.0, 0.4)))
        fs = ease_out(prog(t, 35.3, 1.2))
        fl = ease_out(prog(t, 36.0, 2.8))
        thermo(r, 300, 330, 700, 5500 / 30000 * fs, YELLOW, a, "സൂര്യൻ", "5,500°C")
        thermo(r, 780, 330, 700, 1.0 * fl, PINK, a, "മിന്നൽ", "30,000°C")
        if t >= 39.46:
            b = ease(prog(t, 39.5, 0.4)) * a
            r.text("× 5+", cx, 1290, 100, WHITE, b, "Inter", bold=True)
    # 42.4-47 thunder: expanding rings
    if 42.2 <= t < 47.4:
        a = ease(prog(t, 42.3, 0.3)) * (1 - ease(prog(t, 46.9, 0.4)))
        tt = t - 42.4
        r.glow(cx, 640, 140 + 40 * math.sin(tt * 8), PINK, 0.6 * a)
        r.circle(cx, 640, 30, WHITE, a)
        for k in range(4):
            q = ((tt * 0.45) + k * 0.25) % 1.0
            r.circle(cx, 640, 40 + 420 * q, YELLOW, a * (1 - q) * 0.8, fill=False, lw=8)
        mtext(r, "ഇടിമുഴക്കം!", cx, 1150, 80, YELLOW, a * ease(prog(t, 43.6, 0.4)), 960)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):  # no `scene` attr: engine skips template.check
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.5, 0), ("chime", 3.3, 0.5, 7), ("whoosh", 6.7, 0.35), ("pop", 8.7, 0.5, 5),
          ("whoosh", 13.2, 0.35), ("boom", 15.4, 0.5), ("tick", 17.0, 0.4), ("pop", 19.9, 0.5, 4), ("chime", 22.2, 0.5, 9),
          ("whoosh", 24.4, 0.35), ("click", 28.4, 0.4), ("whoosh", 32.5, 0.35),
          ("riser", WOW_AT, 0.6), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.5, 12),
          ("whoosh", 35.0, 0.35), ("pop", 39.5, 0.5, 9), ("boom", 42.5, 0.7), ("whoosh", QUESTION_AT - 0.1, 0.35),
          ("pop", QUESTION_AT + 0.05, 0.5, 7), ("chime", 50.5, 0.5, 12)]
    return ev


YT_TITLE = "മിന്നലിന് സൂര്യനെക്കാൾ ചൂടോ? 🔥⚡ #shorts"
CAPTION_FB = ("മിന്നലിന് സൂര്യനെക്കാൾ ചൂടുണ്ടോ? 🔥⚡ അടുത്ത ഇടി കേൾക്കുമ്പോൾ മിന്നൽ മുതൽ ഇടി വരെ സെക്കൻഡ് എണ്ണി 3 കൊണ്ട് ഹരിക്കൂ. "
              "നിങ്ങൾക്ക് എത്ര കിലോമീറ്റർ കിട്ടി? കമന്റ് ചെയ്യൂ 👇\n\n#SRJEduApp #Science #Lightning")
CAPTION_IG = CAPTION_FB
