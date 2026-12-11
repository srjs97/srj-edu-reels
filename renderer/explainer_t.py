"""Extra visuals 'light' (rays through clear/frosted glass) and 'outro1' (single follow CTA) for transparent vs translucent.
usage: explainer_t.py spec.json out_silent.mp4 cues.json
"""
import os, sys, math, random
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(__file__))
import explainer as E

W, H = E.W, E.H
clamp, ease_out, back, paste, pill = E.clamp, E.ease_out, E.back, E.paste, E.pill
YEL = (255, 225, 80)
CLEARC = (120, 200, 255)
FROST = (230, 240, 250)


def line_to(d, p0, p1, p, c, w=9):
    p = clamp(p)
    if p <= 0:
        return
    d.line((p0[0], p0[1], p0[0] + (p1[0] - p0[0]) * p, p0[1] + (p1[1] - p0[1]) * p), fill=c, width=w)


def panel(fr, cy, mode, t, kind, small=False):
    px0, px1 = 500, 580
    ph = 150 if small else 220
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    offs = [-0.55, -0.18, 0.18, 0.55]
    offs = [o * ph for o in offs]
    p1 = ease_out(t / 0.8)
    p2 = ease_out((t - 0.8) / 1.0)
    rnd = random.Random(7)
    for o in offs:
        line_to(d, (170, cy + o), (px0, cy + o), p1, YEL + (255,))
        if mode == "clear":
            line_to(d, (px1, cy + o), (870, cy + o), p2, YEL + (255,))
        else:
            for k in range(3):
                ang = rnd.uniform(-0.75, 0.75)
                L = rnd.uniform(220, 330)
                line_to(d, (px1, cy + o), (px1 + L * math.cos(ang), cy + o + L * math.sin(ang)), p2, YEL + (150,), 6)
    fr.alpha_composite(lay)
    # pane
    pane = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pane)
    box = (px0, cy - ph * 0.8, px1, cy + ph * 0.8)
    if mode == "clear":
        pd.rounded_rectangle(box, 10, fill=CLEARC + (110,), outline=(255, 255, 255, 255), width=6)
    else:
        pd.rounded_rectangle(box, 10, fill=FROST + (200,), outline=(255, 255, 255, 255), width=6)
        r2 = random.Random(3)
        for _ in range(60):
            x = r2.uniform(px0 + 8, px1 - 8); y = r2.uniform(box[1] + 8, box[3] - 8)
            pd.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 255, 255, 255))
    fr.alpha_composite(pane)
    # lamp
    paste(fr, E.icon("🔦", 150 if small else 190), 95, cy, back(t / 0.4), rot=-90 if False else 0)
    # object behind the pane
    sz = 150 if small else 200
    im = E.icon("🌳", sz)
    if mode != "clear":
        im = im.filter(ImageFilter.GaussianBlur(14))
    paste(fr, im, 930, cy, back((t - 1.4) / 0.4))


def V_light(fr, v, tl, kind, ent):
    t = tl + ent
    mode = v.get("mode", "clear")
    if mode == "both":
        panel(fr, 700, "clear", t, kind, True)
        panel(fr, 1130, "frost", t, kind, True)
        paste(fr, pill("WINDOW GLASS", (30, 150, 100), size=36), 300, 560, ease_out(t / 0.4))
        paste(fr, pill("BATHROOM GLASS", (240, 110, 60), size=36), 330, 985, ease_out((t - 0.3) / 0.4))
    else:
        panel(fr, 900, mode, t, kind)
        lab = "LIGHT GOES STRAIGHT" if mode == "clear" else "LIGHT SCATTERS"
        paste(fr, pill(lab, (30, 150, 100) if mode == "clear" else (240, 110, 60), size=48), W / 2, 640, back((t - 0.2) / 0.4))


def V_outro1(fr, v, tl, kind, ent):
    t = tl + ent
    paste(fr, E.txt("SRJ", 190, E.WHITE, shadow=True), W / 2, 600, back(t / 0.45))
    paste(fr, E.txt("EDU APP", 110, E.TEAL, shadow=True), W / 2, 760, back((t - 0.15) / 0.45))
    paste(fr, pill("FOLLOW", E.GREEN, size=70, padx=60), W / 2, 980, back((t - 0.6) / 0.4) * (1 + 0.06 * abs(math.sin(t * 4))))


E.VIS.update({"light": V_light, "outro1": V_outro1})

if __name__ == "__main__":
    E.main()
