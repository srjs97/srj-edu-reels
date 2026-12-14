"""Visual 'pc' (physical vs chemical change): rev / irrev / signs / states modes. Reuses outro1 + light from explainer_m.
usage: explainer_pc.py spec.json out_silent.mp4 cues.json
"""
import os, sys, math
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import explainer as E
import explainer_m as M  # registers 'mol', 'light', 'outro1'

W, H = E.W, E.H
clamp, ease_out, back, paste, pill = E.clamp, E.ease_out, E.back, E.paste, E.pill
YEL = (255, 210, 60); RED = (225, 55, 65); GRN = (30, 150, 100); BLU = (60, 110, 230)


def arrow(fr, x0, x1, y, t, c=YEL, both=False):
    a = ease_out(t)
    if a < 0.02:
        return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    xe = x0 + (x1 - x0) * a
    s = 1 if x1 > x0 else -1
    d.line((x0, y, xe - s * 14, y), fill=c + (255,), width=14)
    d.polygon([(xe, y), (xe - s * 34, y - 26), (xe - s * 34, y + 26)], fill=c + (255,))
    if both:
        d.polygon([(x0, y), (x0 + s * 34, y - 26), (x0 + s * 34, y + 26)], fill=c + (255,))
    fr.alpha_composite(lay)


def V_pc(fr, v, tl, kind, ent):
    t = tl + ent
    mode = v["mode"]
    cy = v.get("y", 830)
    if mode == "states":
        items = [("\U0001F9CA", "SOLID", (80, 170, 255)), ("\U0001F4A7", "LIQUID", (60, 120, 255)), ("♨️", "GAS", (255, 140, 60))]
        for i, (ic, lab, g) in enumerate(items):
            x = W * (0.2 + 0.3 * i)
            e = back((t - 0.3 * i) / 0.45)
            paste(fr, E.glow(110, g, 110), x, cy, e)
            paste(fr, E.icon(ic, 240), x, cy + 10 * math.sin(tl * 2.2 + i), e)
            paste(fr, pill(lab, GRN, size=40), x, cy + 190, back((t - 0.5 - 0.3 * i) / 0.4))
        paste(fr, pill("ONLY FORM CHANGES", GRN, size=52), W / 2, cy - 300, back((t - 1.2) / 0.4))
        paste(fr, pill("NO NEW SUBSTANCE", RED, size=48), W / 2, cy + 340, back((t - 2.0) / 0.4))
    elif mode == "rev":
        xl, xr = W * 0.24, W * 0.76
        paste(fr, E.glow(120, (80, 170, 255), 110), xl, cy, back(t / 0.45))
        paste(fr, E.icon("\U0001F9CA", 300), xl, cy + 10 * math.sin(tl * 2.2), back(t / 0.45))
        paste(fr, E.glow(120, (60, 120, 255), 110), xr, cy, back((t - 0.4) / 0.45))
        paste(fr, E.icon("\U0001F4A7", 300), xr, cy + 10 * math.sin(tl * 2.2 + 1), back((t - 0.4) / 0.45))
        arrow(fr, xl + 170, xr - 170, cy, (t - 0.9) / 0.8, both=True)
        paste(fr, pill("MELT", (240, 110, 60), size=42), W / 2, cy - 70, back((t - 1.2) / 0.4))
        paste(fr, pill("FREEZE", BLU, size=42), W / 2, cy + 80, back((t - 1.6) / 0.4))
        paste(fr, pill("CAN GO BACK", GRN, size=56), W / 2, cy + 330, back((t - 2.2) / 0.4))
        if t > 5.0:
            paste(fr, pill("TEAR PAPER  +  DISSOLVE SUGAR", (150, 90, 220), size=40), W / 2, cy - 330, back((t - 5.0) / 0.4))
    elif mode == "irrev":
        xl, xr = W * 0.24, W * 0.76
        paste(fr, E.icon("\U0001F95B", 290), xl, cy, back(t / 0.45))
        paste(fr, E.icon("\U0001F963", 290), xr, cy, back((t - 0.4) / 0.45))
        arrow(fr, xl + 170, xr - 170, cy - 40, (t - 0.5) / 0.6)
        arrow(fr, xr - 170, xl + 170, cy + 70, (t - 1.0) / 0.5, c=(160, 160, 170))
        e = back((t - 1.5) / 0.35)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        a = int(255 * clamp((t - 1.5) / 0.3))
        d.line((W / 2 - 60, cy + 10, W / 2 + 60, cy + 130), fill=RED + (a,), width=26)
        d.line((W / 2 + 60, cy + 10, W / 2 - 60, cy + 130), fill=RED + (a,), width=26)
        fr.alpha_composite(lay)
        paste(fr, pill("NO GOING BACK", RED, size=56), W / 2, cy + 330, e)
    elif mode == "signs":
        items = [("\U0001F3A8", "COLOUR CHANGE", (240, 110, 200)), ("\U0001FAE7", "GAS", (90, 190, 255)),
                 ("\U0001F525", "HEAT / LIGHT", (255, 140, 40)), ("\U0001F443", "SMELL CHANGE", (110, 210, 120))]
        for i, (ic, lab, g) in enumerate(items):
            x = W * (0.28 if i % 2 == 0 else 0.72)
            y = cy - 190 + 380 * (i // 2)
            e = back((t - 0.5 * i) / 0.45)
            paste(fr, E.glow(105, g, 110), x, y, e)
            paste(fr, E.icon(ic, 220), x, y + 8 * math.sin(tl * 2.2 + i), e)
            paste(fr, pill(lab, BLU, size=36, padx=20), x, y + 160, back((t - 0.2 - 0.5 * i) / 0.4))


E.VIS["pc"] = V_pc

if __name__ == "__main__":
    E.main()
