"""Voice + Malayalam variant of the locked template (maths/template.py is untouched).
Same layout: handle y150, TAG y215, captions y1500 (1420 on the end card), wow flash, end card, progress bar,
0.4 s fade. All text except the @srj_edu_app handle and numbers is Malayalam (Pango-quality shaping via mltext)."""
from maths.engine import W, WHITE, DIM, YELLOW, SANS, prog, ease, ease_out
from maths.mltext import mtext

HANDLE_Y, TAG_Y, CAPTION_Y, END_CAPTION_Y = 150, 215, 1500, 1420


def win(t, a, b, f=0.25):
    return ease(prog(t, a, f)) * (1 - ease(prog(t, b - f, f)))


def frame(r, topic, t):
    r.set_camera()
    if hasattr(topic, "camera"):
        topic.camera(r, t)
    r.background(t)
    topic.scene(r, t)
    r.set_camera()
    mtext(r, topic.TAG, W / 2, TAG_Y, 34, DIM, 0.75)
    if t >= topic.WOW_AT:
        r.flash(0.55 * (1 - ease_out(prog(t, topic.WOW_AT, 0.5))))
    for s, a, b in topic.CAPTIONS:
        tt = (a + b) / 2 if (t < 0.001 and a <= 0.05) else t
        al = win(tt, a, b, 0.25)
        if al > 0:
            rise = (1 - ease_out(prog(tt, a, 0.35))) * 18
            y = END_CAPTION_Y if a >= topic.QUESTION_AT else CAPTION_Y
            mtext(r, s, W / 2, y + rise, 48, WHITE, al, maxw=960, lh=1.25)
    qa = topic.QUESTION_AT
    if t >= qa:
        a = ease(prog(t, qa, 0.5))
        mtext(r, "ഇനി നിങ്ങളുടെ ഊഴം", W / 2, 1060, 40, DIM, a)
        r.glow(W / 2, 1170, 300, YELLOW, 0.12 * a)
        mtext(r, topic.QUESTION, W / 2, 1170, 60, YELLOW, a, maxw=940)
    r.chrome(t, topic.DURATION)
    if t > topic.DURATION - 0.4:
        r.ctx.set_source_rgba(0, 0, 0, prog(t, topic.DURATION - 0.4, 0.4)); r.ctx.paint()
