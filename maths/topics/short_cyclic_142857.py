"""Voice-less short: the cyclic number 142857. Checked in Python: 142857 x 2..6 = 285714, 428571, 571428, 714285, 857142
(same six digits rotated); x7 = 999999; x8 = 1142856 (1 + 142856 = 142857)."""
from maths.engine import WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET
HEADING, HCOL, SUB = "Beauty Of Numbers", ORANGE, "The cyclic number"
DURATION, Q_AT = 22.0, 17.0
BPM, ROOT, SEED = 112, 57, 1  # A minor
SCALE = [0, 3, 5, 7, 10, 12, 15]
CHORDS, MINOR = [0, -4, -2, -5], [True, False, False, False]  # Am F G E-ish (F=-4 => F, G=-2 => G, -5 => E)
def _r(k, res, col, t, y):
    return ([("142857", WHITE), (f" × {k} = ", DIM), (str(res), col)], t, 84, y)
ROWS = [_r(2, 285714, CYAN, 1.2, 640), _r(3, 428571, GREEN, 3.0, 790), _r(4, 571428, PINK, 4.8, 940),
        _r(5, 714285, VIOLET, 6.6, 1090), _r(6, 857142, CYAN, 8.4, 1240)]
REVEAL = ([("142857", WHITE), (" × 7 = ", DIM), ("999999", YELLOW)], 12.0, 96, 1420)
QUESTION = "142857 × 8 = ?"
END = "Follow @srj_edu_app"
YT_TITLE = "142857: the number that never changes its digits ✨ #shorts"
CAPTION = ("142857 × 2, ×3, ×4, ×5, ×6 all give the SAME six digits, just rotated. And × 7? 999999! 🤯\n"
           "Now try 142857 × 8 and tell us what you get 👇\n"
           "❤️ Like · 🔁 Share · ➕ Follow @srj_edu_app")
HASHTAGS = "#maths #mathematics #numbers #beautyofnumbers #mathtricks #learnontiktok #shorts #reels #srjedu"
