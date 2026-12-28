"""E1, Chapter 14, fig:e1-14-copy-strip (01). How a wrong pairing turns one gene into two, and two into three."""

from _e1_14 import CODE, GREY, cross, w  # noqa: F401
from bhb.figlib import figure

UNIT = 0.52     # from one look-alike stretch to the next, with a gene between them
LOOK = 0.13     # the length of a look-alike stretch


def chain(c, x, y, genes, left=0.16, right=0.16, color="ink", h=0.075):
    """A piece of a chromosome with `genes` copies of the gene between genes + 1 stretches that look alike. The first
    stretch begins at x."""
    c.path([(x - left, y), (x + genes * UNIT + LOOK + right, y)], color=color, width=1.4)
    for k in range(genes + 1):
        a = x + k * UNIT
        c.polygon([(a, y - h), (a + LOOK, y - h), (a + LOOK, y + h), (a, y + h)], fill=GREY, color="ink", width=0.7)
        if k < genes:
            c.polygon([(a + 0.2, y - h), (a + 0.45, y - h), (a + 0.45, y + h), (a + 0.2, y + h)], fill="accent",
                      color="ink", width=0.7)


@figure("e1-14-copy-strip", size=(w(1), 2.85), panels=4, cols=2, aspect="equal",
        alt="Four panels. Panel a: two chromosomes side by side, each with one coloured gene between two short grey"
            " stretches that look alike. Panel b: the lower chromosome has slipped to one side, so that the wrong grey"
            " stretches face each other, and a cross marks the swap. Panel c: the two products, one with two coloured"
            " genes and one with none. Panel d: later, a chromosome with two copies pairs out of step again and gives"
            " one with three copies and one with one copy.")
def strip(a, b, c, d):
    for one in (a, b, c, d):
        one.view(0, 2.55, -0.06, 1.08)
    chain(a, 0.95, 0.78, 1, left=0.7, right=0.7)
    chain(a, 0.95, 0.38, 1, left=0.7, right=0.7, color="muted")
    a.caption = "a pair, in step"
    chain(b, 0.62, 0.78, 1, left=0.5, right=0.9)
    chain(b, 0.62 + UNIT, 0.38, 1, left=0.9, right=0.5, color="muted")
    cross(b, 0.62 + UNIT + LOOK / 2, 0.58, 0.09)
    b.caption = "out of step, and a swap"
    chain(c, 0.55, 0.78, 2, left=0.4, right=0.4)
    chain(c, 1.07, 0.38, 0, left=0.4, right=0.4, color="muted")
    c.caption = "two genes, and none"
    chain(d, 0.42, 0.98, 2, left=0.3, right=0.6)
    chain(d, 0.42 + UNIT, 0.7, 2, left=0.6, right=0.2, color="muted")
    cross(d, 0.42 + 2 * UNIT + LOOK / 2, 0.84, 0.065)
    d.path([(1.27, 0.57), (1.27, 0.42)], color="ink", width=1.1, arrow="->")
    chain(d, 0.42, 0.29, 3, left=0.3, right=0.2)
    chain(d, 0.42 + UNIT, 0.05, 1, left=0.6, right=0.6, color="muted")
    d.caption = "later: three, and one"
