"""Science short: Venus spins once in ~243 Earth days (retrograde) but orbits the Sun in ~225 Earth days,
so one Venus rotation (sidereal day) is longer than its year. Venus spins backwards: Sun rises in the west.
Mercury year = 88 Earth days (question for comments, answer not shown)."""
import math
from maths.engine import WHITE, DIM, YELLOW, CYAN, ORANGE, PINK, GREEN, prog, ease, ease_out, ease_back, W
DURATION, Q_AT = 26.0, 19.0
BPM, ROOT, SEED = 104, 50, 7
SCALE = [0, 3, 5, 7, 10, 12, 15]
CHORDS, MINOR = [0, 8, 5, 7], [True, False, False, False]
SFX = [(0.1, "boom", 0.25), (3.0, "whoosh", 0.2), (6.4, "pop", 0.3), (8.6, "pop", 0.3), (11.0, "whoosh", 0.2),
       (11.2, "riser", 0.25), (13.9, "boom", 0.3), (14.0, "chime", 0.3), (19.0, "whoosh", 0.2)]
YT_TITLE = "ശുക്രനിൽ ഒരു ദിവസം ഒരു വർഷത്തേക്കാൾ നീളം! 🤯 #shorts"
CAPTION_IG = ("ശുക്രനിൽ ഒരു ദിവസം, ഒരു വർഷത്തേക്കാൾ നീളം! 🤯 ഒരു തവണ കറങ്ങാൻ 243 ദിവസം, സൂര്യനെ ചുറ്റാൻ 225 ദിവസം. പോരാത്തതിന് സൂര്യൻ ഉദിക്കുന്നത് പടിഞ്ഞാറും! 🌅\n"
              "ബുധനിൽ ഒരു വർഷം എത്ര ഭൂമി ദിവസമാണ്? കമന്റ് ചെയ്യൂ 👇 ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ ➕\n"
              "ഈ കണക്ക് അറിയില്ലെന്ന് പറഞ്ഞ ആ രണ്ടു കൂട്ടുകാരെ ടാഗ് ചെയ്ത് വെല്ലുവിളിക്കൂ! 😄\n\n#science #venus #space #facts #srjedu #reels")
CAPTION_FB = ("ഇത് വിശ്വസിക്കുമോ? ശുക്രൻ ഒരു തവണ സ്വയം കറങ്ങാൻ 243 ദിവസമെടുക്കും, എന്നാൽ സൂര്യനെ ഒരു തവണ ചുറ്റാൻ വെറും 225 ദിവസം. അതായത് അവിടെ ഒരു ദിവസം ഒരു വർഷത്തേക്കാൾ നീളം! 🌍🔥 കൂടാതെ ശുക്രൻ പിന്നോട്ടാണ് കറങ്ങുന്നത്, അതുകൊണ്ട് സൂര്യൻ പടിഞ്ഞാറ് ഉദിക്കും.\n"
              "ചോദ്യം: ബുധനിൽ ഒരു വർഷം എത്ര ഭൂമി ദിവസം? നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ 👇 ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ ✅\n"
              "ശുക്രനെ ഭൂമിയുടെ ഇരട്ട എന്ന് വിളിച്ചവരോട് ഈ വീഡിയോ ഷെയർ ചെയ്യൂ, 2 കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ!\n\n#Science #Venus #SpaceFacts #SRJEduApp")


