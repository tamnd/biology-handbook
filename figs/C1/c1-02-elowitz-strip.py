"""C1, Chapter 2, fig:elowitz-strip. A bleaching test on one rod cell full of green protein (elowitz1999)."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, KEY  # noqa: F401

L = 6.0             # length of the rod, drawn units
H = 2.0             # width of the rod


def _half(side):
    """The outline of one half of the stadium rod: side -1 is the left half, +1 the right."""
    r = H / 2
    cx = side * (L / 2 - r)
    a0, a1 = (np.pi / 2, 3 * np.pi / 2) if side < 0 else (np.pi / 2, -np.pi / 2)
    arc = [(cx + r * np.cos(a), r * np.sin(a)) for a in np.linspace(a0, a1, 18)]
    inner = -side * 0.08       # a small overlap at the middle, so no seam shows
    return [(inner, r), (cx, r), *arc, (cx, -r), (inner, -r)]


def rod(c, left_fill, right_fill):
    """A rod cell as a stadium shape. The left half is filled left_fill, the right half right_fill."""
    r = H / 2
    c.polygon(_half(-1), color=None, fill=left_fill)
    c.polygon(_half(1), color=None, fill=right_fill)
    c.rounded_rect(-L / 2, -r, L / 2, r, r, color="ink", width=1.0)


def spot(c):
    """A bright laser spot over the right end, with a thin arrow that points at it."""
    p = (L / 2 - H / 2, 0)
    c.circle(p, 0.65 * H, color=KEY, width=1.0, dash="dashed")
    c.path([(L / 2 + 0.5, 2.3), (p[0] + 0.2, 0.3)], color=KEY, width=1.2, arrow="->")


@figure("c1-02-elowitz-strip", size=(FULL, 1.35), panels=4,
        alt="Four panels of one rod-shaped cell. First, the whole rod glows green. Second, a laser spot covers "
            "one end. Third, that end is dark. Fourth, the glow is even again over the whole rod, but weaker.")
def elowitz_strip(a, b, c, d):
    bright = tint("plastid", 0.3)
    dark = tint("muted", 0.55)
    faint = tint("plastid", 0.62)
    for p in (a, b, c, d):
        p.view(-3.3, 3.6, -2.4, 2.4)
    rod(a, bright, bright)
    rod(b, bright, bright)
    spot(b)
    rod(c, bright, dark)
    rod(d, faint, faint)
    a.caption = "before"
    b.caption = "laser on one end"
    c.caption = "just after"
    d.caption = "a moment later"
    bio.not_to_scale(a, (0, -H / 2 - 0.1))
