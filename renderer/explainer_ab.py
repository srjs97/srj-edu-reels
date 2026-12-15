"""Visual 'ab' (acid vs base): ion (H+ out / in), litmus (blue->red / red->blue), ph scale. Reuses outro1 from explainer_m.
usage: explainer_ab.py spec.json out_silent.mp4 cues.json
"""
import os, sys, math
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import explainer as E
import explainer_m as M  # registers 'mol', 'light', 'outro1'

W, H = E.W, E.H
clamp, ease_out, back, paste, pill = E.clamp, E.ease_out, E.back, E.paste, E.pill
YEL = (255, 210, 60); RED = (225, 55, 65); GRN = (30, 150, 100); BLU = (60, 110, 230)


def mix(a, b, u):
    u = clamp(u)
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))


def V_ab(fr, v, tl, kind, ent):
    t = tl + ent
    mode = v["mode"]
    cy = v.get("y", 830)
    if mode == "ion":
        out = v.get("dir", "out") == "out"
        c0 = RED if out else BLU
        paste(fr, E.glow(170, c0, 110), W / 2, cy, back(t / 0.45))
        paste(fr, E.icon("\U0001F4A7", 360), W / 2, cy + 8 * math.sin(tl * 2.2), back(t / 0.45))
        paste(fr, pill("ACID" if out else "BASE", c0, size=48), W / 2, cy - 420, back((t - 0.2) / 0.4))
        for i in range(6):
            ang = math.pi * (0.1 + 0.16 * i) + (math.pi if i % 2 else 0)
            ang = i * math.pi / 3 + 0.4
            p = clamp((t - 0.6 - 0.18 * i) / 1.4)
            if p <= 0:
                continue
            r = 120 + 330 * ease_out(p) if out else 450 - 330 * ease_out(p)
            x, y = W / 2 + r * math.cos(ang), cy + r * math.sin(ang) * 0.85
            im = pill("H+", (255, 140, 40), size=44, padx=22, pady=8)
            paste(fr, im, x, y, 1.0, 1.0 if (out or p < 0.92) else 0.0)
        paste(fr, pill("RELEASES H+" if out else "ACCEPTS H+", YEL, fg=(30, 20, 60), size=54), W / 2, cy + 360, back((t - 1.2) / 0.4))
    elif mode == "litmus":
        a, b = (BLU, RED) if v.get("dir", "toRed") == "toRed" else (RED, BLU)
        u = (t - 0.9) / 0.9
        c = mix(a, b, u)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        e = back(t / 0.45)
        w2, h2 = 220 * e, 420 * e
        d.rounded_rectangle((W / 2 - w2, cy - 260 - h2 / 4, W / 2 + w2, cy + 160), 26, fill=c + (255,), outline=(255, 255, 255, 255), width=8)
        fr.alpha_composite(lay)
        paste(fr, E.icon("\U0001F4A7", 170), W / 2 + 30, cy - 330 + 90 * clamp((t - 0.3) / 0.6), back(t / 0.3), clamp(1.4 - (t - 0.9)))
        paste(fr, pill("LITMUS PAPER", (150, 90, 220), size=44), W / 2, cy + 250, back((t - 0.3) / 0.4))
        paste(fr, pill("BLUE  TO  RED" if a == BLU else "RED  TO  BLUE", c if u > 0.5 else a, size=56), W / 2, cy + 370, back((t - 1.4) / 0.4))
    elif mode == "ph":
        foc = v.get("focus")
        x0, x1, y = 90, W - 90, cy
        n = 15
        cw = (x1 - x0) / n
        for i in range(n):
            if i <= 7:
                c = mix(RED, GRN, i / 7)
            else:
                c = mix(GRN, BLU, (i - 7) / 7)
            e = back((t - 0.06 * i) / 0.35)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(lay).rounded_rectangle((x0 + cw * i + 3, y - 60 * e, x0 + cw * (i + 1) - 3, y + 60 * e), 12, fill=c + (255,))
            fr.alpha_composite(lay)
            if e > 0.3 and i in (0, 7, 14):
                paste(fr, E.txt(str(i), 54, (255, 255, 255), shadow=True), x0 + cw * (i + 0.5), y + 110, e)
        paste(fr, pill("ACID  0-6", RED, size=48), W * 0.27, y - 200, back((t - 1.0) / 0.4))
        paste(fr, pill("BASE  8-14", BLU, size=48), W * 0.73, y - 200, back((t - 1.3) / 0.4))
        paste(fr, pill("NEUTRAL 7", GRN, size=52), W / 2, y + 230, back((t - (0.6 if foc == 7 else 2.0)) / 0.4))
        if foc == 7:
            paste(fr, E.icon("\U0001F4A7", 220), W / 2, y + 400, back((t - 1.0) / 0.45))
        else:
            paste(fr, pill("7 = NEUTRAL", YEL, fg=(30, 20, 60), size=56), W / 2, y + 420, back((t - 3.0) / 0.4))


E.VIS["ab"] = V_ab

if __name__ == "__main__":
    E.main()
