"""Topic 33: fold paper 42 times, reach the Moon (Malayalam voice-over, Suraj's voice clone WAV, 2026-12-12).

Facts checked in Python: thickness 0.1 mm doubles per fold. 2^10*0.1mm = 102.4 mm (10.2 cm); 2^20 = 104.86 m;
2^30 = 107.37 km; 2^41 = 219,902.3 km; 2^42 = 439,804.65 km; 2^42 = 4,398,046,511,104; Moon mean distance 384,400 km;
2^50*0.1mm = 112,589,990.7 km (question). Sentence cuts come from silencedetect on the recorded voice.
"""
import math
from maths import voice_template
from maths.mltext import mtext
from maths.engine import (W, WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET,
                          clamp, prog, ease, ease_out, ease_back, lerp)

TITLE = "42 folds to the Moon"
TAG = "മടക്കിന്റെ അത്ഭുതം"
VOICE_END = 56.69
DURATION = 58.7
WOW_AT = 37.05
MUSIC_SEED = 0  # topic 33 mod 3
QUESTION_AT = 48.45
QUESTION = "50 മടക്കിൽ എത്ര ദൂരം?"

CAPTIONS = [
    ("42 തവണ മടക്കിയാൽ ചന്ദ്രനിൽ എത്തുമോ?", 0.0, 3.6),
    ("കടലാസിന്റെ കനം 0.1 മില്ലിമീറ്റർ മാത്രം", 4.3, 7.9),
    ("ഓരോ മടക്കിലും കനം ഇരട്ടി", 8.25, 10.4),
    ("10 തവണ മടക്കിയാൽ ഏകദേശം 10 സെന്റിമീറ്റർ", 10.8, 13.8),
    ("20 തവണ മടക്കിയാൽ 100 മീറ്ററിൽ കൂടുതൽ", 14.2, 17.1),
    ("30 തവണ മടക്കിയാൽ 100 കിലോമീറ്ററിൽ കൂടുതൽ", 17.4, 20.4),
    ("41 തവണ: ഏകദേശം 2.2 ലക്ഷം കിലോമീറ്റർ", 20.9, 25.6),
    ("ചന്ദ്രനിലേക്കുള്ള ദൂരം 384,400 കിലോമീറ്റർ", 26.2, 30.6),
    ("ഒരു മടക്ക് കൂടി: ഏകദേശം 4.4 ലക്ഷം കിലോമീറ്റർ", 31.05, 36.5),
    ("42-ാം മടക്കിൽ കടലാസ് ചന്ദ്രനെ കടക്കും!", 37.0, 40.7),
    ("ഇരട്ടിക്കലിന്റെ ശക്തി!", 41.1, 43.5),
    ("മടക്കാൻ കഴിയില്ല, പക്ഷേ കണക്ക് സത്യം", 44.0, 48.0),
    ("50 മടക്കിൽ എത്ര ദൂരം? കമന്റ് ചെയ്യൂ", 48.45, 52.0),
    ("ലൈക്ക് ചെയ്യൂ, ഷെയർ ചെയ്യൂ, ഫോളോ ചെയ്യൂ", 52.3, 58.3),
]

BX0, BXM, BX1, BY = 90, 760, 990, 1090  # Earth, Moon, end of track; km scale
KM = (BXM - BX0) / 384400.0
ROW_T = [10.9, 14.3, 17.5, 20.95]
ROW_Y = [470, 580, 690, 800]
ROWS = [
    ([("2", WHITE), ("10", CYAN, "sup"), (" × 0.1 mm ≈ ", DIM), ("10 cm", GREEN)]),
    ([("2", WHITE), ("20", CYAN, "sup"), (" × 0.1 mm ≈ ", DIM), ("105 m", GREEN)]),
    ([("2", WHITE), ("30", CYAN, "sup"), (" × 0.1 mm ≈ ", DIM), ("107 km", GREEN)]),
    ([("2", WHITE), ("41", CYAN, "sup"), (" × 0.1 mm ≈ ", DIM), ("219,902 km", GREEN)]),
]


