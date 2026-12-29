"""F6, Chapter 12, fig:f6-12-grid-memory (02-gliders-on-the-grid.md). A slice of slices drawn as boxes."""

from _f6_12 import LIVE, code, say, small, square, w
from bhb.figlib import figure, tint

W, H = w(1), 2.86
S, ROWS = 0.33, [".#...", "..#..", "###..", "....."]


@figure("f6-12-grid-memory", size=(W, H), aspect="equal",
        alt="A small box named g points to a column of four boxes with the numbers 0 to 3. Each of them points to"
            " its own row of five boxes, some of them dark. The box in row 1 and column 2 has a frame and the "
            "name g[1][2].")
def memory(c):
    c.view(0, W, 0, H)
    top, dy, x0 = 2.16, 0.52, 2.30
    small(c, 0.18, 1.24, 0.34, 0.27, "g", to=(1.14, 1.375))
    for r, text in enumerate(ROWS):
        y = top - r * dy
        c.rounded_rect(1.18, y - dy / 2 + 0.02, 1.52, y + dy / 2 - 0.02, 0.04, fill=tint("water", 0.85), color="ink", width=0.9)
        say(c, 1.02, y, str(r), color="muted")
        c.arrow((1.40, y), (x0 - 0.04, y), width=1.0)
        for k, ch in enumerate(text):
            square(c, x0 + k * S, y - S / 2, S, fill=LIVE if ch == "#" else "white", color="ink", width=0.9)
    for k in range(5):
        say(c, x0 + (k + 0.5) * S, top - 3 * dy - S / 2 - 0.14, str(k), color="muted")
    y = top - dy
    square(c, x0 + 2 * S, y - S / 2, S, fill=None, color="accent", width=2.4)
    c.path([(x0 + 5 * S + 0.12, y), (x0 + 3 * S + 0.03, y)], color="accent", width=1.0)
    code(c, x0 + 5 * S + 0.16, y, "g[1][2]", pos="right", color="accent")
    say(c, 1.35, 2.68, "four small boxes")
    say(c, x0 + 2.5 * S, 2.68, "four rows of five squares")
