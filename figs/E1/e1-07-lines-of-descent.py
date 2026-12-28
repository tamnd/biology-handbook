"""E1, Chapter 7, fig:e1-07-lines-of-descent. Six gene copies through nine generations. Each row takes its parents at
random from the row above; the seed is one in which the lines of today join near the top, with one row of two."""

import random

from _e1_07 import CODE, bead, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(0.9), 3.55)
ROWS, WIDE = 9, 6


def draws(seed):
    """For each row after the first the parent of each copy, in order from left to right."""
    rng = random.Random(seed)
    return [sorted(rng.randrange(WIDE) for _ in range(WIDE)) for _ in range(ROWS - 1)]


def ancestors(rows):
    """The ancestors of the copies of today in each row, from the top."""
    alive = [set(range(WIDE))]
    for parents in reversed(rows):
        alive.append({parents[k] for k in alive[-1]})
    return alive[::-1]


def seed():
    for s in range(100000):
        n = [len(x) for x in ancestors(draws(s))]
        if n == [1, 1, 2, 3, 3, 3, 4, 4, 6] and ancestors(draws(s))[1] & {2, 3}:
            return s
    raise ValueError("no seed")


@figure("e1-07-lines-of-descent", size=SIZE, aspect="equal",
        alt="A grid of dots with nine rows and six dots in each row. The top row is marked long ago and the bottom row"
            " today. Thin lines join each dot to its parent dot in the row above. Thick lines mark the ancestors of the"
            " six dots of today. Going up, the thick lines join, from six to four, to three, to two, and at last to a"
            " single dot near the top. All other lines end on their way down.")
def lines_of_descent(c):
    wid, hei = sheet(c, *SIZE)
    rows = draws(seed())
    alive = ancestors(rows)
    top, step, left, gap = hei - 0.12, (hei - 0.24) / (ROWS - 1), 1.0, (wid - 1.15) / (WIDE - 1)

    def at(r, k):
        return left + gap * k, top - step * r
    for thick in (False, True):
        for r, parents in enumerate(rows, 1):
            for k, p in enumerate(parents):
                if (k in alive[r]) == thick:
                    c.segment(at(r, k), at(r - 1, p), color="accent" if thick else "muted", width=2.2 if thick else 0.7)
    for r in range(ROWS):
        for k in range(WIDE):
            bead(c, *at(r, k), 0.075, 0 if k in alive[r] else 1)
    words(c, left - 0.2, top, "long ago", pos="left")
    words(c, left - 0.2, top - step * (ROWS - 1), "today", pos="left")
