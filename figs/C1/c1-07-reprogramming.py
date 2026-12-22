"""C1, Chapter 7, fig:reprogramming (05-the-same-book-different-pages.md). One book, read three ways. An embryo cell's
book lies open at many pages with bookmarks everywhere; becoming a skin cell shuts it to a few pages marked skin; four
added proteins (takahashi2006) open it wide again. The DNA, the book itself, never changes. A schematic of our own,
not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import DNA, READ, SKIN

CODE = "C1"


def book(c, x, y, openness, nmarks, label=None):
    """A thick book, open by `openness` (1 wide, small nearly shut), with nmarks bookmark tabs."""
    hw = 1.0 * openness + 0.18
    for sx in (-1, 1):
        c.polygon([(x, y + 0.12), (x + sx * hw, y + 0.32), (x + sx * hw, y - 0.5), (x, y - 0.26)],
                  fill=tint(SKIN, 0.9), color="ink", width=1.0)
        for i in range(1, 4):                 # page lines
            yy = y + 0.12 - i * 0.12
            c.segment((x + sx * 0.12, yy), (x + sx * (hw - 0.12), yy + 0.05), color="muted", width=0.4)
    c.segment((x, y + 0.12), (x, y - 0.26), color="ink", width=1.2)
    xs = np.linspace(-hw + 0.2, hw - 0.2, nmarks) if nmarks > 1 else [0.0]
    for i, mx in enumerate(xs):
        top = y + 0.2 + 0.16 * (1 - abs(mx) / (hw + 0.1))
        c.segment((x + mx, top), (x + mx, top + 0.3), color=READ, width=2.2)
    if label:
        c.text((x, y - 0.1), label, pos="center", size="footnotesize")


@figure("c1-07-reprogramming", size=(4.25, 2.3),
        alt="Three copies of one thick book. The first lies open wide with bookmarks everywhere, an embryo cell. An "
            "arrow marked becoming a skin cell leads to the second, mostly shut, open at a few pages marked skin. An "
            "arrow marked four proteins leads to the third, open wide again like the first.")
def reprogramming(c):
    book(c, -4.3, 0.0, 1.0, 6)
    book(c, 0.0, 0.0, 0.22, 1, label="skin")
    book(c, 4.3, 0.0, 1.0, 6)
    c.arrow((-3.0, 0.8), (-1.2, 0.8), color="ink", width=0.9)
    c.text((-2.1, 1.0), "becoming a skin cell", pos="above", size="footnotesize")
    c.arrow((1.2, 0.8), (3.0, 0.8), color="ink", width=0.9)
    c.text((2.1, 1.0), "four proteins", pos="above", color=READ, size="footnotesize")
    c.text((-4.3, -1.0), "embryo cell", pos="below")
    c.text((0.0, -1.0), "skin cell", pos="below")
    c.text((4.3, -1.0), "embryo again", pos="below")
    c.text((0.0, -1.9), "the DNA never changes", pos="below", color="muted", size="footnotesize")
