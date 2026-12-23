"""Visual 'df' (distillation vs filtration), 3D-style shaded glassware. Reuses outro1.
modes: filter (funnel; sand caught, salt passes), still (flask boil -> tube -> cooled beaker)
usage: explainer_df.py spec.json out_silent.mp4 cues.json
"""
import os, sys, math
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import explainer as E
import explainer_m as M  # registers 'outro1'

W, H = E.W, E.H
clamp, ease_out, back, paste, pill = E.clamp, E.ease_out, E.back, E.paste, E.pill
YEL = (255, 210, 60); RED = (230, 80, 70); BLU = (70, 150, 255)


def cyl(d, cx, top, bot, w, col, ry=22):
    """3D cylinder with shaded body and elliptical top/bottom."""
    n = 14
    for i in range(n):
        k = i / (n - 1)
        sh = 0.55 + 0.45 * math.sin(math.pi * (0.15 + 0.7 * (1 - k)))
        c = tuple(int(min(255, x * sh + 40 * (1 - abs(k - 0.3) * 2 if abs(k - .3) < .5 else 0))) for x in col)
        x0 = cx - w / 2 + w * i / n
        d.rectangle((x0, top, x0 + w / n + 1, bot), fill=c + (255,))
    d.ellipse((cx - w / 2, bot - ry, cx + w / 2, bot + ry), fill=tuple(int(x * .6) for x in col) + (255,))
    # redraw body bottom curve cover
    for i in range(n):
        k = i / (n - 1)
        sh = 0.55 + 0.45 * math.sin(math.pi * (0.15 + 0.7 * (1 - k)))
        c = tuple(int(x * sh) for x in col)
        x0 = cx - w / 2 + w * i / n
        d.rectangle((x0, top, x0 + w / n + 1, bot), fill=c + (255,))
    d.pieslice((cx - w / 2, bot - ry, cx + w / 2, bot + ry), 0, 180, fill=tuple(int(x * .7) for x in col) + (255,))
    d.ellipse((cx - w / 2, top - ry, cx + w / 2, top + ry), fill=tuple(min(255, int(x * 1.15) + 25) for x in col) + (255,), outline=(255, 255, 255, 200), width=4)


def beaker(fr, cx, top, bot, w, liquid, level, t=0.0):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ry = 24
    # shadow
    d.ellipse((cx - w / 2 - 20, bot - 10, cx + w / 2 + 20, bot + 50), fill=(0, 0, 0, 70))
    d.rectangle((cx - w / 2, top, cx + w / 2, bot), fill=(225, 240, 255, 70))
    if level > 0.01:
        ly = bot - (bot - top - 30) * level
        d.rectangle((cx - w / 2 + 6, ly, cx + w / 2 - 6, bot), fill=liquid + (200,))
        d.ellipse((cx - w / 2 + 6, ly - ry * .7, cx + w / 2 - 6, ly + ry * .7), fill=tuple(min(255, x + 40) for x in liquid) + (230,))
    d.ellipse((cx - w / 2, bot - ry, cx + w / 2, bot + ry), fill=(225, 240, 255, 90), outline=(255, 255, 255, 180), width=4)
    d.line((cx - w / 2, top, cx - w / 2, bot), fill=(255, 255, 255, 200), width=6)
    d.line((cx + w / 2, top, cx + w / 2, bot), fill=(255, 255, 255, 200), width=6)
    d.ellipse((cx - w / 2, top - ry, cx + w / 2, top + ry), outline=(255, 255, 255, 230), width=6)
    d.line((cx - w / 2 + 22, top + 30, cx - w / 2 + 22, bot - 40), fill=(255, 255, 255, 140), width=10)
    fr.alpha_composite(lay)


