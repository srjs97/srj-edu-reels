"""Extra visuals for the explainer renderer (series / parallel circuits with bulbs, failing bulb, current dots).
Same usage as explainer.py; only registers extra visual types, then runs explainer.main().
usage: explainer_c.py spec.json out_silent.mp4 cues.json   (FRAMES=1,5.5 renders PNGs only)
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import explainer as E

W, H = E.W, E.H
clamp, ease_out, back, paste, pill, txt = E.clamp, E.ease_out, E.back, E.paste, E.pill, E.txt
WIRE = (215, 140, 75)
CUR = (255, 235, 90)
SER = (255, 150, 30)
PAR = (60, 150, 255)


def seg_dots(d, p0, p1, t, on, a, r=9):
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    if L < 1 or not on:
        return
    sp = 80.0
    off = (t * 120) % sp
    n = int(L // sp) + 1
    for k in range(n + 1):
        s = k * sp + off - sp
        if 0 <= s <= L:
            x = p0[0] + (p1[0] - p0[0]) * s / L
            y = p0[1] + (p1[1] - p0[1]) * s / L
            d.ellipse((x - r, y - r, x + r, y + r), fill=CUR + (int(255 * a),), outline=(255, 255, 255, int(200 * a)), width=2)


def bulb(fr, d, x, y, r, lit, a, t, kind):
    if lit:
        paste(fr, E.glow(int(r * 1.9), (255, 210, 90), 150), x, y, a)
    lay = ImageDraw.Draw(fr)
    glass = (255, 236, 120, int(255 * a)) if lit else (95, 98, 120, int(255 * a))
    ol = (255, 255, 255, int(240 * a)) if lit else (200, 205, 225, int(230 * a))
    d.ellipse((x - r, y - r, x + r, y + r), fill=glass, outline=ol, width=6)
    # filament
    fc = (255, 140, 30, int(255 * a)) if lit else (50, 50, 60, int(255 * a))
    d.line((x - r * 0.4, y + r * 0.25, x - r * 0.15, y - r * 0.2, x + r * 0.15, y + r * 0.25, x + r * 0.4, y - r * 0.2), fill=fc, width=5)
    d.rounded_rectangle((x - r * 0.45, y + r * 0.95, x + r * 0.45, y + r * 1.35), 8, fill=(150, 155, 175, int(255 * a)), outline=ol, width=4)


def battery(d, x, y, a, vertical=True, s=1.0):
    h1, h2 = 60 * s, 34 * s
    d.line((x - h1, y - 20 * s, x + h1, y - 20 * s), fill=(255, 255, 255, int(255 * a)), width=int(12 * s))
    d.line((x - h2, y + 20 * s, x + h2, y + 20 * s), fill=(255, 255, 255, int(255 * a)), width=int(12 * s))
    d.text((x + h1 + 10, y - 44 * s), "+", fill=(255, 120, 120, int(255 * a)))


def draw_circuit(fr, mode, cx, cy, w, h, t, fail, a, kind):
    """mode series|parallel; fail = None or (index, time)."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    BC = (255, 255, 255) if kind == 'dark' else (60, 40, 90)
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    r = max(30, int(w * 0.075))
    wd = max(8, int(w * 0.016))
    failed = fail is not None and t >= fail[1]
    fi = fail[0] if fail else -1
    xs = [x0 + w * (i + 1) / 4 for i in range(3)]
    batt_y = cy
    if mode == "series":
        # loop: top wire has bulbs, left side battery
        broken = failed
        pts = [(x0, y1), (x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        for i in range(4):
            d.line((pts[i], pts[i + 1]), fill=WIRE + (int(255 * a),), width=wd)
        # battery on left wire (cover wire)
        d.rectangle((x0 - 8, batt_y - 40, x0 + 8, batt_y + 40), fill=(22, 18, 55, 255) if kind == "dark" else (253, 232, 208, 255))
        d.line((x0 - 46, batt_y - 14, x0 + 46, batt_y - 14), fill=BC + (int(255 * a),), width=12)
        d.line((x0 - 26, batt_y + 16, x0 + 26, batt_y + 16), fill=BC + (int(255 * a),), width=12)
        # gap at failed bulb: dark patch is the bulb itself; wires broken look via no dots
        on = not broken
        segs = [((x0, y1), (x0, y0)), ((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1))]
        for p0, p1 in segs:
            seg_dots(d, p0, p1, t, on, a)
        for i, bx in enumerate(xs):
            lit = not broken
            d.rectangle((bx - r - 6, y0 - r - 6, bx + r + 6, y0 + r + 6), fill=(22, 18, 55, 255) if kind == "dark" else (253, 232, 208, 255))
            bulb(fr, d, bx, y0, r, lit, a, t, kind)
    else:
        for i, bx in enumerate(xs):
            pass
        # rails
        d.line((x0, y0, x1, y0), fill=WIRE + (int(255 * a),), width=wd)
        d.line((x0, y1, x1, y1), fill=WIRE + (int(255 * a),), width=wd)
        d.line((x0, y0, x0, y1), fill=WIRE + (int(255 * a),), width=wd)
        d.rectangle((x0 - 8, batt_y - 40, x0 + 8, batt_y + 40), fill=(22, 18, 55, 255) if kind == "dark" else (253, 232, 208, 255))
        d.line((x0 - 46, batt_y - 14, x0 + 46, batt_y - 14), fill=BC + (int(255 * a),), width=12)
        d.line((x0 - 26, batt_y + 16, x0 + 26, batt_y + 16), fill=BC + (int(255 * a),), width=12)
        seg_dots(d, (x0, y1), (x0, y0), t, True, a)
        for i, bx in enumerate(xs):
            ok = not (failed and i == fi)
            d.line((bx, y0, bx, y1), fill=WIRE + (int(255 * a),), width=wd)
            seg_dots(d, (bx, y0), (bx, y1), t, ok, a)
        seg_dots(d, (x0, y0), (x1, y0), t, True, a)
        seg_dots(d, (x1, y1), (x0, y1), t, True, a)
        for i, bx in enumerate(xs):
            ok = not (failed and i == fi)
            d.rectangle((bx - r - 6, cy - r - 6, bx + r + 6, cy + r + 6), fill=(22, 18, 55, 255) if kind == "dark" else (253, 232, 208, 255))
            bulb(fr, d, bx, cy, r, ok, a, t, kind)
    fr.alpha_composite(lay)
    return xs, r


def V_circ(fr, v, tl, kind, ent):
    t = tl + ent
    mode = v.get("mode", "series")
    e = ease_out(t / 0.4)
    fail = (v.get("failIdx", 1), v["failAt"]) if "failAt" in v else None
    if mode == "both":
        # series left, parallel right (smaller)
        cy = v.get("y", 860)
        draw_circuit(fr, "series", 285, cy, 420, 300, t, fail, e, kind)
        draw_circuit(fr, "parallel", 795, cy, 420, 300, t, fail, e, kind)
        paste(fr, pill("SERIES", SER, size=42), 285, cy - 250, back((t - 0.2) / 0.4))
        paste(fr, pill("PARALLEL", PAR, size=42), 795, cy - 250, back((t - 0.3) / 0.4))
    else:
        cy = v.get("y", 880)
        xs, r = draw_circuit(fr, mode, W / 2 + 20, cy, 760, 460 if mode == "parallel" else 400, t, fail, e, kind)
        c = SER if mode == "series" else PAR
        paste(fr, pill(("SERIES CIRCUIT" if mode == "series" else "PARALLEL CIRCUIT"), c, size=44), W / 2, cy - 330, back((t - 0.2) / 0.4))
        if v.get("showV"):
            for i, bx in enumerate(xs):
                paste(fr, pill("SAME V", (255, 196, 40), E.DARK_INK, size=34), bx, cy + 330 if False else cy + 150, back((t - 0.5 - 0.25 * i) / 0.4))
    if v.get("tag"):
        paste(fr, pill(v["tag"], col_of(v.get("tagCol")), size=44), W / 2, v.get("tagY", 1250), back((t - v.get("tagAt", 1.0)) / 0.4))


def col_of(c):
    return tuple(c) if c else (255, 196, 40)


E.VIS.update({"circ": V_circ})

if __name__ == "__main__":
    E.main()
