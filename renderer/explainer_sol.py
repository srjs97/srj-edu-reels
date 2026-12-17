"""Visual 'sol' (solution vs suspension): glasses with dissolving salt, settling mud, tiny/big particles, filter funnel. Reuses outro1.
usage: explainer_sol.py spec.json out_silent.mp4 cues.json
"""
import os, sys, math
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import explainer as E
import explainer_m as M  # registers 'outro1'

W, H = E.W, E.H
clamp, back, paste, pill = E.clamp, E.back, E.paste, E.pill
YEL = (255, 210, 60); MUD = (140, 95, 55); WAT = (110, 190, 240); BLU = (60, 130, 240)


def rnd(i, k):
    return (math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1.0


def glass(fr, cx, cy, w, h, kind, water, dots, tint=None, level=0.78):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    top = y1 - h * level
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=(255, 255, 255, 40 if kind == "dark" else 110))
    d.rounded_rectangle((x0 + 8, top, x1 - 8, y1 - 8), 28, fill=tuple(water) + (150,))
    if tint:
        d.rounded_rectangle((x0 + 8, top, x1 - 8, y1 - 8), 28, fill=tuple(tint[0]) + (int(tint[1]),))
    for (px, py, r, c, a) in dots:
        X, Y = x0 + 14 + px * (w - 28), top + 14 + py * (y1 - top - 28)
        d.ellipse((X - r, Y - r, X + r, Y + r), fill=tuple(c) + (int(a),))
    edge = (245, 245, 255, 255) if kind == "dark" else (110, 120, 170, 255)
    d.rounded_rectangle((x0, y0, x1, y1), 34, outline=edge, width=9)
    fr.alpha_composite(lay)
    return x0, top, x1, y1


def tiny_dots(t, n=70, r=5):
    out = []
    for i in range(n):
        x = 0.5 + 0.48 * math.sin(rnd(i, 1) * 6.28 + t * (0.8 + rnd(i, 2)))
        y = 0.5 + 0.48 * math.sin(rnd(i, 3) * 6.28 + t * (0.7 + rnd(i, 4)))
        out.append((x, y, r, (255, 255, 255), 230))
    return out


def big_dots(t, p, n=34, r=15):
    """p: settle progress 0..1; dots start spread, end piled at bottom."""
    out = []
    for i in range(n):
        x0 = rnd(i, 5); y0 = rnd(i, 6)
        xs = clamp(x0 + 0.04 * math.sin(t * 2 + i))
        yb = 0.96 - 0.07 * (i % 4) * 0.6 - 0.02 * rnd(i, 7)
        k = clamp(p * (0.7 + 0.6 * rnd(i, 8)))
        y = y0 + (yb - y0) * k
        out.append((xs, y, r, MUD, 255))
    return out


