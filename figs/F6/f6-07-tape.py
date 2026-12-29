"""F6, Chapter 7, fig:f6-07-tape. The same letters as one strip and as lines, with the frame of the scanner."""

from _f6_07 import code, head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.55
LINES = ["plant,day", "A,3", "A,6"]
S = 0.252


def strip(c, x, y, words, end=True):
    """A row of small boxes, one for each letter, and a dark box for the end of the line. Gives back the right edge."""
    for i, letter in enumerate(words):
        c.polygon([(x + i * S, y), (x + (i + 1) * S, y), (x + (i + 1) * S, y + S), (x + i * S, y + S)], fill="white", color="muted", width=0.7)
        code(c, x + (i + 0.5) * S, y + S / 2, letter)
    x += len(words) * S
    if end:
        c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], fill=tint("ink", 0.25), color="ink", width=0.7)
        x += S
    return x


@figure("f6-07-tape", size=(W, H), aspect="equal",
        alt="At the top the file is one long strip of letters, with a dark box at each line end. Below it the "
            "same letters stand in three lines, plant and day, A and 3, A and 6. A frame lies on the second line, "
            "and a box with the name lines holds the number 2.")
def tape(c):
    c.view(0, W, 0.17, 0.17 + H)
    head(c, 0.02, 2.58, "the file", pos="right")
    x = 0.02
    for words in LINES:
        x = strip(c, x, 2.16, words)
    c.polygon([(3.02, 2.50), (3.02 + 0.8 * S, 2.50), (3.02 + 0.8 * S, 2.50 + 0.8 * S), (3.02, 2.50 + 0.8 * S)], fill=tint("ink", 0.25), color="ink", width=0.7)
    say(c, 3.30, 2.60, "the end of a line", pos="right")
    head(c, 0.02, 1.72, "line by line", pos="right")
    y = [1.28, 0.80, 0.32]
    for v, words in zip(y, LINES):
        strip(c, 0.40, v, words)
    c.rounded_rect(0.32, y[1] - 0.08, 0.40 + 4 * S + 0.08, y[1] + S + 0.08, 0.05, fill=None, color="accent", width=1.8)
    c.arrow((0.18, y[1] + S / 2), (0.18, y[2] + S / 2), color="accent", width=1.6)
    say(c, 1.68, y[1] + S / 2, "the line of this turn", pos="right", color="accent")
    # the box of the memory
    code(c, 4.32, 1.31, "lines")
    c.polygon([(3.97, 0.78), (4.67, 0.78), (4.67, 1.16), (3.97, 1.16)], fill="white", color="ink", width=1.2)
    code(c, 4.32, 0.97, "2")
