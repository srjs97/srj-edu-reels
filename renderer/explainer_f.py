"""Extra visuals for the explainer renderer (friction: crate with push/friction arrows, static vs kinetic bars).
Same usage as explainer.py; only registers extra visual types, then runs explainer.main().
usage: explainer_f.py spec.json out_silent.mp4 cues.json   (FRAMES=1,5.5 renders PNGs only)
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import explainer as E

W, H = E.W, E.H
clamp, ease_out, back, paste, pill, txt = E.clamp, E.ease_out, E.back, E.paste, E.pill, E.txt
PUSH = (60, 200, 120)
FRIC = (240, 70, 70)
STAT = (255, 150, 30)
KIN = (60, 150, 255)


def arrow(fr, x1, y1, x2, y2, c, a=1.0, w=22, head=58):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    E._arrow(ImageDraw.Draw(lay), x1, y1, x2, y2, c + (int(255 * a),), w=w, head=head)
    fr.alpha_composite(lay)


def ground(fr, gy, kind):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((60, gy, W - 60, gy + 46), 16, fill=(120, 90, 60, 255) if kind == "light" else (150, 120, 90, 255))
    for x in range(80, W - 60, 46):
        d.line((x, gy + 6, x + 22, gy + 40), fill=(255, 255, 255, 70), width=4)
    fr.alpha_composite(lay)


def V_crate(fr, v, tl, kind, ent):
    mode, T = v.get("mode", "match"), v.get("T", 4.0)
    u = tl + ent
    gy, bw, bh = 1060, 270, 250
    e = ease_out(u / 0.35)
    bx, p, fct, lab, moving = W / 2, 0.0, 0.0, None, False
    if mode == "rest":
        p, fct = 0.0, 0.0
    elif mode == "match":
        p = ease_out(u / (T * 0.85)) * 0.9
        fct = p
        lab = "STATIC FRICTION"
    elif mode == "peak":
        tp = T * 0.55
        if u < tp:
            p = ease_out(u / tp) * 1.0
            fct = p
        else:
            moving = True
            p = 1.0 - 0.5 * clamp((u - tp) / 0.4)
            fct = 0.55
            bx = W / 2 + 40 * (u - tp) ** 1.5 * 6
        lab = "STATIC FRICTION" if u < tp else "KINETIC FRICTION"
    elif mode == "slide":
        moving = True
        p, fct = 0.5, 0.5
        bx = 250 + (u * 190) % 600
        lab = "KINETIC FRICTION"
    bx = min(bx, W - 200)
    ground(fr, gy, kind)
    paste(fr, E.glow(150, (255, 190, 100), 80), bx, gy - bh / 2, e)
    paste(fr, E.icon("📦", 330), bx, gy - bh / 2 + 25, e)
    if moving:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for k in range(4):
            y = gy - 60 - k * 60
            x0 = bx - bw / 2 - 40 - ((u * 400 + k * 90) % 200)
            d.line((x0, y, x0 - 70, y), fill=(255, 255, 255, 150), width=7)
        fr.alpha_composite(lay)
    if p > 0.02:
        L = 40 + p * 300
        arrow(fr, bx - bw / 2 - L - 10, gy - bh / 2, bx - bw / 2 - 10, gy - bh / 2, PUSH, e)
        paste(fr, pill("YOUR PUSH", PUSH, size=38), bx - bw / 2 - L / 2, gy - bh / 2 - 90, e)
    if fct > 0.02:
        L = 40 + fct * 300
        arrow(fr, bx + bw / 2 + 10, gy - 40, bx + bw / 2 + 10 - L, gy - 40, FRIC, e)
    if lab:
        c = STAT if "STATIC" in lab else KIN
        paste(fr, pill(lab + " ←", FRIC, size=40), W / 2, 560, back((u - 0.3) / 0.4))
    if mode == "match":
        paste(fr, pill("BOX DOES NOT MOVE", E.WHITE, E.DARK_INK, size=40), W / 2, 1210, back((u - 0.8) / 0.4))
    if mode == "peak" and u >= T * 0.55:
        paste(fr, pill("LIMIT CROSSED → MOVES!", (255, 196, 40), E.DARK_INK, size=42), W / 2, 1210, back((u - T * 0.55) / 0.4))
    if mode == "peak" and u < T * 0.55 and p > 0.8:
        paste(fr, pill("MAXIMUM STATIC FRICTION", STAT, size=40), W / 2, 1210, back((u - T * 0.4) / 0.4))
    if mode == "slide":
        paste(fr, pill("EASIER TO KEEP IT MOVING", E.WHITE, E.DARK_INK, size=40), W / 2, 1210, back((u - 0.6) / 0.4))


def V_cmp(fr, v, tl, kind, ent):
    u = tl + ent
    base, mh = 1180, 560
    for i, (nm, hgt, c) in enumerate((("STATIC (MAX)", 1.0, STAT), ("KINETIC", 0.62, KIN))):
        x = W * (0.3 if i == 0 else 0.7)
        g = ease_out((u - 0.3 - 0.5 * i) / 0.9)
        h = mh * hgt * g
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.rounded_rectangle((x - 120, base - h, x + 120, base), 24, fill=c + (255,), outline=(255, 255, 255, 230), width=6)
        fr.alpha_composite(lay)
        paste(fr, pill(nm, c, size=40), x, base + 60, back((u - 0.3 - 0.5 * i) / 0.4))
    paste(fr, pill("KINETIC IS USUALLY LESS", E.WHITE, E.DARK_INK, size=40), W / 2, 520, back((u - 1.6) / 0.4))


E.VIS.update({"crate": V_crate, "cmp": V_cmp})

if __name__ == "__main__":
    E.main()
