"""Visual 'mol' (atoms and molecules: single atom, separate atoms, atoms joining into H2 / O2 / H2O). Reuses 'outro1' from explainer_t.
usage: explainer_m.py spec.json out_silent.mp4 cues.json
"""
import os, sys, math
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import explainer as E
import explainer_t  # registers 'light' and 'outro1'

W, H = E.W, E.H
clamp, ease_out, back, paste, pill = E.clamp, E.ease_out, E.back, E.paste, E.pill
CO = (235, 70, 75)    # oxygen red
CH = (90, 160, 255)   # hydrogen blue


def atom_img(r, c, sym):
    s = 2 * r + 40
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((20, 30, 20 + 2 * r, 30 + 2 * r), fill=(0, 0, 0, 60))
    d.ellipse((20, 20, 20 + 2 * r, 20 + 2 * r), fill=c + (255,), outline=(255, 255, 255, 255), width=7)
    hl = tuple(min(255, v + 70) for v in c)
    d.ellipse((20 + r * 0.30, 20 + r * 0.25, 20 + r * 0.85, 20 + r * 0.80), fill=hl + (170,))
    if sym:
        t = E.txt(sym, int(r * 1.0), (255, 255, 255), shadow=True)
        t = t.crop(t.getbbox())
        im.alpha_composite(t, ((s - t.width) // 2, (s - t.height) // 2 + 6))
    return im


def put(fr, x, y, r, c, sym, e=1.0):
    paste(fr, atom_img(r, c, sym), x, y, e)


def bond(fr, p0, p1, e, double=False):
    if e <= 0:
        return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    offs = (-12, 12) if double else (0,)
    for o in offs:
        d.line((p0[0] + nx * o, p0[1] + ny * o, p0[0] + dx * e + nx * o, p0[1] + dy * e + ny * o), fill=(255, 255, 255, 255), width=12)
    fr.alpha_composite(lay)


def V_mol(fr, v, tl, kind, ent):
    t = tl + ent
    mode = v.get("mode", "single")
    cy = v.get("y", 830)
    bob = 10 * math.sin(tl * 2.2)
    if mode == "single":
        x, y = W / 2, cy
        e = back(t / 0.5)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for k in range(2):
            a = (0.5 + 0.5 * k) * 0 + tl * (1.6 + k) + k * 2.1
            rx, ry = 280 + 40 * k, 130 + 25 * k
            d.ellipse((x - rx, y - ry, x + rx, y + ry), outline=(255, 255, 255, 120), width=5)
        fr.alpha_composite(lay)
        put(fr, x, y + bob, 130, CO, "O", e)
        for k in range(2):
            a = tl * (1.6 + k) + k * 2.1
            rx, ry = 280 + 40 * k, 130 + 25 * k
            paste(fr, atom_img(22, (255, 225, 80), ""), x + rx * math.cos(a), y + ry * math.sin(a), e)
        paste(fr, pill("ONE ATOM", (30, 150, 100), size=56), x, y + 330, back((t - 0.4) / 0.4))
    elif mode == "atoms":
        xs = [W * 0.2, W * 0.5, W * 0.8]
        items = [("H", CH), ("O", CO), ("H", CH)]
        for i, (sym, c) in enumerate(items):
            put(fr, xs[i], cy + 12 * math.sin(tl * 2.2 + i), 95 if sym == "O" else 70, c, sym, back((t - 0.2 * i) / 0.45))
        paste(fr, pill("SEPARATE ATOMS", (30, 150, 100), size=52), W / 2, cy + 260, back((t - 0.6) / 0.4))
    elif mode == "join":
        p = ease_out((t - 0.3) / 1.4)
        gap = 85 + 300 * (1 - p)
        bond(fr, (W / 2 - gap, cy), (W / 2 + gap, cy), clamp((p - 0.7) / 0.3))
        put(fr, W / 2 - gap, cy, 75, CH, "H", back(t / 0.4))
        put(fr, W / 2 + gap, cy, 75, CH, "H", back(t / 0.4))
        paste(fr, pill("ATOMS JOIN", (240, 110, 60), size=52), W / 2, cy - 220, back((t - 0.3) / 0.4))
        paste(fr, pill("= MOLECULE (H2)", (60, 110, 230), size=52), W / 2, cy + 230, back((t - 1.9) / 0.4))
    elif mode == "o2":
        p = ease_out((t - 0.3) / 1.2)
        gap = 120 + 280 * (1 - p)
        bond(fr, (W / 2 - gap, cy), (W / 2 + gap, cy), clamp((p - 0.7) / 0.3), double=True)
        put(fr, W / 2 - gap, cy, 100, CO, "O", back(t / 0.4))
        put(fr, W / 2 + gap, cy, 100, CO, "O", back(t / 0.4))
        paste(fr, pill("OXYGEN MOLECULE  O2", (60, 110, 230), size=52), W / 2, cy + 260, back((t - 1.6) / 0.4))
        paste(fr, pill("THE AIR YOU BREATHE", (30, 150, 100), size=46), W / 2, cy - 260, back((t - 2.2) / 0.4))
    elif mode == "h2o":
        p = ease_out((t - 0.3) / 1.2)
        ox, oy = W / 2, cy - 40
        hx = 230 * p + 480 * (1 - p)
        hy = 170 * p + 0 * (1 - p)
        for sg in (-1, 1):
            bond(fr, (ox, oy), (ox + sg * hx, oy + hy), clamp((p - 0.7) / 0.3))
        put(fr, ox, oy, 100, CO, "O", back(t / 0.4))
        for sg in (-1, 1):
            put(fr, ox + sg * hx, oy + hy, 68, CH, "H", back(t / 0.4))
        paste(fr, pill("WATER MOLECULE  H2O", (60, 110, 230), size=52), W / 2, cy + 280, back((t - 1.6) / 0.4))


E.VIS["mol"] = V_mol

if __name__ == "__main__":
    E.main()
