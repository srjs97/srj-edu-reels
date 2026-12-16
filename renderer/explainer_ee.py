"""Visual 'ee' (exothermic vs endothermic): pack (heat flows from skin into ice pack), out, in, both. Reuses outro1 from explainer_m.
usage: explainer_ee.py spec.json out_silent.mp4 cues.json
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
import explainer as E
import explainer_m as M  # registers 'outro1'

W, H = E.W, E.H
clamp, ease_out, back, paste, pill = E.clamp, E.ease_out, E.back, E.paste, E.pill
YEL = (255, 210, 60); RED = (225, 90, 50); BLU = (60, 130, 240)


def radiate(fr, cx, cy, out, t, r0=150, r1=430, n=8, size=40):
    for i in range(n):
        ang = i * 2 * math.pi / n + 0.3
        p = ((t - 0.5 - 0.12 * i) * 0.6) % 1.0 if t > 0.5 + 0.12 * i else -1
        if p < 0:
            continue
        r = r0 + (r1 - r0) * (p if out else 1 - p)
        a = clamp(min(p * 5, (1 - p) * 5))
        paste(fr, pill("HEAT", (255, 140, 40), size=size, padx=20, pady=8), cx + r * math.cos(ang), cy + r * math.sin(ang) * 0.9, 1.0, a)


def V_ee(fr, v, tl, kind, ent):
    t = tl + ent
    mode = v["mode"]
    cy = v.get("y", 830)
    if mode in ("out", "in"):
        out = mode == "out"
        c0 = RED if out else BLU
        paste(fr, E.glow(190, c0, 120), W / 2, cy, back(t / 0.45))
        paste(fr, E.icon("\U0001F525" if out else "\U0001F9CA", 330), W / 2, cy + 8 * math.sin(tl * 2.2), back(t / 0.45))
        radiate(fr, W / 2, cy, out, t)
        paste(fr, pill("EXOTHERMIC" if out else "ENDOTHERMIC", c0, size=48), W / 2, cy - 360, back((t - 0.2) / 0.4))
        paste(fr, pill("HEAT OUT" if out else "HEAT IN", YEL, fg=(30, 20, 60), size=60), W / 2, cy + 400, back((t - 1.0) / 0.4))
    elif mode == "pack":
        paste(fr, E.glow(170, BLU, 110), W * 0.8, cy, back(t / 0.45))
        paste(fr, E.icon("\U0001F9CA", 260), W * 0.8, cy, back(t / 0.45))
        paste(fr, E.icon("\U0001F9B5", 260), W * 0.2, cy, back((t - 0.1) / 0.45))
        paste(fr, pill("YOUR SKIN", (230, 150, 110), size=44), W * 0.2, cy - 250, back((t - 0.3) / 0.4))
        paste(fr, pill("ICE PACK", BLU, size=44), W * 0.8, cy - 250, back((t - 0.3) / 0.4))
        for i in range(3):
            p = ((t - 0.7 - 0.4 * i) * 0.7) % 1.0 if t > 0.7 + 0.4 * i else -1
            if p < 0:
                continue
            x = W * 0.2 + 130 + (W * 0.8 - W * 0.2 - 260) * p
            paste(fr, pill("HEAT", (255, 140, 40), size=40, padx=20, pady=8), x, cy + 20 + 40 * math.sin(p * 6 + i), 1.0, clamp(min(p * 5, (1 - p) * 5)))
        paste(fr, pill("HEAT  GOES  INTO  THE  PACK", YEL, fg=(30, 20, 60), size=46), W / 2, cy + 330, back((t - 1.4) / 0.4))
    elif mode == "both":
        for x, out in ((W * 0.27, True), (W * 0.73, False)):
            c0 = RED if out else BLU
            paste(fr, E.glow(130, c0, 110), x, cy, back(t / 0.45))
            paste(fr, E.icon("\U0001F525" if out else "\U0001F9CA", 230), x, cy, back(t / 0.45))
            radiate(fr, x, cy, out, t, r0=110, r1=270, n=6, size=32)
            paste(fr, pill("EXO" if out else "ENDO", c0, size=54), x, cy - 340, back((t - 0.2) / 0.4))
            paste(fr, pill("OUT" if out else "IN", YEL, fg=(30, 20, 60), size=56), x, cy + 330, back((t - 1.0) / 0.4))


E.VIS["ee"] = V_ee

if __name__ == "__main__":
    E.main()
