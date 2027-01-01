"""Science voice reel (Suraj's Malayalam voice, 43.9 s): blood is never blue; veins look blue (skin absorbs red, blue scatters back).
Comment Q: largest blood vessel (aorta). Scene cuts from silencedetect, +-0.4 s."""
import math, random
from maths import voice_template
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, YELLOW, GREEN, PINK, VIOLET, clamp, prog, ease, ease_out, ease_back, lerp)
from maths.mltext import mtext

TAG = "രക്തത്തിന്റെ നിറം"
DURATION = 44.0
WOW_AT = 17.3
MUSIC_SEED = 8
QUESTION_AT = 37.5
QUESTION = "ഏറ്റവും വലിയ രക്തക്കുഴൽ ഏത്?"
RED = (0.9, 0.1, 0.15)
DRED = (0.55, 0.05, 0.1)
BLUE = (0.25, 0.4, 1.0)
SKIN = (0.85, 0.6, 0.5)

CAPTIONS = [
    ("ഞരമ്പിലെ രക്തം നീലയാണോ?", 0.0, 2.7),
    ("എങ്കിൽ നിങ്ങൾക്കു തെറ്റി!", 3.1, 4.6),
    ("രക്തം എപ്പോഴും ചുവപ്പാണ്", 5.0, 7.4),
    ("കടുംചുവപ്പും തിളക്കമുള്ള ചുവപ്പും, നീലയല്ല", 7.6, 11.3),
    ("പിന്നെ ഞരമ്പ് നീലയായി കാണുന്നത് എന്തുകൊണ്ട്?", 11.5, 16.7),
    ("ഉത്തരം ഇതാ", 17.2, 18.2),
    ("പ്രകാശം ത്വക്കിലൂടെ ഉള്ളിലേക്ക് കടക്കുന്നു", 18.4, 20.6),
    ("ചുവപ്പ് പ്രകാശം ഉള്ളിൽ ആഗിരണം ചെയ്യപ്പെടുന്നു", 21.0, 23.6),
    ("നീല പ്രകാശം തിരികെ കണ്ണിലെത്തുന്നു", 23.9, 26.8),
    ("അതുകൊണ്ട് ഞരമ്പ് നീലയായി തോന്നുന്നു", 27.1, 29.6),
    ("രക്തം പരിശോധനയ്ക്ക് എടുത്താൽ? ചുവപ്പ്!", 29.9, 32.8),
    ("ഇനി ഒരു ചോദ്യം", 33.3, 34.3),
    ("ഏറ്റവും വലിയ രക്തക്കുഴൽ ഏത്?", 34.5, 37.2),
    ("ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ", 38.7, 40.4),
    ("തർക്കിക്കുന്ന 2 കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ", 40.7, 43.5),
]

rnd = random.Random(11)
DROPS = [(rnd.uniform(-1, 1), rnd.uniform(0, 1), rnd.uniform(0.6, 1.4)) for _ in range(14)]


def drop(r, x, y, s, col, a):
    r.glow(x, y, 160 * s, col, 0.3 * a)
    r.circle(x, y + 30 * s, 90 * s, col, a)
    r.circle(x, y - 40 * s, 55 * s, col, a)
    r.circle(x, y - 80 * s, 28 * s, col, a)


def arm(r, cx, cy, a, vein_col, vein_a=1.0):
    r.rect(cx - 420, cy - 150, 840, 300, SKIN, a * 0.95, r=150)
    r.rect(cx - 320, cy - 12, 640, 24, vein_col, a * vein_a, r=12)
    r.rect(cx - 120, cy - 70, 24, 90, vein_col, a * vein_a * 0.8, r=12)
    r.rect(cx + 150, cy + 10, 24, 90, vein_col, a * vein_a * 0.8, r=12)


