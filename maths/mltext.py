"""Malayalam text for the cairo reel engine: Pillow + raqm shapes the text (conjuncts), result is blitted into cairo."""
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont
from maths.engine import W

FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSansMalayalam-Bold.ttf"
_fonts, _cache = {}, {}


def _font(size):
    k = round(size)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(FONT_BOLD, k, layout_engine=ImageFont.Layout.RAQM)
    return _fonts[k]


def wrap(s, size, maxw):
    f = _font(size)
    lines, cur = [], ""
    for w in s.split(" "):
        t = (cur + " " + w).strip()
        if cur and f.getlength(t) > maxw:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    return lines


def _surface(line, size, col):
    key = (line, round(size), tuple(round(c * 255) for c in col))
    if key in _cache:
        return _cache[key]
    f = _font(size)
    wd = int(f.getlength(line)) + 16
    ht = int(size * 1.9)
    mask = Image.new("L", (wd, ht), 0)
    ImageDraw.Draw(mask).text((8, int(size * 0.35)), line, font=f, fill=255)
    a = np.asarray(mask, dtype=np.float32) / 255
    arr = np.zeros((ht, wd, 4), np.uint8)
    for i, c in enumerate((col[2], col[1], col[0])):  # BGR premultiplied
        arr[..., i] = (a * c * 255).astype(np.uint8)
    arr[..., 3] = (a * 255).astype(np.uint8)
    buf = bytearray(arr.tobytes())
    surf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, wd, ht, wd * 4)
    _cache[key] = (surf, buf, wd, ht)
    return _cache[key]


def mtext(r, s, cx, cy, size, col=(1, 1, 1), alpha=1.0, maxw=940, lh=1.3):
    """Centre a (wrapped) Malayalam block at (cx, cy). Returns number of lines."""
    if alpha <= 0.001 or not s:
        return 0
    f = _font(size)
    lines = wrap(s, size, maxw)
    while len(lines) > 1 and max(f.getlength(l) for l in lines) > maxw * 1.02 and size > 30:
        size *= 0.94; f = _font(size); lines = wrap(s, size, maxw)
    c = r.ctx
    n = len(lines)
    y0 = cy - (n - 1) * size * lh / 2
    for i, line in enumerate(lines):
        surf, buf, wd, ht = _surface(line, size, col)
        x = cx - wd / 2
        y = y0 + i * size * lh - ht * 0.5 + size * 0.05
        c.set_source_surface(surf, x, y)
        c.paint_with_alpha(alpha)
    return n
