"""E1, Chapter 8, fig:e1-08-history-strip (01-what-the-word-claims.md). What the word adaptation claims, in the four
steps of mech:e1-08-history: 20 dots in each panel, each dot one pair of gulls. The numbers are made up."""

from _e1_08 import CODE, w  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:e1-08-history

W, H = 2.5, 0.98


def pairs(c, filled, crossed=()):
    """Twenty pairs in two rows of ten; the first `filled` carry the shell away, and those in crossed were found."""
    c.view(0, W, 0, H)
    for k in range(20):
        x, y = 0.2 + 0.232 * (k // 2), 0.84 - 0.26 * (k % 2)
        c.circle((x, y), 0.075, color="accent" if k < filled else "ink", width=1.0, fill="accent" if k < filled else "white")
        if k in crossed:
            for m in (1, -1):
                c.segment((x - 0.11, y - 0.11 * m), (x + 0.11, y + 0.11 * m), color="ink", width=1.3)


@figure("e1-08-history-strip", size=(w(1), 2.75), panels=PANELS, cols=2,
        alt="Four panels of 20 dots, each dot one pair of gulls. First 4 filled and 16 open; then 8 of the open dots"
            " crossed out; then 8 filled and 12 open; then 19 filled and 1 open. Filled carries the shell away, open"
            " leaves the shell, a cross means found by a crow.")
def history_strip(a, b, d, e):
    pairs(a, 4)
    a.circle((0.2, 0.28), 0.075, color="accent", width=1.0, fill="accent")
    a.text((0.32, 0.28), "\\strut carries the shell away", pos="right")
    a.circle((0.2, 0.08), 0.075, color="ink", width=1.0, fill="white")
    a.text((0.32, 0.08), "\\strut leaves the shell", pos="right")
    a.caption = "the pairs differ"
    pairs(b, 4, crossed=(5, 6, 8, 11, 13, 14, 16, 19))
    b.circle((0.2, 0.28), 0.075, color="ink", width=1.0, fill="white")
    for m in (1, -1):
        b.segment((0.09, 0.28 - 0.11 * m), (0.31, 0.28 + 0.11 * m), color="ink", width=1.3)
    b.text((0.36, 0.28), "\\strut found by a crow", pos="right")
    b.caption = "crows find nests"
    pairs(d, 8)
    d.caption = "the next generation"
    pairs(e, 19)
    e.caption = "many generations later"