def visuals(r, t):
    cx = W / 2
    # 0-3: blue blood?
    if t < 3.1:
        a = ease(prog(t, 0, 0.3)) * (1 - ease(prog(t, 2.7, 0.4)))
        drop(r, cx, 650, 2.0, BLUE, a)
        r.text("?", cx, 330, 220 * max(ease_back(prog(t, 0.6, 0.5)), 0.01), ORANGE, a, "Inter", bold=True)
    # 3.1-5: wrong
    if 3.0 <= t < 5.1:
        a = ease(prog(t, 3.1, 0.3)) * (1 - ease(prog(t, 4.7, 0.4)))
        drop(r, cx, 650, 2.0, BLUE, a * (1 - 0.6 * ease(prog(t, 3.4, 0.6))))
        k = ease_out(prog(t, 3.3, 0.4))
        r.line(cx - 260, 450, cx - 260 + 520 * k, 450 + 400 * k, PINK, a, 26)
        r.line(cx + 260, 450, cx + 260 - 520 * k, 450 + 400 * k, PINK, a, 26)
    # 5-11.3: red blood
    if 4.9 <= t < 11.5:
        a = ease(prog(t, 5.0, 0.4)) * (1 - ease(prog(t, 11.1, 0.4)))
        drop(r, cx, 650, 2.0, RED, a)
        if t >= 7.6:
            b = ease(prog(t, 7.6, 0.4))
            drop(r, cx - 260, 1020, 0.9, DRED, a * b)
            drop(r, cx + 260, 1020, 0.9, RED, a * b)
            mtext(r, "ഓക്സിജൻ കുറവ്", cx - 260, 1180, 36, DIM, a * b, maxw=420)
            mtext(r, "ഓക്സിജൻ നിറഞ്ഞത്", cx + 260, 1180, 36, DIM, a * b, maxw=420)
    # 11.5-17.1: arm with blue vein
    if 11.4 <= t < 17.3:
        a = ease(prog(t, 11.5, 0.4)) * (1 - ease(prog(t, 16.9, 0.4)))
        r.glow(cx, 700, 420, BLUE, 0.2 * a)
        arm(r, cx, 700, a, BLUE)
        r.text("?", cx, 380, 200 * max(ease_back(prog(t, 12.0, 0.5)), 0.01), YELLOW, a, "Inter", bold=True)
    # 17.2-18.4
    if 17.1 <= t < 18.5:
        a = ease(prog(t, 17.2, 0.2)) * (1 - ease(prog(t, 18.1, 0.3)))
        r.glow(cx, 700, 400, YELLOW, 0.35 * a)
        r.text("!", cx, 700, 420 * max(ease_back(prog(t, 17.2, 0.4)), 0.01), YELLOW, a, "Inter", bold=True)
    # 18.4-27.0: light physics (skin layer, vein below)
    if 18.3 <= t < 29.7:
        a = ease(prog(t, 18.4, 0.4)) * (1 - ease(prog(t, 29.3, 0.4)))
        r.rect(0, 760, W, 420, SKIN, a * 0.85)
        r.rect(cx - 330, 1000, 660, 50, (0.7, 0.2, 0.3), a)   # vein
        # incoming white light
        if t < 24.0:
            k = ease_out(prog(t, 18.6, 1.4))
            r.line(cx - 220, 330, cx - 220 + 130 * k, 330 + 680 * k, WHITE, a, 12)
            r.circle(cx - 220, 330, 50, YELLOW, a)
        # red absorbed: red rays reach the vein and fade
        if 21.0 <= t < 24.4:
            k = ease_out(prog(t, 21.0, 1.0))
            fade = 1 - ease(prog(t, 22.6, 1.4))
            r.line(cx - 90, 760, cx - 90 + 40 * k, 760 + 240 * k, RED, a * fade, 16)
            mtext(r, "ചുവപ്പ് ആഗിരണം", cx + 200, 880, 40, PINK, a * fade, maxw=500)
        # blue bounces back up to the eye
        if t >= 23.9:
            k = ease_out(prog(t, 23.9, 1.6))
            r.line(cx + 100, 1000, cx + 100 + 120 * k, 1000 - 650 * k, BLUE, a, 16)
            if t >= 25.3:
                r.circle(cx + 230, 330, 60, WHITE, a * ease(prog(t, 25.3, 0.4)))
                r.circle(cx + 230, 330, 26, CYAN, a * ease(prog(t, 25.3, 0.4)))
        if t >= 27.1:
            b = ease(prog(t, 27.1, 0.4))
            r.glow(cx, 1025, 300, BLUE, 0.4 * a * b)
            r.rect(cx - 330, 1000, 660, 50, BLUE, a * b)
            mtext(r, "ഞരമ്പ് നീല!", cx, 1300, 70, CYAN, a * b, maxw=900)
    # 29.9-33: blood sample tube
    if 29.8 <= t < 33.1:
        a = ease(prog(t, 29.9, 0.3)) * (1 - ease(prog(t, 32.7, 0.4)))
        r.rect(cx - 90, 380, 180, 700, (0.8, 0.85, 0.95), a * 0.25, r=80)
        r.rect(cx - 80, 560, 160, 510, RED, a * 0.95, r=70)
        r.glow(cx, 800, 300, RED, 0.3 * a)
        mtext(r, "ചുവപ്പ്!", cx, 1220, 80, RED, a * ease(prog(t, 30.6, 0.4)))
    # 33.3-37.4: which vessel
    if 33.2 <= t < 37.5:
        a = ease(prog(t, 33.3, 0.3)) * (1 - ease(prog(t, 37.1, 0.4)))
        r.glow(cx, 700, 400, PINK, 0.3 * a)
        for i, w in enumerate((150, 100, 60, 34)):
            y = 440 + i * 150
            r.rect(cx - 340, y, 680, w * 0.6, RED, a * (0.95 - 0.12 * i), r=w * 0.3)
        r.text("?", cx, 330, 220 * max(ease_back(prog(t, 34.6, 0.5)), 0.01), YELLOW, a, "Inter", bold=True)
    # 37.5+: end card background
    if t >= 37.4:
        a = ease(prog(t, 37.5, 0.4))
        drop(r, cx, 600, 1.5, RED, a * 0.9)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    return [("pop", 0.2, 0.5, 0), ("whoosh", 3.1, 0.35), ("boom", 3.35, 0.4), ("whoosh", 5.0, 0.35), ("pop", 7.7, 0.5, 5),
            ("whoosh", 11.5, 0.35), ("pop", 12.0, 0.5, 7), ("riser", WOW_AT - 0.1, 0.6), ("sparkle", WOW_AT + 0.05, 0.5, 12),
            ("whoosh", 18.4, 0.35), ("click", 21.0, 0.4), ("chime", 24.0, 0.5, 7), ("pop", 27.2, 0.5, 9),
            ("whoosh", 29.9, 0.35), ("whoosh", 33.3, 0.35), ("pop", 34.6, 0.5, 7), ("pop", QUESTION_AT + 0.05, 0.5, 7),
            ("chime", 40.8, 0.5, 12)]


YT_TITLE = "ഞരമ്പിലെ രക്തം നീലയല്ല! പിന്നെ ഞരമ്പ് നീലയായി കാണുന്നത് എന്തുകൊണ്ട്? 🩸 #shorts"
CAPTION_FB = ("ഞരമ്പിലെ രക്തം നീലയല്ല! 🩸 രക്തം എപ്പോഴും ചുവപ്പാണ്. പിന്നെ ഞരമ്പ് നീലയായി കാണുന്നത് എന്തുകൊണ്ട്? ഉത്തരം റീലിൽ! "
              "ശരീരത്തിലെ ഏറ്റവും വലിയ രക്തക്കുഴൽ ഏത്? കമന്റ് ചെയ്യൂ, ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ 👇\n\n#SRJEduApp #Science #Biology")
CAPTION_IG = ("ഞരമ്പിലെ രക്തം നീലയല്ല! 🩸 പിന്നെ ഞരമ്പ് നീലയായി കാണുന്നത് എന്തുകൊണ്ട്? "
              "ശരീരത്തിലെ ഏറ്റവും വലിയ രക്തക്കുഴൽ ഏത്? കമന്റ് ചെയ്യൂ 👇 ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ. #science #biology #srjeduapp")
