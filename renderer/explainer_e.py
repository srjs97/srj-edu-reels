"""Extra visuals for the explainer renderer (evaporation vs boiling: surface escape, boiling pot).
Same usage as explainer.py; only registers extra visual types, then runs explainer.main().
usage: explainer_e.py spec.json out_silent.mp4 cues.json   (FRAMES=1,5.5 renders PNGs only)
"""
import math, os, sys, random
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import explainer as E

W, H = E.W, E.H
clamp, ease_out, back, paste, pill, txt = E.clamp, E.ease_out, E.back, E.paste, E.pill, E.txt
WAT = (70, 150, 245)
ORA = (255, 150, 30)
VAP = (200, 235, 255)


def vessel(d, cx, cy, w, h, sy, e, rimcol=(235, 240, 255)):
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    d.rounded_rectangle((x0 + 8, sy, x1 - 8, y1 - 8), 22, fill=WAT + (int(200 * e),))
    d.line((x0 + 8, sy, x1 - 8, sy), fill=(255, 255, 255, int(255 * e)), width=6)
    d.rounded_rectangle((x0, y0, x1, y1), 26, outline=rimcol + (int(255 * e),), width=10)


def V_evap(fr, v, tl, kind, ent):
    t = tl + ent
    e = ease_out(t / 0.4)
    cx, cy, w, h = W / 2, 930, 640, 440
    sy = cy - h * 0.25
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    vessel(d, cx, cy, w, h, sy, e)
    rnd = random.Random(7)
    n = 9
    for i in range(n):
        x = cx - w / 2 + 70 + (w - 140) * (i + 0.5) / n
        up = (t * 0.32 + i / n) % 1.0
        al = (1 - up) ** 0.7
        y = sy - 18 - up * 330
        xx = x + 22 * math.sin(t * 2 + i * 1.3) * up
        d.ellipse((xx - 20, y - 20, xx + 20, y + 20), fill=VAP + (int(255 * al * e),), outline=(255, 255, 255, int(220 * al * e)), width=3)
    # water molecules inside, jiggling
    for i in range(18):
        r = random.Random(i + 40)
        x = cx - w / 2 + 50 + r.random() * (w - 100) + 8 * math.sin(t * 3 + i)
        y = sy + 40 + r.random() * (h * 0.55) + 8 * math.cos(t * 3.4 + i)
        d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=(120, 185, 255, int(255 * e)), outline=(255, 255, 255, int(200 * e)), width=3)
    fr.alpha_composite(lay)
    paste(fr, pill("EVAPORATION", WAT, size=46), W / 2, 540, back((t - 0.2) / 0.4))
    if v.get("tag"):
        paste(fr, pill(v["tag"], ORA, size=42), W / 2, 1290, back((t - 0.6) / 0.4))


def V_boil(fr, v, tl, kind, ent):
    t = tl + ent
    e = ease_out(t / 0.4)
    cx, cy, w, h = W / 2, 880, 600, 440
    sy = cy - h * 0.25
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    vessel(d, cx, cy, w, h, sy, e, rimcol=(200, 205, 225))
    for i in range(14):
        r = random.Random(i + 11)
        x = cx - w / 2 + 70 + r.random() * (w - 140)
        up = (t * (0.35 + 0.25 * r.random()) + r.random()) % 1.0
        y = cy + h / 2 - 40 - up * (cy + h / 2 - 40 - sy)
        rad = 12 + 26 * up
        d.ellipse((x - rad, y - rad, x + rad, y + rad), fill=(255, 255, 255, int(110 * e)), outline=(255, 255, 255, int(255 * e)), width=4)
    for i in range(4):
        up = (t * 0.45 + i / 4) % 1.0
        x = cx - 150 + i * 100 + 20 * math.sin(t * 2 + i)
        d.ellipse((x - 26, sy - 40 - up * 230 - 26, x + 26, sy - 40 - up * 230 + 26), fill=VAP + (int(200 * (1 - up) * e),))
    fr.alpha_composite(lay)
    for k in range(3):
        paste(fr, E.glow(80, (255, 140, 40), 120), cx - 170 + k * 170, cy + h / 2 + 50, e)
        paste(fr, E.icon("🔥", 120), cx - 170 + k * 170, cy + h / 2 + 46 - 5 * math.sin(t * 7 + k), 1, e)
    paste(fr, pill("BOILING", (240, 70, 70), size=46), W / 2, 540, back((t - 0.2) / 0.4))
    if v.get("tag"):
        paste(fr, pill(v["tag"], ORA, size=42), W / 2, 1270, back((t - 0.6) / 0.4))


E.VIS.update({"evap": V_evap, "boil": V_boil})

if __name__ == "__main__":
    E.main()
