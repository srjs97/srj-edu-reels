"""Extra visuals for the explainer renderer (luminous vs non-luminous light). Registers 'lum' visual, then runs explainer.main().
usage: explainer_g.py spec.json out_silent.mp4 cues.json
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import explainer as E

W, H = E.W, E.H
clamp, ease_out, back, paste, pill = E.clamp, E.ease_out, E.back, E.paste, E.pill
YELL = (255, 225, 60)
BLUE = (110, 190, 255)
RED = (240, 70, 70)
ORA = (255, 150, 30)


def dots(d, p0, p1, t, col, n=6, r=13, spd=0.55):
    for k in range(n):
        u = (t * spd + k / n) % 1.0
        x = p0[0] + (p1[0] - p0[0]) * u
        y = p0[1] + (p1[1] - p0[1]) * u
        d.ellipse((x - r, y - r, x + r, y + r), fill=col)


def V_lum(fr, v, tl, kind, ent):
    t = tl + ent
    e = ease_out(t / 0.4)
    mode = v.get("mode", "emit")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if mode in ("emit", "none"):
        cx, cy = W / 2, 880
        if mode == "emit":
            for k in range(18):
                a = k * 2 * math.pi / 18 + t * 0.3
                r0 = 250
                r1 = 250 + 90 + 50 * math.sin(t * 4 + k)
                d.line((cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a)),
                       fill=YELL + (int(255 * e),), width=14)
        fr.alpha_composite(lay)
        paste(fr, E.icon(v.get("icon", "☀️"), 380), cx, cy, e)
        if mode == "none":
            lay2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d2 = ImageDraw.Draw(lay2)
            for k in range(10):
                a = k * 2 * math.pi / 10
                d2.line((cx + 250 * math.cos(a), cy + 250 * math.sin(a), cx + 300 * math.cos(a), cy + 300 * math.sin(a)),
                        fill=(150, 150, 170, int(200 * e)), width=8)
            fr.alpha_composite(lay2)
        col = ORA if mode == "emit" else RED
        paste(fr, pill(v.get("tag", "OWN LIGHT"), col, size=54), W / 2, 540, back((t - 0.2) / 0.4))
        return
    # reflect: source -> object -> eye
    src, obj, eye = (230, 700), (820, 830), (300, 1150)
    a2 = clamp((t - 1.0) / 0.5)
    d.line((src[0], src[1], obj[0], obj[1]), fill=YELL + (int(110 * e),), width=10)
    dots(d, src, obj, t, YELL + (int(255 * e),))
    if a2 > 0:
        d.line((obj[0], obj[1], eye[0], eye[1]), fill=BLUE + (int(110 * a2),), width=10)
        dots(d, obj, eye, t, BLUE + (int(255 * a2),))
    fr.alpha_composite(lay)
    paste(fr, E.icon(v.get("src", "☀️"), 250), src[0], src[1], e)
    paste(fr, E.icon(v.get("obj", "🌙"), 280), obj[0], obj[1], back((t - 0.3) / 0.45))
    paste(fr, E.icon("👀", 230), eye[0], eye[1], back((t - 1.0) / 0.45))
    paste(fr, pill("SOURCE", YELL, E.DARK_INK, size=36), src[0], src[1] + 190, e)
    paste(fr, pill(v.get("objlabel", "REFLECTS"), BLUE, E.DARK_INK, size=36), obj[0], obj[1] + 210, e)
    if v.get("tag"):
        paste(fr, pill(v["tag"], ORA, size=48), W / 2, 540, back((t - 0.2) / 0.4))


E.VIS.update({"lum": V_lum})

if __name__ == "__main__":
    E.main()
