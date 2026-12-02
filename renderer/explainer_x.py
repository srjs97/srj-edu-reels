"""Extra visuals for the explainer renderer (heat transfer: conduction rod, atom lattice, convection loop, split view).
Same usage as explainer.py; this file only registers extra visual types and then runs explainer.main().
usage: explainer_x.py spec.json out_silent.mp4 cues.json   (FRAMES=1,5.5 renders PNGs only)
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import explainer as E

W, H = E.W, E.H
clamp, ease_out, back, paste, pill, txt = E.clamp, E.ease_out, E.back, E.paste, E.pill, E.txt
COLD = (70, 140, 255)
WARM = (255, 130, 45)


def heat_col(T):
    cold, mid, hot = (150, 165, 185), (255, 130, 45), (255, 215, 110)
    if T < 0.6:
        a, b, u = cold, mid, T / 0.6
    else:
        a, b, u = mid, hot, (T - 0.6) / 0.4
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))


def temp(f, u):
    """temperature at fraction u along the rod when the heat front is at f (0..1)."""
    return clamp((f * 1.25 - u) / 0.3)


def draw_rod(fr, x0, x1, cy, h, f, alpha=1.0):
    n = int(x1 - x0)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i in range(0, n, 4):
        d.rectangle((x0 + i, cy - h / 2, x0 + i + 4, cy + h / 2), fill=heat_col(temp(f, i / n)) + (255,))
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle((x0, cy - h / 2, x1, cy + h / 2), h // 3, fill=255)
    rod = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rod.paste(lay, (0, 0), mask)
    d2 = ImageDraw.Draw(rod)
    d2.rounded_rectangle((x0 + 14, cy - h / 2 + 9, x1 - 14, cy - h / 2 + 9 + max(6, h // 9)), 6, fill=(255, 255, 255, 80))
    d2.rounded_rectangle((x0, cy - h / 2, x1, cy + h / 2), h // 3, outline=(255, 255, 255, 220), width=6)
    if alpha < 0.99:
        rod.putalpha(rod.getchannel("A").point(lambda v: int(v * alpha)))
    fr.alpha_composite(rod)


def flame(fr, x, y, size, tl, a=1.0):
    k = 1 + 0.06 * math.sin(tl * 9)
    paste(fr, E.glow(int(size * 0.35), (255, 140, 40), 110), x, y, 1, a)
    paste(fr, E.icon("🔥", size), x, y - 4 * math.sin(tl * 7), k, a)


def V_heatrod(fr, v, tl, kind, ent):
    x0, x1, cy = 210, 960, v.get("y", 860)
    f = clamp((tl + ent - 0.4) / v.get("spread", 3.4))
    e = ease_out((tl + ent) / 0.35)
    draw_rod(fr, x0, x1, cy, 120, f, e)
    flame(fr, 120, cy, 190, tl, e)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    p = ease_out((tl + ent - 0.5) / 2.8)
    E._arrow(d, x0 + 40, cy - 150, x0 + 40 + (x1 - x0 - 120) * p, cy - 150, (255, 196, 40, 255), w=16, head=46)
    fr.alpha_composite(lay)
    paste(fr, pill("HEAT FLOWS ALONG THE ROD", (255, 196, 40), E.DARK_INK, size=40), W / 2, cy - 250, back((tl + ent - 0.6) / 0.4))
    paste(fr, pill("HOT END", E.RED, size=42), 230, cy + 140, back((tl + ent - 0.3) / 0.4))
    paste(fr, pill("COOLER END", COLD, size=42), 850, cy + 140, back((tl + ent - 0.5) / 0.4))


def V_lattice(fr, v, tl, kind, ent):
    cols, rows, sp = 6, 4, 125
    gx0, gy0 = W / 2 - (cols - 1) * sp / 2, 690
    f = clamp((tl + ent - 0.3) / v.get("spread", 3.6))
    e = ease_out((tl + ent) / 0.35)
    flame(fr, 90, gy0 + 1.5 * sp, 170, tl, e)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pos = {}
    for c in range(cols):
        T = temp(f, c / (cols - 1))
        amp = 3 + 20 * T
        for r in range(rows):
            ph = tl * (8 + 1.7 * c) + r * 1.9 + c * 0.7
            pos[(c, r)] = (gx0 + c * sp + amp * math.sin(ph), gy0 + r * sp + amp * math.cos(ph * 1.13), T)
    sc = (210, 214, 235, int(150 * e)) if kind == "dark" else (120, 125, 160, int(170 * e))
    for (c, r), (x, y, T) in pos.items():
        if c + 1 < cols:
            x2, y2, _ = pos[(c + 1, r)]
            d.line((x, y, x2, y2), fill=sc, width=6)
        if r + 1 < rows:
            x2, y2, _ = pos[(c, r + 1)]
            d.line((x, y, x2, y2), fill=sc, width=6)
    for (c, r), (x, y, T) in pos.items():
        cc = heat_col(T)
        d.ellipse((x - 40, y - 40, x + 40, y + 40), fill=cc + (int(255 * e),), outline=(255, 255, 255, int(230 * e)), width=5)
        d.ellipse((x - 22, y - 26, x - 6, y - 10), fill=(255, 255, 255, int(110 * e)))
    # free electrons drifting through the lattice
    for k in range(7):
        ex = gx0 - 80 + ((tl * 150 + k * 140) % (cols * sp))
        ey = gy0 + (k % rows) * sp + 70 + 12 * math.sin(tl * 6 + k)
        if ex < gx0 - 60 or ex > gx0 + (cols - 1) * sp + 60:
            continue
        d.ellipse((ex - 12, ey - 12, ex + 12, ey + 12), fill=(255, 235, 90, int(255 * e)), outline=(255, 255, 255, int(200 * e)), width=3)
    fr.alpha_composite(lay)
    paste(fr, pill("ATOMS STAY IN PLACE", E.WHITE, E.DARK_INK, size=40), W / 2, gy0 + rows * sp + 5, back((tl + ent - 0.4) / 0.4))
    paste(fr, pill("ENERGY PASSES ALONG →", (255, 196, 40), E.DARK_INK, size=40), W / 2, gy0 + rows * sp + 85, back((tl + ent - 0.8) / 0.4))


def loop_pt(cx, cy, a, b, th):
    return cx - a * math.cos(th), cy - b * math.sin(th)


def draw_loop(fr, cx, cy, w, h, tl, emph="full", alpha=1.0, heater=True, kind="dark"):
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=(255, 255, 255, 40 if kind == "dark" else 110))
    d.rounded_rectangle((x0 + 8, y0 + h * 0.1, x1 - 8, y1 - 8), 28, fill=(70, 150, 245, 175))
    d.rounded_rectangle((x0, y0, x1, y1), 34, outline=(245, 245, 255, 255), width=8)
    a, b = w * 0.29, h * 0.30
    n = 16
    for k in range(n):
        th = 2 * math.pi * k / n + tl * 1.25
        x, y = loop_pt(cx, cy + h * 0.03, a, b, th)
        T = 0.5 + 0.5 * math.cos(th)
        c = tuple(int(COLD[i] + (WARM[i] - COLD[i]) * T) for i in range(3))
        side = math.cos(th)
        al = 1.0
        if emph == "rise":
            al = 1.0 if side > 0.25 else 0.3
        elif emph == "sink":
            al = 1.0 if side < -0.25 else 0.3
        r = max(12, int(w * 0.04))
        d.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), fill=c + (int(80 * al),))
        d.ellipse((x - r, y - r, x + r, y + r), fill=c + (int(255 * al),), outline=(255, 255, 255, int(220 * al)), width=3)
    # direction arrows on each side
    for th, c, al_side in ((0.0, WARM, "rise"), (math.pi, COLD, "sink")):
        al = 1.0 if emph in ("full", al_side) else 0.3
        x, y = loop_pt(cx, cy + h * 0.03, a, b, th)
        dy = -1 if th == 0.0 else 1
        L = h * 0.13
        E._arrow(d, x, y - dy * L, x, y + dy * L, c + (int(255 * al),), w=max(8, int(w * 0.025)), head=max(30, int(w * 0.08)))
    fr.alpha_composite(lay)
    if alpha < 0.99:
        pass
    return x0, y0, x1, y1


def V_loop(fr, v, tl, kind, ent):
    cx, cy, w, h = W / 2, v.get("y", 880), 580, 560
    emph = v.get("emph", "full")
    e = ease_out((tl + ent) / 0.35)
    x0, y0, x1, y1 = draw_loop(fr, cx, cy, w, h, tl, emph, kind=kind)
    flame(fr, cx - w * 0.26, y1 + 55, 130, tl, e)
    flame(fr, cx - w * 0.05, y1 + 55, 110, tl + 0.4, e)
    pw = 1.0 if emph in ("full", "rise") else 0.35
    pc = 1.0 if emph in ("full", "sink") else 0.35
    paste(fr, pill("WARM = LESS DENSE ↑", WARM, size=40), W / 2, 485, back((tl + ent - 0.2) / 0.4), pw)
    paste(fr, pill("COOL = DENSER ↓", COLD, size=40), W / 2, 560, back((tl + ent - 0.5) / 0.4), pc)


def V_split(fr, v, tl, kind, ent):
    swap = v.get("swapAt", 4.0)
    cond_on = tl + ent < swap
    f = clamp((tl + ent - 0.3) / 2.6)
    a_rod = 1.0 if cond_on else 0.4
    a_loop = 0.4 if cond_on else 1.0
    e = ease_out((tl + ent) / 0.35)
    paste(fr, pill("CONDUCTION", (255, 196, 40), E.DARK_INK, size=42), W / 2, 520, back((tl + ent) / 0.4), a_rod)
    draw_rod(fr, 250, 930, 640, 100, f, a_rod * e)
    flame(fr, 150, 640, 150, tl, a_rod * e)
    paste(fr, txt("DIRECT ENERGY TRANSFER IN A SOLID", 34, E.ink(kind), maxw=900), W / 2, 735, 1, a_rod)
    paste(fr, pill("CONVECTION", COLD, size=42), W / 2, 855, back((tl + ent - 0.2) / 0.4), a_loop)
    draw_loop(fr, W / 2, 1120, 420, 330, tl, "full", kind=kind)
    if a_loop < 1.0:
        dim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(dim).rounded_rectangle((W / 2 - 230, 940, W / 2 + 230, 1310), 34, fill=(20, 16, 50, 120) if kind == "dark" else (255, 240, 225, 150))
        fr.alpha_composite(dim)
    paste(fr, txt("HEAT CARRIED BY FLOWING FLUID", 34, E.ink(kind), maxw=900), W / 2, 1345, 1, a_loop)


E.VIS.update({"heatrod": V_heatrod, "lattice": V_lattice, "loop": V_loop, "split": V_split})

if __name__ == "__main__":
    E.main()
