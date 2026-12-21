"""Visual 'es' (evaporation vs sublimation): camphor (block shrinks, no puddle), skip (solid -> gas jumping over liquid). Reuses outro1.
usage: explainer_es.py spec.json out_silent.mp4 cues.json
"""
import os, sys, math
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import explainer as E
import explainer_m as M  # registers 'outro1'

W, H = E.W, E.H
clamp, ease_out, back, paste, pill = E.clamp, E.ease_out, E.back, E.paste, E.pill
YEL = (255, 210, 60); RED = (230, 80, 70); GRN = (60, 190, 120); BLU = (70, 150, 255)


def V_es(fr, v, tl, kind, ent):
    t = tl + ent
    mode = v["mode"]
    cy = v.get("y", 830)
    if mode == "camphor":
        e = back(t / 0.45)
        # shelf
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.rounded_rectangle((W / 2 - 400, cy + 170, W / 2 + 400, cy + 215), 18, fill=(150, 105, 70, 255))
        # camphor block shrinking over time
        s = max(0.25, 1 - 0.1 * tl)
        bw, bh = int(300 * s), int(190 * s)
        d.rounded_rectangle((W / 2 - bw / 2, cy + 170 - bh, W / 2 + bw / 2, cy + 170), 28, fill=(245, 245, 250, 255), outline=(190, 200, 225, 255), width=6)
        fr.alpha_composite(lay)
        # vapour puffs rising
        for i in range(7):
            p = ((tl * 0.35 + i / 7.0) % 1.0)
            x = W / 2 + 90 * math.sin(i * 2.1 + tl * 1.3) + (i - 3) * 38
            y = cy + 120 - 520 * p
            paste(fr, E.glow(34 + int(30 * p), (225, 235, 255), 150), x, y, 1.0, clamp(min(p * 4, (1 - p) * 2.2)))
        paste(fr, pill("CAMPHOR", (110, 90, 200), size=52), W / 2, cy - 300, back((t - 0.2) / 0.4))
        paste(fr, pill("NO PUDDLE  -  NO LIQUID!", YEL, fg=(30, 20, 60), size=50), W / 2, cy + 340, back((t - 1.0) / 0.4))
    elif mode == "skip":
        xs = [W * 0.2, W * 0.5, W * 0.8]
        ic = ["\U0001F9CA", "\U0001F4A7", "\u2601\uFE0F"]
        lb = [("SOLID", BLU), ("LIQUID", (90, 90, 120)), ("GAS", RED)]
        for i in range(3):
            en = back((t - 0.4 * i) / 0.45)
            paste(fr, E.glow(110, lb[i][1], 100), xs[i], cy, en)
            paste(fr, E.icon(ic[i], 230), xs[i], cy + 8 * math.sin(tl * 2 + i), en * (0.45 if i == 1 else 1.0), alpha=0.5 if i == 1 else 1.0)
            paste(fr, pill(lb[i][0], lb[i][1], size=42, padx=22), xs[i], cy + 190, back((t - 0.4 * i - 0.2) / 0.4))
        a = ease_out((t - 1.4) / 0.9)
        if a > 0.02:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            pts = []
            n = 40
            for k in range(int(n * a) + 1):
                u = k / n
                pts.append((xs[0] + (xs[2] - xs[0]) * u, cy - 150 - 230 * math.sin(math.pi * u)))
            if len(pts) > 1:
                d.line(pts, fill=YEL + (255,), width=14)
            if a > 0.97:
                x, y = pts[-1]
                d.polygon([(x, y + 6), (x - 34, y - 26), (x - 14, y - 40)], fill=YEL + (255,))
            fr.alpha_composite(lay)
        # cross out liquid
        b = ease_out((t - 2.4) / 0.4)
        if b > 0.02:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            r = 120 * b
            d.line((xs[1] - r, cy - r, xs[1] + r, cy + r), fill=RED + (255,), width=18)
            d.line((xs[1] + r, cy - r, xs[1] - r, cy + r), fill=RED + (255,), width=18)
            fr.alpha_composite(lay)
        paste(fr, pill("SOLID  TO  GAS  DIRECTLY", YEL, fg=(30, 20, 60), size=50), W / 2, cy + 400, back((t - 3.0) / 0.4))


E.VIS["es"] = V_es

if __name__ == "__main__":
    E.main()
