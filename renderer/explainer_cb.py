"""Visual 'cb' (covalent vs ionic bond): electron transfer, attraction, sharing, ions in water, neutral molecules, bulbs.
usage: explainer_cb.py spec.json out_silent.mp4 cues.json
"""
import os, sys, math
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import explainer as E
import explainer_m as M  # registers 'outro1'
import explainer_sol as S  # glass helper

W, H = E.W, E.H
clamp, back, paste, pill = E.clamp, E.back, E.paste, E.pill
YEL = (255, 210, 60); BLU = (60, 130, 240); RED = (240, 80, 90); NA = (120, 90, 230); CL = (40, 190, 120); SUG = (255, 150, 60)


def atom(fr, x, y, r, c, label, sub=None):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse((x - r - 14, y - r - 14, x + r + 14, y + r + 14), fill=tuple(c) + (60,))
    d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(c) + (255,), outline=(255, 255, 255, 255), width=7)
    fr.alpha_composite(lay)
    paste(fr, E.txt(label, int(r * 0.7), (255, 255, 255), maxw=500), x, y)
    if sub:
        paste(fr, pill(sub, (30, 20, 60), size=40), x, y + r + 60)


def dot(fr, x, y, r=17, c=YEL):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse((x - r, y - r, x + r, y + r), fill=tuple(c) + (255,), outline=(60, 40, 0, 255), width=4)
    fr.alpha_composite(lay)


def bulb(fr, x, y, on, t):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if on:
        g = 0.75 + 0.25 * math.sin(t * 8)
        for k, a in ((150, 40), (115, 70), (85, 110)):
            d.ellipse((x - k, y - k, x + k, y + k), fill=(255, 225, 90, int(a * g)))
    d.ellipse((x - 62, y - 62, x + 62, y + 62), fill=(255, 235, 110, 255) if on else (120, 120, 140, 255), outline=(255, 255, 255, 255), width=7)
    d.rectangle((x - 30, y + 58, x + 30, y + 98), fill=(200, 200, 215, 255))
    fr.alpha_composite(lay)


def V_cb(fr, v, tl, kind, ent):
    t = tl + ent
    mode = v["mode"]
    cy = v.get("y", 900)
    if mode in ("transfer", "attract"):
        k = clamp((t - 0.8) / 1.6) if mode == "transfer" else 1.0
        xa = W * 0.27
        xb = W * 0.73
        if mode == "attract":
            gap = 0.5 * (1 - 0.0) - 0.0
            pul = 0.5 + 0.5 * math.sin(t * 5)
            xa = W * (0.36 + 0.02 * pul); xb = W * (0.64 - 0.02 * pul)
        nlab = "Na" if k < 0.5 else "Na+"
        clab = "Cl" if k < 0.5 else "Cl-"
        atom(fr, xa, cy, 135, NA if k < 0.5 else (90, 120, 255), nlab, "SODIUM" if mode == "transfer" else "POSITIVE")
        atom(fr, xb, cy, 135, CL if k < 0.5 else (240, 100, 100), clab, "CHLORINE" if mode == "transfer" else "NEGATIVE")
        if mode == "transfer":
            ex = xa + 150 + (xb - xa - 300) * k
            dot(fr, ex, cy - 20 - 70 * math.sin(k * math.pi))
            paste(fr, pill("GIVES AN ELECTRON  →", YEL, fg=(30, 20, 60), size=50), W / 2, cy - 330, back((t - 0.3) / 0.4))
        else:
            paste(fr, pill("+  ATTRACTS  -", RED, size=56), W / 2, cy - 330, back((t - 0.3) / 0.4))
            paste(fr, pill("IONIC BOND", YEL, fg=(30, 20, 60), size=58), W / 2, cy + 330, back((t - 1.2) / 0.4))
    elif mode == "share":
        xa, xb = W * 0.34, W * 0.66
        atom(fr, xa, cy, 135, SUG, "C")
        atom(fr, xb, cy, 135, (90, 170, 240), "H")
        for i, s in enumerate((-1, 1)):
            a = t * 3 + i * math.pi
            dot(fr, W / 2 + 28 * math.cos(a), cy + s * 22 + 20 * math.sin(a))
        paste(fr, pill("SHARE  AN  ELECTRON  PAIR", YEL, fg=(30, 20, 60), size=50), W / 2, cy - 330, back((t - 0.3) / 0.4))
        paste(fr, pill("COVALENT BOND", BLU, size=58), W / 2, cy + 330, back((t - 1.2) / 0.4))
    elif mode in ("ions", "neutral"):
        ion = mode == "ions"
        dots = []
        for i in range(16):
            x = 0.5 + 0.42 * math.sin(S.rnd(i, 1) * 6.28 + t * (0.5 + S.rnd(i, 2) * 0.6))
            y = 0.5 + 0.42 * math.sin(S.rnd(i, 3) * 6.28 + t * (0.5 + S.rnd(i, 4) * 0.6))
            dots.append((x, y, 18, (240, 100, 100) if (ion and i % 2) else ((90, 120, 255) if ion else SUG), 255))
        gy = cy - 20
        S.glass(fr, W / 2, gy, 560, 600, kind, S.WAT, dots)
        # + / - labels on ions
        if ion:
            lay = ImageDraw.Draw(fr)
        bulb(fr, W / 2, cy - 440, ion and t > 0.6, t)
        paste(fr, pill("SALT WATER: IONS MOVE" if ion else "SUGAR WATER: NO CHARGES", BLU if ion else (150, 90, 40), size=48), W / 2, gy + 350, back((t - 0.3) / 0.4))
        paste(fr, pill("CURRENT FLOWS" if ion else "NO CURRENT", YEL if ion else (110, 110, 130), fg=(30, 20, 60) if ion else (255, 255, 255), size=54), W / 2, gy + 430, back((t - 1.2) / 0.4))
    elif mode == "bulbs":
        for x, on, lab, c in ((W * 0.27, True, "SALT WATER", BLU), (W * 0.73, False, "SUGAR WATER", (150, 90, 40))):
            S.glass(fr, x, cy + 100, 400, 460, kind, S.WAT, [])
            bulb(fr, x, cy - 270, on, t)
            paste(fr, pill(lab, c, size=42), x, cy + 400, back((t - 0.3) / 0.4))
        paste(fr, pill("CURRENT?", YEL, fg=(30, 20, 60), size=54), W / 2, cy - 440, back((t - 0.6) / 0.4))


E.VIS["cb"] = V_cb

if __name__ == "__main__":
    E.main()