def win(t, a, b, f=0.25):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def hook(r, t):
    if t >= 10.8:
        return
    a1 = 1 if t < 0.001 else 1
    fade = 1 - ease(prog(t, 4.0, 0.35))
    if fade > 0:  # 0-4.3: 42 -> moon
        pop = 1 if t < 0.001 else ease_back(prog(t, 0.2, 0.4))
        r.glow(W / 2, 560, 360, ORANGE, 0.26 * fade * pop)
        r.math_row([("42", ORANGE)], W / 2, 560, 250 * max(pop, 0.01), fade * pop)
        r.line(W / 2, 700, W / 2, 900, WHITE, 0.6 * fade * pop, 5, 1)
        r.line(W / 2 - 28, 868, W / 2, 900, WHITE, 0.6 * fade * pop, 5, 1)
        r.line(W / 2 + 28, 868, W / 2, 900, WHITE, 0.6 * fade * pop, 5, 1)
        m = 1 if t < 0.001 else ease_back(prog(t, 1.4, 0.4))
        r.glow(W / 2, 1080, 220, WHITE, 0.14 * fade * m)
        r.circle(W / 2, 1080, 130 * max(m, 0.01), (0.86, 0.86, 0.82), fade * m)
        for cx, cy, rr in ((-45, -30, 26), (40, 20, 34), (-20, 60, 18), (55, -55, 14)):
            r.circle(W / 2 + cx * m, 1080 + cy * m, rr * max(m, 0.01), (0.62, 0.62, 0.58), fade * m)
    # 4.3-10.8: paper thickness doubling
    if 4.3 <= t < 10.8:
        a = win(t, 4.3, 10.8, 0.3)
        k = int(clamp((t - 8.3) / 0.7, 0, 3.99)) if t >= 8.3 else 0
        th = 8 * 2 ** (k if t >= 8.3 else 0)
        if t >= 8.3:
            th = lerp(8 * 2 ** k, 8 * 2 ** min(k + 1, 3), ease(clamp((t - 8.3 - k * 0.7) / 0.35, 0, 1)) if k < 3 else 0)
        r.rect(W / 2 - 330, 800 - th, 660, th, WHITE, 0.95 * a, r=2)
        r.math_row([("0.1 mm", CYAN)], W / 2, 640, 96, ease(prog(t, 4.6, 0.4)) * a)
        for i in range(3):
            p = ease_back(prog(t, 8.5 + i * 0.7, 0.35))
            if p > 0:
                r.math_row([("×2", YELLOW)], W / 2 - 330 + 220 * i + 110, 960, 90 * max(p, 0.01), a * min(1, p))


def rows(r, t):
    if t < 10.9 or t >= 48.45:
        return
    fade = 1 - ease(prog(t, 48.0, 0.4))
    for parts, t0, y in zip(ROWS, ROW_T, ROW_Y):
        p = ease(prog(t, t0, 0.45))
        if p > 0:
            r.glow(W / 2, y, 240, GREEN, 0.07 * p * fade)
            r.math_row(parts, W / 2, y + (1 - p) * 20, 60, p * fade)


def track(r, t):
    if not (20.9 <= t < 48.4):
        return
    a = ease(prog(t, 20.9, 0.4)) * (1 - ease(prog(t, 48.0, 0.4)))
    r.rect(BX0, BY - 7, BX1 - BX0, 14, WHITE, 0.12 * a, r=7)
    d = 219902.3 * ease(prog(t, 21.0, 3.2))
    if t >= 31.1:
        d = lerp(219902.3, 439804.65, ease(prog(t, 31.1, 3.6)))
    x = BX0 + d * KM
    r.rect(BX0, BY - 7, min(x, BXM) - BX0, 14, GREEN, a, r=7)
    if x > BXM:
        r.rect(BXM, BY - 7, x - BXM, 14, ORANGE, a, r=7)
    r.circle(BX0, BY, 22, (0.2, 0.55, 1.0), a)
    mtext(r, "ഭൂമി", BX0 + 20, BY + 70, 38, DIM, a)
    mm = ease_back(prog(t, 26.2, 0.4))
    r.glow(BXM, BY, 90, WHITE, 0.15 * a * mm)
    r.circle(BXM, BY, 34 * max(mm, 0.01), (0.86, 0.86, 0.82), a * min(1, mm))
    if mm > 0:
        r.math_row([("384,400 km", WHITE)], BXM, BY - 75, 40, a * min(1, mm))
    r.glow(x, BY, 40, YELLOW, 0.5 * a)
    r.circle(x, BY, 12, YELLOW, a)


