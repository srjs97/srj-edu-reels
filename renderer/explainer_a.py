"""Extra visuals for the explainer renderer (cohesion/adhesion: molecule attraction, glass meniscus).
Same usage as explainer.py; only registers extra visual types, then runs explainer.main().
usage: explainer_a.py spec.json out_silent.mp4 cues.json   (FRAMES=1,5.5 renders PNGs only)
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import explainer as E

W, H = E.W, E.H
clamp, ease_out, back, paste, pill, txt = E.clamp, E.ease_out, E.back, E.paste, E.pill, E.txt
WAT = (70, 150, 245)
GLS = (200, 215, 235)
ORA = (255, 150, 30)
MER = (190, 195, 210)


def V_mol(fr, v, tl, kind, ent):
    """mode coh: blue molecules attract each other; adh: blue molecules attracted to a glass wall."""
    t = tl + ent
    mode = v.get("mode", "coh")
    e = ease_out(t / 0.4)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cx, cy = W / 2, 830
    mols = []
    for r in range(4):
        for c in range(4):
            x = cx - 150 + c * 100 + (50 if r % 2 else 0) - 25
            y = cy - 150 + r * 95
            if mode == "adh":
                x += 120
            ph = t * 3 + r * 1.7 + c * 0.9
            mols.append((x + 6 * math.sin(ph), y + 6 * math.cos(ph * 1.2)))
    if mode == "adh":
        wx = cx - 330
        d.rounded_rectangle((wx - 90, cy - 250, wx, cy + 250), 20, fill=GLS + (int(230 * e),), outline=(255, 255, 255, int(240 * e)), width=6)
        for k in range(6):
            yy = cy - 200 + k * 80
            d.ellipse((wx - 40, yy - 24, wx + 8, yy + 24), fill=(150, 170, 200, int(255 * e)), outline=(255, 255, 255, int(200 * e)), width=3)
    lc = (255, 255, 255, int(150 * e)) if kind == "dark" else (60, 60, 110, int(170 * e))
    for i, (x, y) in enumerate(mols):
        for j in range(i + 1, len(mols)):
            x2, y2 = mols[j]
            if math.hypot(x - x2, y - y2) < 125:
                d.line((x, y, x2, y2), fill=lc, width=4)
    if mode == "adh":
        for (x, y) in mols[::4]:
            d.line((x, y, cx - 330 + 8, y), fill=ORA + (int(255 * e),), width=7)
    for (x, y) in mols:
        d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=WAT + (int(255 * e),), outline=(255, 255, 255, int(235 * e)), width=5)
        d.ellipse((x - 18, y - 22, x - 4, y - 8), fill=(255, 255, 255, int(120 * e)))
    fr.alpha_composite(lay)
    if mode == "coh":
        paste(fr, pill("SAME MOLECULES ATTRACT", WAT, size=42), W / 2, 450, back((t - 0.3) / 0.4))
        paste(fr, pill("COHESION", WAT, size=48), W / 2, 1240, back((t - 0.8) / 0.4))
    else:
        paste(fr, pill("DIFFERENT MATERIALS ATTRACT", ORA, size=42), W / 2, 450, back((t - 0.3) / 0.4))
        paste(fr, pill("ADHESION", ORA, size=48), W / 2, 1240, back((t - 0.8) / 0.4))
        paste(fr, pill("GLASS", (120, 140, 175), size=34), cx - 370, cy + 300, back((t - 0.5) / 0.4))


def draw_glass(fr, cx, cy, w, h, liquid, t, kind, e):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    sy = cy - h * 0.05
    half = w / 2 - 12
    pts = []
    N = 40
    for k in range(N + 1):
        u = -1 + 2 * k / N
        x = cx + u * half
        if liquid == "water":
            y = sy - 0.16 * h * (abs(u) ** 5) * (0.55 + 0.45 * ease_out(t / 1.2)) + 3 * math.sin(t * 3 + u * 4)
        else:
            y = sy - 0.10 * h * (1 - u * u) * (0.55 + 0.45 * ease_out(t / 1.2))
        pts.append((x, y))
    col = WAT + (int(215 * e),) if liquid == "water" else MER + (int(255 * e),)
    d.polygon(pts + [(cx + half, y1 - 10), (cx - half, y1 - 10)], fill=col)
    d.line(pts, fill=(255, 255, 255, int(255 * e)), width=6)
    d.rounded_rectangle((x0, y0, x1, y1), 24, outline=(235, 240, 255, int(255 * e)), width=10)
    fr.alpha_composite(lay)
    return sy


def V_glass(fr, v, tl, kind, ent):
    t = tl + ent
    e = ease_out(t / 0.4)
    mode = v.get("mode", "water")
    cy = v.get("y", 860)
    if mode == "compare":
        draw_glass(fr, 290, cy, 380, 480, "water", t, kind, e)
        draw_glass(fr, 790, cy, 380, 480, "mercury", t, kind, e)
        paste(fr, pill("WATER", WAT, size=44), 290, cy + 330, back((t - 0.2) / 0.4))
        paste(fr, pill("MERCURY", (130, 135, 155), size=44), 790, cy + 330, back((t - 0.4) / 0.4))
        paste(fr, pill("EDGES CLIMB", WAT, size=36), 290, cy - 320, back((t - 0.6) / 0.4))
        paste(fr, pill("STAYS ROUNDED", (130, 135, 155), size=36), 790, cy - 320, back((t - 0.8) / 0.4))
    else:
        sy = draw_glass(fr, W / 2, cy, 640, 520, "water", t, kind, e)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        a = clamp((t - 0.5) / 0.5)
        for sx in (W / 2 - 292, W / 2 + 292):
            E._arrow(d, sx, sy + 20, sx, sy - 120, ORA + (int(255 * a),), w=16, head=44)
        fr.alpha_composite(lay)
        paste(fr, pill("WATER CLIMBS AT THE EDGE", ORA, size=42), W / 2, cy - 380, back((t - 0.6) / 0.4))
    if v.get("tag"):
        paste(fr, pill(v["tag"], tuple(v.get("tagCol", [255, 196, 40])), E.DARK_INK if not v.get("tagCol") else E.WHITE, size=44), W / 2, v.get("tagY", 1290), back((t - v.get("tagAt", 0.8)) / 0.4))


E.VIS.update({"mol": V_mol, "glass": V_glass})

if __name__ == "__main__":
    E.main()
