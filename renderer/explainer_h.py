"""Extra visual 'coll' for the explainer renderer (elastic vs inelastic collision). Registers it, then runs explainer.main().
usage: explainer_h.py spec.json out_silent.mp4 cues.json
"""
import os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import explainer as E

W, H = E.W, E.H
clamp, ease_out, back, paste, pill = E.clamp, E.ease_out, E.back, E.paste, E.pill
BLU = (70, 150, 255)
ORA = (255, 150, 30)
GRN = (30, 190, 120)
RED = (240, 70, 80)
GY = 960  # ground y


def ball(d, x, r, c):
    d.ellipse((x - r, GY - 2 * r, x + r, GY), fill=c, outline=(255, 255, 255), width=6)
    d.ellipse((x - r * 0.5, GY - 1.7 * r, x - r * 0.1, GY - 1.3 * r), fill=(255, 255, 255, 120))


def bar(d, x, base, hgt, c, w=130):
    d.rounded_rectangle((x, base - hgt, x + w, base), 18, fill=c, outline=(255, 255, 255), width=5)


def V_coll(fr, v, tl, kind, ent):
    t = tl + ent
    e = ease_out(t / 0.4)
    mode = v.get("mode", "elastic")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    fg = E.ink(kind)
    base = 1290
    if mode == "mom":
        # momentum bars: same before and after, for both collision types
        for gi, (lab, gx) in enumerate((("ELASTIC", 120), ("INELASTIC", 600))):
            for bi, (bl, bx) in enumerate((("BEFORE", gx), ("AFTER", gx + 170))):
                hh = 360 * ease_out((t - 0.2 - 0.25 * (bi + 2 * gi)) / 0.5)
                bar(d, bx, base, hh, GRN)
            fr.alpha_composite(lay)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            paste(fr, pill(lab, BLU if gi == 0 else ORA, size=40), gx + 150, 870, e)
        paste(fr, pill("TOTAL MOMENTUM = SAME", GRN, size=56), W / 2, 660, back((t - 0.2) / 0.4))
        paste(fr, pill("BEFORE", (90, 90, 120), size=32), 185, 1340, e)
        paste(fr, pill("AFTER", (90, 90, 120), size=32), 355, 1340, e)
        paste(fr, pill("BEFORE", (90, 90, 120), size=32), 665, 1340, e)
        paste(fr, pill("AFTER", (90, 90, 120), size=32), 835, 1340, e)
        return
    cyc = t % 4.2
    r = 85
    xa0, xb0, xhit = 170, 640, 555
    if mode == "elastic":
        if cyc < 1.3:
            xa = xa0 + (xhit - xa0) * (cyc / 1.3); xb = xb0
        else:
            u = clamp((cyc - 1.3) / 1.3)
            xa = xhit; xb = xb0 + (900 - xb0) * u
        ball(d, xa, r, BLU); ball(d, xb, r, ORA)
        after = cyc > 1.3
        ke_after = 1.0
    else:
        if cyc < 1.3:
            xa = xa0 + (xhit - xa0) * (cyc / 1.3); xb = xb0
            ball(d, xa, r, BLU); ball(d, xb, r, ORA)
        else:
            u = clamp((cyc - 1.3) / 1.6)
            sh = 40 * u
            xa = xhit + sh; xb = xb0 + sh
            ball(d, xa, r, RED); ball(d, xb, r, RED)
        after = cyc > 1.3
        ke_after = 0.5
    d.line((60, GY, W - 60, GY), fill=fg + (255,), width=8)
    fr.alpha_composite(lay)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    # energy bars
    bb = 1290
    bar(d, 330, bb, 260 * e, BLU)
    bar(d, 620, bb, (260 * ke_after if t > 1.4 else 260) * e, GRN if mode == "elastic" else RED)
    fr.alpha_composite(lay)
    paste(fr, pill("KE BEFORE", (90, 90, 120), size=32), 395, 1340, e)
    paste(fr, pill("KE AFTER", (90, 90, 120), size=32), 685, 1340, e)
    if mode == "elastic":
        paste(fr, pill("ENERGY SAVED", GRN, size=54), W / 2, 600, back((t - 0.2) / 0.4))
    else:
        paste(fr, pill("ENERGY LOST", RED, size=54), W / 2, 600, back((t - 0.2) / 0.4))
        if t > 1.5:
            a = back((t - 1.5) / 0.4)
            paste(fr, E.icon("🔥", 150), 400, 710, a)
            paste(fr, E.icon("🔊", 150), 560, 710, a)
            paste(fr, E.icon("💥", 150), 720, 710, a)


E.VIS.update({"coll": V_coll})

if __name__ == "__main__":
    E.main()