def draw(r, t, mtext):
    c = r.ctx
    cx = W / 2
    # --- scene 1 (0-3.2): hook
    if t < 3.4:
        a = ease(prog(t, 0, 0.3)) * (1 - prog(t, 3.0, 0.4))
        k = ease_back(prog(t, 0, 0.5))
        mtext(r, "ശുക്രനിൽ ഒരു ദിവസം", cx, 700, 78 * (0.7 + 0.3 * k), YELLOW, a, 1000)
        mtext(r, "ഒരു വർഷത്തേക്കാൾ നീളം!", cx, 880, 74 * (0.7 + 0.3 * k), WHITE, a, 1000)
        r.glow(cx, 1300, 300, ORANGE, 0.5 * a)
        r.circle(cx, 1300, 150, (0.95, 0.7, 0.3), a)
        mtext(r, "🤯", cx, 1300, 10, WHITE, 0)
        return
    # --- scene 2 (3.4-8): sun + Venus orbit
    sx, sy = cx, 760
    if t < 8.6:
        a = ease(prog(t, 3.4, 0.4)) * (1 - prog(t, 8.2, 0.4))
        r.glow(sx, sy, 150, YELLOW, 0.6 * a); r.circle(sx, sy, 48, YELLOW, a)
        r.circle(sx, sy, 330, DIM, 0.35 * a, fill=False, lw=3)
        ang = -math.pi / 2 + (t - 3.4) / 4.6 * 2 * math.pi * 1.0
        px, py = sx + 330 * math.cos(ang), sy + 330 * math.sin(ang)
        r.circle(px, py, 34, (0.95, 0.7, 0.3), a)
        mtext(r, "ശുക്രൻ സൂര്യനെ ചുറ്റാൻ", cx, 1280, 62, WHITE, a, 960)
        n = int(225 * min(1, (t - 3.4) / 4.6))
        r.text(f"{n}", cx, 1500, 170, CYAN, a, engine_sans(), bold=True)
        mtext(r, "ഭൂമി ദിവസം", cx, 1650, 56, DIM, a)
        return
    # --- scene 3 (8.6-13.4): spin
    if t < 13.8:
        a = ease(prog(t, 8.6, 0.4)) * (1 - prog(t, 13.4, 0.4))
        pcx, pcy = cx, 800
        r.glow(pcx, pcy, 300, ORANGE, 0.4 * a); r.circle(pcx, pcy, 200, (0.95, 0.7, 0.3), a)
        sp = -(t - 8.6) / 4.8 * 2 * math.pi * 1.0  # one full turn (backwards)
        for k in range(4):
            ang = sp + k * math.pi / 2
            r.circle(pcx + 200 * math.cos(ang) * 0.9, pcy + 200 * math.sin(ang) * 0.9, 12, (0.4, 0.2, 0.05), a * (0.5 + 0.5 * math.cos(ang)))
        r.line(pcx - 260, pcy - 260, pcx + 260, pcy - 260, DIM, 0.0, 2)
        mtext(r, "സ്വയം ഒരു തവണ കറങ്ങാൻ", cx, 1280, 62, WHITE, a, 960)
        n = int(243 * min(1, (t - 8.6) / 4.8))
        r.text(f"{n}", cx, 1500, 170, ORANGE, a, engine_sans(), bold=True)
        mtext(r, "ഭൂമി ദിവസം", cx, 1650, 56, DIM, a)
        return
    # --- scene 4 (13.8-19): reveal + backwards
    if t < 19.4:
        a = ease(prog(t, 13.8, 0.3)) * (1 - prog(t, 19.0, 0.4))
        pop = ease_back(prog(t, 13.8, 0.5))
        r.flash(0.4 * (1 - ease_out(prog(t, 13.8, 0.4))))
        r.text("243 > 225", cx, 560, 190 * (0.6 + 0.4 * pop), YELLOW, a, engine_sans(), bold=True)
        mtext(r, "ദിവസം വർഷത്തേക്കാൾ നീളം!", cx, 780, 66, WHITE, a, 960)
        b = ease(prog(t, 15.8, 0.5)) * a
        r.rect(140, 1000, 800, 6, DIM, 0.5 * b, r=3)
        # sun rising in the WEST (left)
        sxp = 220 + (t - 15.8) * 40
        r.glow(220, 1100, 120, YELLOW, 0.5 * b); r.circle(220, 1100, 38, YELLOW, b)
        mtext(r, "ശുക്രൻ പിന്നോട്ട് കറങ്ങുന്നു", cx, 1290, 58, CYAN, b, 960)
        mtext(r, "സൂര്യൻ ഉദിക്കുന്നത് പടിഞ്ഞാറ്!", cx, 1420, 58, WHITE, b, 960)
        mtext(r, "പ", 90, 1180, 36, ORANGE, b); mtext(r, "കി", 990, 1180, 36, DIM, b)
        return
    # --- scene 5: question + CTA
    a = ease(prog(t, Q_AT, 0.5))
    mtext(r, "ബുധനിൽ ഒരു വർഷം", cx, 640, 76, WHITE, a, 960)
    mtext(r, "എത്ര ഭൂമി ദിവസം?", cx, 780, 76, YELLOW, a, 960)
    r.text("?", cx, 1150, 300, ORANGE, a * (0.7 + 0.3 * math.sin(t * 4)), engine_sans(), bold=True)
    b = ease(prog(t, Q_AT + 1.2, 0.5))
    mtext(r, "ഉത്തരം കമന്റ് ചെയ്യൂ", cx, 1460, 56, WHITE, b, 1000)
    mtext(r, "ഉത്തരം അറിയാൻ ഫോളോ ചെയ്യൂ", cx, 1580, 52, CYAN, ease(prog(t, Q_AT + 2.6, 0.5)), 960)
    mtext(r, "ഈ ഉത്തരം അറിയാത്ത 2 പേരെ ടാഗ് ചെയ്യൂ", cx, 1700, 44, DIM, ease(prog(t, Q_AT + 4.2, 0.5)), 960)


def engine_sans():
    from maths.engine import SANS
    return SANS
