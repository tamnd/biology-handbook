"""F9, Chapter 9: the 480 descendants on one side of Goddard's chart, one dot for each person. 143 got the label, 46 were
called normal, and 291 were unknown or doubtful [@goddard1912].
"""

from _f9_09 import CODE, w, words  # noqa: F401
from bhb.figlib import figure

COLS, ROWS = 24, 20
LABEL, NORMAL, TOTAL = 143, 46, 480


@figure("f9-09-counted-people", size=(w(0.95), 3.1), aspect="equal",
        alt="A grid of 480 dots, 24 in a row, one dot for each person. The first 143 dots are solid: they got the "
            "label. The next 46 are light and filled: called normal. The last 291 are empty circles: unknown or "
            "doubtful. The empty circles fill more than half of the grid.")
def dots(c):
    s = 0.27
    for i in range(TOTAL):
        x, y = (i % COLS) * s, -(i // COLS) * s
        if i < LABEL:
            c.circle((x, y), 0.095, color="ink", width=0.5, fill="ink")
        elif i < LABEL + NORMAL:
            c.circle((x, y), 0.095, color="muted", width=0.5, fill="muted")
        else:
            c.circle((x, y), 0.095, color="accent", width=0.7, fill="white")
    x = COLS * s + 0.35
    for y, color, fill, lines in ((-0.67, "ink", "ink", ("143 people", "with the label")),
                                  (-1.75, "muted", "muted", ("46 people", "called normal")),
                                  (-3.5, "accent", "white", ("291 people", "unknown or", "doubtful"))):
        c.circle((x, y), 0.13, color=color, width=0.8, fill=fill)
        words(c, x + 0.35, y, lines, pos="right")
