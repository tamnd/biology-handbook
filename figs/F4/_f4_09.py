"""Helpers shared by the figures of F4, Chapter 9, "The shuffle"."""

from collections import Counter
from itertools import combinations

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

# The worked data set of the chapter: six seedling root lengths in millimetres, split three against three.
CONTROL = [11, 14, 17]     # plain water, mean 14
TREAT = [20, 23, 26]       # fertiliser, mean 23
POOL = sorted(CONTROL + TREAT)

# The null distribution of the difference of means (treated take away control) over all twenty deals, as
# (value in mm, number of deals). It is even about zero and runs from minus nine to plus nine in steps of two.
NULL = [(-9, 1), (-7, 1), (-5, 2), (-3, 3), (-1, 3), (1, 3), (3, 3), (5, 2), (7, 1), (9, 1)]


def all_deals():
    """The null distribution counted from the data: every way to give three of the six lengths the tag `treated`."""
    diffs = [(sum(t) - (sum(POOL) - sum(t))) / 3 for t in combinations(POOL, 3)]
    return sorted(Counter(round(d) for d in diffs).items())


assert all_deals() == NULL and sum(n for _, n in NULL) == 20


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def mean(xs):
    return sum(xs) / len(xs)


def frame(c, xr, yr, xname="", yname="", xticks=(), yticks=(), xticklabels=None, xgap=16.0, over=(0.04, 0.07)):
    """The axes of a plot in the units of the data: the x axis at the bottom of the range yr and the y axis at the
    left of xr. The names are math labels; xgap is how far (points) the name of the x axis is under the axis, and over
    is how far the arrows go past the range, as a share of it."""
    from bhb.figlib import physics as ph
    (x0, x1), (y0, y1) = xr, yr
    ox, oy = over[0] * (x1 - x0), over[1] * (y1 - y0)
    ph.Frame(c, xr, yr).axes("", "", xticks=xticks, yticks=yticks, xticklabels=xticklabels, grid=False, over=(ox, oy))
    if xname:
        c.label(((x0 + x1) / 2, y0), xname, pos="below", gap=xgap)
    if yname:
        c.label((x0, y1 + oy), yname, pos="above", gap=2)


def deal(c, x, control, treated, half, r=2.1):
    """Draw the six lengths in one column at x, control as open circles and treated as filled circles, with a dotted
    level of the half width `half` at the mean of each group. Return the two means."""
    mc, mt = mean(control), mean(treated)
    for m in (mc, mt):
        c.segment((x - half, m), (x + half, m), color="mutedtext", width=1.0, dash="dotted")
    for v in control:
        c.point((x, v), r=r, hollow=True)
    for v in treated:
        c.point((x, v), r=r)
    return mc, mt


def bracket(c, x, lo, hi, arm):
    """A square bracket at x from the level lo to the level hi, with arms of the length `arm` to the left."""
    c.path([(x - arm, lo), (x, lo), (x, hi), (x - arm, hi)], color="accent", width=1.1)


def histogram(c, null, shade=(), half=0.8):
    """Draw the null distribution in its own units: a bar of the height `count` at each value in mm. The bars of the
    values in `shade` are in the accent."""
    from bhb.figlib import tint
    for val, cnt in null:
        on = val in shade
        c.polygon([(val - half, 0), (val + half, 0), (val + half, cnt), (val - half, cnt)],
                  color="accent" if on else "ink", width=1.2 if on else 1.0,
                  fill=tint("accent", 0.55) if on else tint("ink", 0.94))
