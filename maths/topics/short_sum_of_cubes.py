"""Voice-less short: sum of cubes = square of the sum. Checked in Python: 1,9,36,100,225 = 1^2,3^2,6^2,10^2,15^2;
1+2+3+4+5 = 15, 15^2 = 225; 1^3+...+10^3 = 3025 = 55^2."""
from maths.engine import WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET
HEADING, HCOL, SUB = "Magic Of Maths", CYAN, "Cubes secretly make squares"
DURATION, Q_AT = 22.0, 17.0
BPM, ROOT, SEED = 120, 52, 2  # E minor
SCALE = [0, 2, 4, 7, 9, 12, 14]  # pentatonic-ish, brighter
CHORDS, MINOR = [0, 5, 7, 3], [True, False, False, False]
def _p(txt, res, sq, c1, c2, t, y):
    return ([(txt, WHITE), (f" = {res} = ", DIM), (sq, c2)], t, 74, y)
ROWS = [
    ([("1³", WHITE), (" = 1 = ", DIM), ("1²", GREEN)], 1.2, 74, 640),
    _p("1³+2³", 9, "3²", WHITE, PINK, 3.0, 790),
    _p("1³+2³+3³", 36, "6²", WHITE, ORANGE, 4.8, 940),
    _p("1³+2³+3³+4³", 100, "10²", WHITE, VIOLET, 6.6, 1090),
]
REVEAL = ([("1³+…+5³ = ", WHITE), ("15²", YELLOW), (" = 225", YELLOW)], 11.5, 84, 1300)
QUESTION = "1³+2³+…+10³ = ?"
END = "Follow @srj_edu_app"
YT_TITLE = "Add the cubes, get a perfect square 🤯 #shorts"
CAPTION = ("1³ + 2³ = 9 = 3². 1³ + 2³ + 3³ = 36 = 6². The sum of cubes is ALWAYS a perfect square: (1+2+3+…+n)² 🤯\n"
           "Can you find 1³ + 2³ + … + 10³? Comment your answer 👇\n"
           "❤️ Like · 🔁 Share · ➕ Follow @srj_edu_app")
HASHTAGS = "#maths #mathematics #numbers #mathmagic #mathtricks #patterns #shorts #reels #srjedu"
