"""Extra visuals for the explainer renderer (Doppler effect waves, sonic boom shock cone).
Registers 'dop' and 'boom' visual types, then runs explainer.main().
usage: explainer_d.py spec.json out_silent.mp4 cues.json
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import explainer as E

W, H = E.W, E.H
clamp, ease_out, back, paste, pill = E.clamp, E.ease_out, E.back, E.paste, E.pill
BLUE = (70, 150, 245)
RED = (240, 70, 70)
ORA = (255, 150, 30)
YELL = (255, 225, 60)


def V_dop(fr, v, tl, kind, ent):
    t = tl + ent
    e = ease_out(t / 0.4)
    mode = v.get("mode", "toward")
    cy, c = 900, 380.0
    lx = 960
    if mode == "toward":
        sx = lambda s: 130 + 140 * s
    else:
        sx = lambda s: 640 - 140 * s
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    k = 0
    while k * 0.45 <= t:
        tk = k * 0.45
        r = c * (t - tk)
        if r > 6:
            x0 = sx(tk)
            al = int(255 * e * max(0.0, 1 - r / 1100))
            d.ellipse((x0 - r, cy - r, x0 + r, cy + r), outline=(190, 230, 255, al), width=7)
        k += 1
    fr.alpha_composite(lay)
    paste(fr, E.icon("🚑", 230), sx(t), cy, e)
    paste(fr, E.icon("👂", 190), lx, cy + 330, e)
    col = RED if mode == "toward" else BLUE
    paste(fr, pill(v.get("tag", "HIGH PITCH" if mode == "toward" else "LOW PITCH"), col, size=50), W / 2, 540, back((t - 0.2) / 0.4))


def V_boom(fr, v, tl, kind, ent):
    t = tl + ent
    e = ease_out(t / 0.4)
    cy, c, vs = 900, 300.0, 540.0
    tt = min(t, 1.55)
    sx = lambda s: 90 + vs * s
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    k = 0
    while k * 0.11 <= tt:
        tk = k * 0.11
        r = c * (tt - tk)
        if r > 5:
            x0 = sx(tk)
            d.ellipse((x0 - r, cy - r, x0 + r, cy + r), outline=(190, 230, 255, int(210 * e)), width=5)
        k += 1
    xs = sx(tt)
    if v.get("cone", True) and tt > 0.5:
        a = math.asin(c / vs)
        L = 900
        grow = clamp((t - 0.5) / 0.6)
        for sgn in (-1, 1):
            d.line((xs, cy, xs - L * grow * math.cos(a), cy + sgn * L * grow * math.sin(a)), fill=YELL + (int(255 * e),), width=14)
    fr.alpha_composite(lay)
    paste(fr, E.icon("✈️", 250), xs, cy, e)
    if v.get("tag"):
        paste(fr, pill(v["tag"], ORA, size=50), W / 2, 540, back((t - 0.2) / 0.4))


E.VIS.update({"dop": V_dop, "boom": V_boom})

if __name__ == "__main__":
    E.main()