def wow(r, t):
    if t < WOW_AT or t >= 48.4:
        return
    a = ease(prog(t, WOW_AT, 0.3)) * (1 - ease(prog(t, 48.0, 0.4)))
    s = ease_back(prog(t, WOW_AT, 0.45))
    r.glow(W / 2, 1260, 420, YELLOW, 0.2 * a)
    r.math_row([("439,804 km", ORANGE), (" > ", DIM), ("384,400 km", WHITE)], W / 2, 1260, 66 * max(s, 0.01), a)
    p = prog(t, WOW_AT, 1.5)
    if 0 < p < 1:
        for i in range(60):
            ang = i * 2.399963
            dd = ease_out(p) * (260 + (i * 97 % 360))
            col = [ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET][i % 6]
            r.circle(W / 2 + math.cos(ang) * dd, 1260 + math.sin(ang) * dd * 0.7, 7 * (1 - p) + 2, col, (1 - p) * 0.9)
    if t >= 44.0:
        b = ease(prog(t, 44.0, 0.5)) * (1 - ease(prog(t, 48.0, 0.4)))
        r.math_row([("2", WHITE), ("42", CYAN, "sup"), (" = 4,398,046,511,104", YELLOW)], W / 2, 1370, 50, b)


def end_brand(r, t):
    if t >= VOICE_END:
        a = ease(prog(t, VOICE_END + 0.05, 0.4))
        r.text("SRJ EDU APP", W / 2, 1290, 76, YELLOW, a, "Inter", bold=True)


def visuals(r, t):
    hook(r, t)
    rows(r, t)
    track(r, t)
    wow(r, t)
    end_brand(r, t)


class _Self:
    TAG = TAG; WOW_AT = WOW_AT; QUESTION_AT = QUESTION_AT; QUESTION = QUESTION
    CAPTIONS = CAPTIONS; DURATION = DURATION
    scene = staticmethod(visuals)


def draw(r, t):
    voice_template.frame(r, _Self, t)


def sfx():
    ev = [("pop", 0.2, 0.8, 0), ("pop", 1.4, 0.7, 7), ("whoosh", 4.1, 0.45), ("pop", 4.6, 0.6, 3)]
    for i in range(3):
        ev.append(("pop", 8.5 + i * 0.7, 0.6, 2 + i * 3))
    ev.append(("whoosh", 10.7, 0.45))
    for i, tt in enumerate(ROW_T):
        ev += [("pop", tt, 0.6, 1 + i * 2), ("click", tt + 0.3, 0.5, i * 2)]
    ev += [("chime", 24.0, 0.5, 7), ("pop", 26.2, 0.7, 5), ("whoosh", 31.0, 0.4), ("click", 33.0, 0.5, 4),
           ("riser", WOW_AT, 0.7), ("boom", WOW_AT, 0.8), ("sparkle", WOW_AT + 0.05, 0.55, 12),
           ("chime", WOW_AT + 0.1, 0.7, 12), ("pop", 44.05, 0.6, 5), ("whoosh", 48.0, 0.45),
           ("pop", QUESTION_AT + 0.05, 0.6, 7), ("chime", QUESTION_AT + 0.6, 0.5, 12),
           ("chime", VOICE_END + 0.1, 0.6, 7)]
    return ev


YT_TITLE = "42 തവണ മടക്കിയാൽ ചന്ദ്രനിൽ എത്തുമോ? 🤯 #shorts"
CAPTION = """ഒരു കടലാസ് 42 തവണ മടക്കിയാൽ ചന്ദ്രനിൽ എത്തുമോ? 🌙🤯

കടലാസിന്റെ കനം 0.1 മില്ലിമീറ്റർ. ഓരോ മടക്കിലും കനം ഇരട്ടിയാകും:
10 മടക്ക് ≈ 10 സെന്റിമീറ്റർ, 20 മടക്ക് ≈ 105 മീറ്റർ, 30 മടക്ക് ≈ 107 കിലോമീറ്റർ, 41 മടക്ക് ≈ 2,19,902 കിലോമീറ്റർ.
42-ാം മടക്കിൽ 4,39,804 കിലോമീറ്റർ! ചന്ദ്രനിലേക്കുള്ള ദൂരം 3,84,400 കിലോമീറ്റർ മാത്രം ✅
(ഇത്രയും മടക്കാൻ യഥാർഥത്തിൽ കഴിയില്ല, പക്ഷേ കണക്ക് സത്യമാണ്.)

🧠 നിങ്ങളുടെ ഉത്തരം: 50 മടക്കിൽ എത്ര ദൂരം എത്തും? കമന്റ് ചെയ്യൂ 👇

❤️ ലൈക്ക് ചെയ്യൂ | 📤 ഷെയർ ചെയ്യൂ | 🔔 ഫോളോ ചെയ്യൂ @srj_edu_app"""
HASHTAGS = "#maths #math #mathematics #malayalam #ganitham #mathtricks #visualmath #learnmaths #srjedu #keralastudents #psc #education #reels"
