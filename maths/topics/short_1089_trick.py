"""Voice-less short: the 1089 trick. Checked in Python: 532-235=297, 297+792=1089; 941-149=792, 792+297=1089;
853-358=495, 495+594=1089 (any 3-digit number whose first digit is at least 2 more than its last)."""
from maths.engine import WHITE, DIM, ORANGE, CYAN, PINK, YELLOW, GREEN, VIOLET
HEADING, HCOL, SUB = "Magic Of Numbers", PINK, "Pick any 3-digit number"
DURATION, Q_AT = 22.0, 17.0
BPM, ROOT, SEED = 104, 50, 7  # D major
SCALE = [0, 2, 4, 7, 9, 12, 14]
CHORDS, MINOR = [0, 7, 9, 5], [False, False, True, False]
ROWS = [
    ([("532", WHITE), (" − ", DIM), ("235", CYAN), (" = ", DIM), ("297", GREEN)], 1.2, 80, 640),
    ([("297", GREEN), (" + ", DIM), ("792", CYAN), (" = ", DIM), ("1089", YELLOW)], 3.4, 80, 790),
    ([("941", WHITE), (" − ", DIM), ("149", CYAN), (" = ", DIM), ("792", GREEN)], 6.0, 80, 1000),
    ([("792", GREEN), (" + ", DIM), ("297", CYAN), (" = ", DIM), ("1089", YELLOW)], 8.2, 80, 1150),
]
REVEAL = ([("Always ", DIM), ("1089", YELLOW)], 12.0, 120, 1380)
QUESTION = "Try 853: what do you get?"
END = "Follow @srj_edu_app"
YT_TITLE = "Pick any number, always get 1089 🤯 #shorts"
CAPTION = ("Pick a 3-digit number (first digit bigger than the last). Reverse it, subtract, then add the reverse of the answer. "
           "You ALWAYS get 1089! 🤯\n"
           "Try 853 and comment what you get 👇\n"
           "❤️ Like · 🔁 Share · ➕ Follow @srj_edu_app")
HASHTAGS = "#maths #mathematics #numbers #mathmagic #mathtricks #1089 #shorts #reels #srjedu"
