"""Visual 'ec' (element vs compound): pure/examples/nosplit/mix/salt modes. Reuses 'mol' (explainer_m) and 'outro1'.
usage: explainer_ec.py spec.json out_silent.mp4 cues.json
"""
import os, sys, math
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import explainer as E
import explainer_m as M  # registers 'mol' (+ light, outro1)

W, H = E.W, E.H
clamp, ease_out, back, paste, pill = E.clamp, E.ease_out, E.back, E.paste, E.pill
GOLD = (255, 200, 40); GREY = (150, 160, 175); GRN = (60, 190, 120); PUR = (170, 100, 240)
NA = (255, 150, 60); CL = (90, 210, 110)


def V_ec(fr, v, tl, kind, ent):
    t = tl + ent
    mode = v["mode"]
    cy = v.get("y", 830)
    if mode == "pure":
        for r in range(2):
            for i in range(4):
                x = W * (0.2 + 0.2 * i) + (W * 0.1 if r else 0)
                if r and i == 3:
                    continue
                M.put(fr, x, cy - 130 + r * 230 + 8 * math.sin(tl * 2.2 + i + r), 70, GOLD, "Au", back((t - 0.12 * (i + 4 * r)) / 0.4))
        paste(fr, pill("ONLY ONE TYPE OF ATOM", (30, 150, 100), size=50), W / 2, cy + 260, back((t - 1.0) / 0.4))
    elif mode == "examples":
        items = [("O", M.CO, "OXYGEN"), ("Fe", GREY, "IRON"), ("Au", GOLD, "GOLD")]
        for i, (s, c, n) in enumerate(items):
            x = W * (0.2 + 0.3 * i)
            M.put(fr, x, cy + 10 * math.sin(tl * 2.2 + i), 80, c, s, back((t - 0.25 * i) / 0.45))
            paste(fr, pill(n, (60, 110, 230), size=40), x, cy + 170, back((t - 0.5 - 0.25 * i) / 0.4))
        paste(fr, pill("ELEMENTS", (30, 150, 100), size=56), W / 2, cy - 260, back((t - 1.2) / 0.4))
    elif mode == "nosplit":
        M.put(fr, W / 2, cy + 8 * math.sin(tl * 2.2), 130, M.CO, "O", back(t / 0.45))
        e = back((t - 0.9) / 0.4)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        a = int(255 * clamp((t - 0.9) / 0.3))
        d.line((W / 2 - 230, cy - 230, W / 2 + 230, cy + 230), fill=(235, 50, 60, a), width=34)
        d.line((W / 2 + 230, cy - 230, W / 2 - 230, cy + 230), fill=(235, 50, 60, a), width=34)
        fr.alpha_composite(lay)
        paste(fr, pill("CANNOT BE BROKEN DOWN", (200, 50, 60), size=48), W / 2, cy + 330, e)
    elif mode == "mix":
        p = ease_out((t - 0.4) / 1.6)
        pts = [(W / 2 - 230, cy + 60), (W / 2, cy - 90), (W / 2 + 230, cy + 60)]
        starts = [(-120, cy + 60), (W / 2, -150 + 300), (W + 120, cy + 60)]
        cols = [(M.CH, "H"), (M.CO, "O"), (NA, "Na")]
        pp = []
        for i in range(3):
            x = starts[i][0] * (1 - p) + pts[i][0] * p
            y = starts[i][1] * (1 - p) + pts[i][1] * p
            pp.append((x, y))
        bp = clamp((p - 0.7) / 0.3)
        M.bond(fr, pts[0], pts[1], bp); M.bond(fr, pts[1], pts[2], bp)
        for i in range(3):
            M.put(fr, pp[i][0], pp[i][1], 70, cols[i][0], cols[i][1], back(t / 0.4))
        paste(fr, pill("DIFFERENT ATOMS", (240, 110, 60), size=50), W / 2, cy - 300, back((t - 0.3) / 0.4))
        paste(fr, pill("JOINED BY BONDS = COMPOUND", (60, 110, 230), size=46), W / 2, cy + 280, back((t - 2.2) / 0.4))
        if t > 4.0:
            paste(fr, pill("FIXED RATIO", (30, 150, 100), size=46), W / 2, cy + 400, back((t - 4.0) / 0.4))
    elif mode == "salt":
        p = ease_out((t - 0.3) / 1.2)
        gap = 95 + 300 * (1 - p)
        M.bond(fr, (W / 2 - gap, cy), (W / 2 + gap, cy), clamp((p - 0.7) / 0.3))
        M.put(fr, W / 2 - gap, cy, 90, NA, "Na", back(t / 0.4))
        M.put(fr, W / 2 + gap, cy, 100, CL, "Cl", back(t / 0.4))
        paste(fr, pill("SODIUM + CHLORINE", (240, 110, 60), size=48), W / 2, cy - 240, back((t - 0.2) / 0.4))
        paste(fr, pill("= SALT  NaCl", (60, 110, 230), size=52), W / 2, cy + 250, back((t - 1.6) / 0.4))
    elif mode == "saltdanger":
        s1 = back(t / 0.45)
        s2 = back((t - 5.1) / 0.45)
        join = ease_out((t - 8.2) / 1.2)
        x1 = W * 0.27 + (W * 0.23) * join
        x2 = W * 0.73 - (W * 0.23) * join
        M.put(fr, x1, cy + 10 * math.sin(tl * 2.2), 95, NA, "Na", s1)
        if t < 8.2:
            paste(fr, E.icon("\U0001F4A5", 200), x1, cy - 210, s1)
            paste(fr, pill("EXPLOSIVE METAL", (200, 50, 60), size=40), x1, cy + 190, back((t - 0.5) / 0.4))
        if t >= 5.1:
            M.put(fr, x2, cy + 10 * math.sin(tl * 2.2 + 1), 105, CL, "Cl", s2)
        if 5.1 <= t < 8.2:
            paste(fr, E.icon("☠️", 200), x2, cy - 210, s2)
            paste(fr, pill("POISON GAS", (100, 160, 60), size=40), x2, cy + 190, back((t - 5.5) / 0.4))
        if t >= 8.2:
            M.bond(fr, (x1, cy), (x2, cy), clamp((join - 0.7) / 0.3))
            paste(fr, pill("= TABLE SALT", (60, 110, 230), size=54), W / 2, cy + 260, back((t - 9.0) / 0.4))
            paste(fr, E.icon("\U0001F9C2", 200), W / 2, cy - 250, back((t - 9.0) / 0.4))


E.VIS["ec"] = V_ec

if __name__ == "__main__":
    E.main()
