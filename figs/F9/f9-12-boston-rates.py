"""F9, Chapter 12, fig:f9-12-boston-rates (02-boston-counts-its-dead.md). Deaths of every hundred people in Boylston's two groups."""

from _f9_12 import FAINT, head, rect, say, w
from bhb.figlib import figure

W, H = w(1), 2.95
CELL = 0.176
GROUPS = [(1.32, "smallpox in the usual way", 844, 5759, "844 of 5,759 people died"), (3.97, "inoculated", 6, 280, "6 of 280 people died")]


@figure("f9-12-boston-rates", size=(W, H), aspect="equal",
        alt="Two grids of 100 small squares, one square for each person of a hundred. Left, smallpox in the usual way: 14.7 squares are dark, for 844 deaths among 5,759 "
        "people. Right, inoculated: 2.1 squares are dark, for 6 deaths among 280 people.")
def boston_rates(c):
    c.view(0, W, 0, H)
    low = 0.56
    for mid, name, died, people, words in GROUPS:
        share = 100 * died / people
        x0 = mid - 5 * CELL
        for k in range(100):
            i, j = k % 10, 9 - k // 10
            x, y = x0 + i * CELL, low + j * CELL
            gap = 0.018
            rect(c, x + gap, y + gap, x + CELL - gap, y + CELL - gap, fill=FAINT, color=None)
            part = min(1.0, max(0.0, share - k))
            if part > 0:
                rect(c, x + gap, y + gap, x + gap + (CELL - 2 * gap) * part, y + CELL - gap, fill="accent", color=None)
            rect(c, x + gap, y + gap, x + CELL - gap, y + CELL - gap, color="muted", width=0.6)
        head(c, mid, H - 0.13, name)
        say(c, mid, H - 0.35, f"{share:.1f} of every 100")
        say(c, mid, 0.33, words)
    say(c, W / 2, 0.10, "one square: one person of a hundred", color="muted")
