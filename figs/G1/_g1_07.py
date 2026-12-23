"""Helpers shared by the figures of G1, Chapter 7, "One gene or two?"."""

import math

from _g1_01 import w  # noqa: F401
from bhb.figlib import tint

CODE = "G1"

COLOURED = "accent"   # the coloured (wild-type) flower
WHITE = "white"       # the mutant flower
LAWN = tint("ink", 0.12)   # a grey bacterial lawn


def cross_mark(c, x, y, s=0.2, color="ink"):
    """A small cross, the sign of a mutant or a failed test."""
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=1.4)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=1.4)


def tick_mark(c, x, y, s=0.2, color="ink"):
    """A small tick, the sign of a normal result or a passed test."""
    c.segment((x - s, y), (x - 0.2 * s, y - 0.7 * s), color=color, width=1.4)
    c.segment((x - 0.2 * s, y - 0.7 * s), (x + s, y + 0.9 * s), color=color, width=1.4)


def flower(c, x, y, r=0.3, fill=WHITE, outline="ink"):
    """A round five-petal flower centred at (x, y). A filled flower is the coloured form, an open one is white."""
    for a in range(0, 360, 72):
        px = x + r * math.cos(math.radians(a + 90))
        py = y + r * math.sin(math.radians(a + 90))
        c.circle((px, py), r * 0.52, color=outline, width=1.0, fill=fill)
    c.circle((x, y), r * 0.34, color=outline, width=1.0, fill=tint("ink", 0.4))


def gene_bar(c, x0, x1, y, h=0.34, notches=(), divider=True, labels=None):
    """One chromosome copy drawn as a capsule from x0 to x1 at height y, divided by a faint line into a left gene
    region and a right gene region. Each x in `notches` gets a notch on the top edge, the mark of a break. `labels`
    is an optional (left, right) pair of names placed above the two regions."""
    c.rounded_rect(x0, y - h / 2, x1, y + h / 2, 0.12, color="ink", width=1.0)
    xm = (x0 + x1) / 2
    if divider:
        c.segment((xm, y - h / 2), (xm, y + h / 2), color="muted", width=0.8)
    for nx in notches:
        c.polygon([(nx - 0.1, y + h / 2), (nx + 0.1, y + h / 2), (nx, y + h / 2 - 0.2)],
                  fill="white", color="accent", width=1.3)
    if labels:
        c.text(((x0 + xm) / 2, y + h / 2 + 0.3), labels[0], pos="center", size="footnotesize", color="mutedtext")
        c.text(((xm + x1) / 2, y + h / 2 + 0.3), labels[1], pos="center", size="footnotesize", color="mutedtext")


def site_bar(c, x0, x1, y, h=0.3, sites=(), crosses=()):
    """One genome drawn as a plain capsule from x0 to x1, with a short tick at each x in `sites` and a small cross at
    each x in `crosses` (a mutant site)."""
    c.rounded_rect(x0, y - h / 2, x1, y + h / 2, 0.1, color="ink", width=1.0)
    for sx in sites:
        c.segment((sx, y - h / 2), (sx, y + h / 2), color="muted", width=0.7)
    for cx in crosses:
        cross_mark(c, cx, y, s=0.12, color="accent")


def phage(c, x, y, s=0.42):
    """A bacteriophage: a hexagonal head on a straight tail with a baseplate and two legs, rooted so (x, y) is the
    foot of the tail."""
    hy = y + 1.6 * s
    head = [(x + s * math.cos(math.radians(a + 90)), hy + s * math.sin(math.radians(a + 90)))
            for a in range(0, 360, 60)]
    c.polygon(head, fill=tint("accent", 0.4), color="ink", width=1.0)
    c.segment((x, hy - s), (x, y), color="ink", width=1.5)
    c.segment((x - 0.3 * s, y), (x + 0.3 * s, y), color="ink", width=1.5)
    c.segment((x - 0.3 * s, y), (x - 0.5 * s, y - 0.4 * s), color="ink", width=0.9)
    c.segment((x + 0.3 * s, y), (x + 0.5 * s, y - 0.4 * s), color="ink", width=0.9)


def dish(c, cx, cy, r, plaques=()):
    """A culture dish as a filled grey lawn of radius r, with a clear (white) plaque at each (dx, dy, pr) of
    `plaques`, given relative to the centre."""
    c.circle((cx, cy), r, color="ink", width=1.1, fill=LAWN)
    for dx, dy, pr in plaques:
        c.circle((cx + dx, cy + dy), pr, color="muted", width=0.7, fill="white")