def V_sol(fr, v, tl, kind, ent):
    t = tl + ent
    mode = v["mode"]
    cy = v.get("y", 890)
    e = back(t / 0.45)
    if mode == "salt":
        gx, gy = W / 2, cy
        dots = []
        for i in range(26):
            st = 0.3 + 0.07 * i
            if t < st:
                continue
            fy = clamp((t - st) / 0.6)
            a = 255 * (1 - clamp((t - st - 0.6) / 0.9))
            if a > 5:
                dots.append((0.2 + 0.6 * rnd(i, 9), -0.15 + 0.95 * fy, 12, (255, 255, 255), a))
        mix = clamp((t - 1.2) / 1.6)
        for (x, y, r, c, a) in tiny_dots(t, 70, 5):
            dots.append((x, y, r, c, a * mix))
        top = glass(fr, gx, gy, 560, 720, kind, WAT, dots)
        paste(fr, pill("SALT  +  WATER", BLU, size=48), W / 2, cy - 425, back((t - 0.2) / 0.4))
        paste(fr, pill("DISAPPEARS", YEL, fg=(30, 20, 60), size=58), W / 2, cy + 470, back((t - 2.0) / 0.4))
    elif mode in ("mud", "settle"):
        slow = mode == "mud"
        p = clamp((t - (1.6 if slow else 1.4)) / (2.6 if slow else 3.0))
        cloud = clamp(t / 0.8) * (1 - p) * 0.75 + 0.05
        dots = big_dots(t, p, 34, 15)
        glass(fr, W / 2, cy, 560, 720, kind, WAT, dots, tint=(MUD, 190 * cloud))
        paste(fr, pill("MUD  +  WATER" if slow else "LARGE  PARTICLES", (150, 100, 55), size=48), W / 2, cy - 425, back((t - 0.2) / 0.4))
        paste(fr, pill("SETTLES DOWN" if slow else "SETTLE  AT  BOTTOM", YEL, fg=(30, 20, 60), size=56), W / 2, cy + 470, back((t - 2.2) / 0.4))
    elif mode == "both":
        glass(fr, W * 0.27, cy, 400, 600, kind, WAT, tiny_dots(t, 50, 4))
        glass(fr, W * 0.73, cy, 400, 600, kind, WAT, big_dots(t, 0.0, 26, 12), tint=(MUD, 150))
        paste(fr, pill("SALT WATER", BLU, size=44), W * 0.27, cy - 360, back((t - 0.2) / 0.4))
        paste(fr, pill("MUD WATER", (150, 100, 55), size=44), W * 0.73, cy - 360, back((t - 0.3) / 0.4))
        paste(fr, pill("BOTH  LOOK  MIXED...", YEL, fg=(30, 20, 60), size=50), W / 2, cy + 420, back((t - 1.0) / 0.4))
    elif mode in ("tiny", "clear"):
        gx = W * 0.4 if mode == "tiny" else W / 2
        if mode == "clear":
            cy -= 110
        glass(fr, gx, cy, 520 if mode == "tiny" else 560, 700, kind, WAT, tiny_dots(t, 70, 5))
        if mode == "tiny":
            zx, zy = W * 0.80, cy - 190
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            d.ellipse((zx - 170, zy - 170, zx + 170, zy + 170), fill=(40, 60, 120, 235), outline=(255, 255, 255, 255), width=10)
            d.line((gx + 160, cy - 120, zx - 120, zy + 120), fill=(255, 255, 255, 160), width=6)
            for i in range(5):
                a = rnd(i, 11) * 6.28 + t * 0.9
                rr = 40 + 70 * rnd(i, 12)
                d.ellipse((zx + rr * math.cos(a) - 17, zy + rr * math.sin(a) - 17, zx + rr * math.cos(a) + 17, zy + rr * math.sin(a) + 17), fill=(255, 255, 255, 255))
            fr.alpha_composite(lay)
            paste(fr, pill("ZOOM", (90, 120, 230), size=40), zx, zy - 215, back((t - 0.3) / 0.4))
            paste(fr, pill("TINY  PARTICLES", BLU, size=56), W / 2, cy + 470, back((t - 0.5) / 0.4))
        else:
            for k, s in enumerate(("NEVER SETTLES", "CAN'T FILTER OUT", "ALWAYS CLEAR")):
                paste(fr, pill(s, YEL if k == 2 else BLU, fg=(30, 20, 60) if k == 2 else (255, 255, 255), size=50),
                      W / 2, cy + 410 + 78 * k, back((t - 0.3 - 1.0 * k) / 0.4))
    elif mode == "filter":
        cy += -30
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        cx = W / 2
        edge = (245, 245, 255, 255) if kind == "dark" else (110, 120, 170, 255)
        d.polygon([(cx - 330, cy - 300), (cx + 330, cy - 300), (cx + 40, cy + 120), (cx - 40, cy + 120)], fill=(255, 255, 255, 40 if kind == "dark" else 110), outline=edge)
        d.line([(cx - 330, cy - 300), (cx - 40, cy + 120), (cx + 40, cy + 120), (cx + 330, cy - 300)], fill=edge, width=9)
        d.polygon([(cx - 250, cy - 190), (cx + 250, cy - 190), (cx + 20, cy + 70), (cx - 20, cy + 70)], fill=(250, 245, 230, 150))
        d.rectangle((cx - 30, cy + 120, cx + 30, cy + 200), fill=(255, 255, 255, 70), outline=edge, width=7)
        for i in range(22):
            st = 0.2 + 0.1 * i
            if t < st:
                continue
            f = clamp((t - st) / 0.7)
            xx = cx + (rnd(i, 21) - 0.5) * 380
            yy = cy - 340 + (cy - 240 - (cy - 340)) * f - 14 * (i % 3)
            yy = min(yy, cy - 215 + 10 * (i % 3) * 0)
            d.ellipse((xx - 15, yy - 15, xx + 15, yy + 15), fill=MUD + (255,))
        for k in range(3):
            p = ((t - 0.8 - 0.35 * k) * 0.9) % 1.0 if t > 0.8 + 0.35 * k else -1
            if p >= 0:
                d.ellipse((cx - 11, cy + 215 + 150 * p - 11, cx + 11, cy + 215 + 150 * p + 11), fill=WAT + (230,))
        fr.alpha_composite(lay)
        glass(fr, cx, cy + 470, 330, 260, kind, WAT, [], level=0.45)
        paste(fr, pill("CAUGHT  ON  FILTER", (150, 100, 55), size=50), W / 2, cy - 370, back((t - 0.4) / 0.4))


E.VIS["sol"] = V_sol

if __name__ == "__main__":
    E.main()
