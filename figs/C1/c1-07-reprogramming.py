"""C1, Chapter 7, fig:reprogramming (05-the-same-book-different-pages.md). One book, read three ways. An embryo cell's
book lies open at many pages with bookmarks everywhere; becoming a skin cell shuts it to a few pages marked skin; four
added proteins (takahashi2006) open it wide again. The DNA, the book itself, never changes. A schematic of our own,
not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure
from bhb.figlib.bio import shape
from _c1_07 import DNA, READ


CODE = "C1"


def open_book(c, at, marks):
    """A thick book that lies open, with a row of bookmarks."""
    x, y = at
    for s in (-1, 1):
        for k in range(4, -1, -1):
            d = 0.022 * k
            top = [(x, y + 0.2 - d), (x + s * 0.2, y + 0.3 - d), (x + s * 0.42, y + 0.29 - d), (x + s * 0.6, y + 0.22 - d)]
            foot = [(a, b - 0.44) for a, b in top]
            c.polygon(np.vstack([shape.spline(np.array(top)), shape.spline(np.array(foot))[::-1]]), fill="white", color="ink",
                      width=0.6 if k else 0.9)
        for j in range(1, 6):
            c.spline([(x + s * 0.07, y + 0.21 - 0.06 * j), (x + s * 0.22, y + 0.27 - 0.06 * j), (x + s * 0.4, y + 0.26 - 0.06 * j),
                      (x + s * 0.53, y + 0.22 - 0.06 * j)], color="muted", width=0.5)
        for j in range(marks):
            a = 0.1 + 0.42 * j / max(marks - 1, 1)
            h = np.interp(a, (0, 0.2, 0.42, 0.6), (0.2, 0.3, 0.29, 0.22))
            c.segment((x + s * a, y + h), (x + s * a, y + h + 0.13), color=READ, width=2.6)


def shut_book(c, at):
    """The same book, shut, with a bookmark at a few pages."""
    x, y = at
    for k, a in enumerate((-0.12, 0.05)):
        c.segment((x + 0.3, y + a), (x + 0.45, y + a), color=READ, width=2.6)
    c.polygon([(x - 0.3, y - 0.24), (x + 0.3, y - 0.24), (x + 0.3, y + 0.2), (x - 0.3, y + 0.2)], fill="white", color="ink",
              width=0.9)
    for j in range(1, 11):
        c.segment((x - 0.27, y - 0.24 + 0.04 * j), (x + 0.3, y - 0.24 + 0.04 * j), color="muted", width=0.4)
    for b in (0.22, -0.26):
        c.segment((x - 0.34, y + b), (x + 0.34, y + b), color="ink", width=2.6)
    c.segment((x - 0.33, y - 0.26), (x - 0.33, y + 0.22), color="ink", width=2.6)


@figure("c1-07-reprogramming", size=(4.55, 2.05),
        alt="Three copies of one thick book. The first lies open wide with bookmarks everywhere, an embryo cell. An "
            "arrow marked becoming a skin cell leads to the second, mostly shut, open at a few pages marked skin. An "
            "arrow marked four proteins leads to the third, open wide again like the first.")
def reprogramming(c):
    inches(c, 4.55, 2.05)
    xs, y = (0.64, 2.2, 3.79), 0.98
    open_book(c, (xs[0], y), 4)
    shut_book(c, (xs[1], y))
    open_book(c, (xs[2], y), 4)
    c.arrow((1.32, y), (1.8, y), color="ink", width=1.1)
    c.arrow((2.72, y), (3.12, y), color="ink", width=1.1)
    lines(c, (1.56, 1.62), r"becoming\\a skin cell")
    c.text((2.92, 1.62), "four proteins", pos="center", color=READ)
    c.text((xs[1] + 0.4, y + 0.33), "skin", pos="center", color=READ)
    for x, words in zip(xs, ("embryo cell", "skin cell", "like an embryo again")):
        c.text((x if x < 3 else 3.72, 0.46), words, pos="center")
    c.text((2.2, 0.12), "the DNA never changes", pos="center", color="muted")