def V_df(fr, v, tl, kind, ent):
    t = tl + ent
    mode = v["mode"]
    cy = v.get("y", 830)
    if mode == "filter":
        e = back(t / 0.45)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        cx = W / 2
        ft, fb = cy - 330, cy - 30  # funnel top / neck
        d.ellipse((cx - 150, cy + 330, cx + 150, cy + 375), fill=(0, 0, 0, 70))
        # funnel cone, shaded halves
        d.polygon([(cx - 270, ft), (cx + 270, ft), (cx + 40, fb), (cx - 40, fb)], fill=(205, 225, 245, 120))
        d.polygon([(cx, ft), (cx + 270, ft), (cx + 40, fb), (cx, fb)], fill=(170, 195, 225, 90))
        d.polygon([(cx - 205, ft + 70), (cx + 205, ft + 70), (cx + 5, ft + 230), (cx - 5, ft + 230)], fill=(250, 240, 210, 190))  # filter paper
        d.ellipse((cx - 270, ft - 30, cx + 270, ft + 30), outline=(255, 255, 255, 240), width=7, fill=(190, 215, 245, 90))
        d.rectangle((cx - 40, fb, cx + 40, fb + 80), fill=(190, 215, 245, 140))
        fr.alpha_composite(lay)
        beaker(fr, cx, cy + 150, cy + 340, 330, (120, 190, 255), clamp((t - 1.0) / 6.0) * 0.55 if v.get("salt") else clamp((t - 1.0) / 6.0) * 0.55)
        # particles: sand (brown, big) stops at paper; salt (white, small) passes
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for i in range(10):
            p = (tl * 0.45 + i / 10.0) % 1.0
            x = cx + (i - 4.5) * 34 + 14 * math.sin(i * 3.1 + tl * 2)
            if v.get("sand", True):
                y = ft - 190 + p * 330
                y = min(y, ft + 100 + 10 * math.sin(i))
                r = 17
                d.ellipse((x - r, y - r, x + r, y + r), fill=(150, 100, 55, 255), outline=(90, 55, 25, 255), width=3)
                d.ellipse((x - r + 5, y - r + 5, x - 3, y - 3), fill=(210, 170, 120, 255))
        for i in range(8):
            p = (tl * 0.55 + i / 8.0) % 1.0
            x = cx + (i - 3.5) * 8 + 6 * math.sin(i + tl * 3)
            y = ft + 40 + p * 560
            if v.get("salt", True):
                x = cx + (x - cx) * max(0.05, 1 - p) if y > fb else x
                d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(255, 255, 255, 255), outline=(120, 170, 255, 255), width=3)
        fr.alpha_composite(lay)
        if v.get("sand", True): paste(fr, pill("SAND CAUGHT", (150, 100, 55), size=44), cx - 300, cy - 400, back((t - 0.3) / 0.4))
        if v.get("salt", True): paste(fr, pill("SALT PASSES", BLU, size=44), cx + 300, cy + 60, back((t - 0.9) / 0.4))
    elif mode == "still":
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        fx, fy = 290, cy + 40
        # burner
        d.ellipse((fx - 120, fy + 250, fx + 120, fy + 300), fill=(0, 0, 0, 80))
        d.rectangle((fx - 70, fy + 215, fx + 70, fy + 265), fill=(90, 90, 105, 255))
        for k in range(5):
            fl = 22 + 12 * math.sin(tl * 9 + k * 1.7)
            d.polygon([(fx - 50 + k * 25, fy + 215), (fx - 38 + k * 25, fy + 215 - fl - 20), (fx - 26 + k * 25, fy + 215)], fill=(255, 150 + k * 10, 40, 255))
        # round flask: shaded sphere + neck
        d.rectangle((fx - 35, fy - 230, fx + 35, fy - 90), fill=(215, 232, 250, 200), outline=(255, 255, 255, 220), width=5)
        for r in range(150, 0, -6):
            k = r / 150
            c = (int(120 + 90 * (1 - k)), int(180 + 60 * (1 - k)), 255)
            d.ellipse((fx - 25 - r * .85 + 40 * (1 - k), fy + 60 - r * .85 + 30 * (1 - k) - 10, fx - 25 + r * .85 + 40 * (1 - k), fy + 60 + r * .85 + 30 * (1 - k) - 10), fill=c + (235,))
        d.ellipse((fx - 150, fy - 90, fx + 150, fy + 210), outline=(255, 255, 255, 230), width=6)
        # tube
        d.line((fx, fy - 215, fx, fy - 270, 760, fy - 270, 760, fy - 140), fill=(215, 232, 250, 255), width=30, joint="curve")
        fr.alpha_composite(lay)
        # bubbles + steam
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for i in range(6):
            p = (tl * 0.6 + i / 6.0) % 1.0
            d.ellipse((fx - 80 + i * 30, fy + 130 - 90 * p, fx - 62 + i * 30, fy + 148 - 90 * p), outline=(255, 255, 255, int(220 * (1 - p))), width=3)
        for i in range(7):
            p = (tl * 0.5 + i / 7.0) % 1.0
            x = fx + (760 - fx) * clamp(p * 1.6) if p < 0.6 else 760
            y = fy - 270 if p < 0.6 else fy - 270 + (p - 0.6) / 0.4 * 130
            paste(fr, E.glow(22, (235, 242, 255), 170), x, y, 1.0, clamp(min(p * 5, 1.0)))
        for i in range(5):
            p = (tl * 0.5 + i / 5.0) % 1.0
            paste(fr, E.glow(26 + int(24 * p), (235, 242, 255), 130), fx + 18 * math.sin(i * 2 + tl * 2), fy - 100 - 150 * p, 1.0, clamp(min(p * 4, (1 - p) * 2)))
        fr.alpha_composite(lay)
        # collection beaker (pure water), cooling jacket glow
        beaker(fr, 760, fy - 30, fy + 260, 250, (150, 225, 255), clamp((t - 1.2) / 6.0) * 0.5)
        paste(fr, E.glow(60, (120, 200, 255), 90), 760, fy - 205, 1.0, 0.8)
        paste(fr, pill("SALT STAYS BEHIND", (130, 90, 70), size=40), fx, cy + 400, back((t - 0.5) / 0.4))
        paste(fr, pill("PURE WATER", BLU, size=40), 760, cy + 400, back((t - 1.2) / 0.4))
        paste(fr, pill("COOL STEAM", YEL, fg=(30, 20, 60), size=40), 760, fy - 330, back((t - 0.8) / 0.4))


E.VIS["df"] = V_df

if __name__ == "__main__":
    E.main()
