"""Helpers shared by the figures of F4, Chapter 2, "Compare"."""

from _f4_01 import CODE, box, w  # noqa: F401


def cup(c, cx, cy, hw=0.42, hh=0.5, color="ink", fill=None):
    """A small drinking cup, a trapezium wider at the rim, for the cures of Lind's trial."""
    c.path([(cx - hw, cy + hh), (cx + hw, cy + hh), (cx + hw * 0.7, cy - hh), (cx - hw * 0.7, cy - hh)],
           color=color, width=1.0, closed=True, fill=fill)


def fruit(c, cx, cy, r=0.22, color="ink"):
    """A round fruit with a short stalk and a leaf, for the citrus cure."""
    c.circle((cx, cy), r, color=color, width=1.0)
    c.segment((cx, cy + r), (cx, cy + r + 0.16), color=color, width=0.9)
    c.spline([(cx, cy + r + 0.12), (cx + 0.18, cy + r + 0.26), (cx + 0.04, cy + r + 0.08)],
             color=color, width=0.8, closed=True)


def person(c, cx, cy, s=0.5, color="ink", standing=True):
    """A small figure, standing (well) or lying in a bunk (ill)."""
    if standing:
        c.circle((cx, cy + s), s * 0.3, color=color, width=1.0)
        c.segment((cx, cy + s * 0.7), (cx, cy), color=color, width=1.0)
        c.segment((cx, cy + s * 0.55), (cx - s * 0.35, cy + s * 0.2), color=color, width=0.9)
        c.segment((cx, cy + s * 0.55), (cx + s * 0.35, cy + s * 0.2), color=color, width=0.9)
        c.segment((cx, cy), (cx - s * 0.3, cy - s * 0.6), color=color, width=0.9)
        c.segment((cx, cy), (cx + s * 0.3, cy - s * 0.6), color=color, width=0.9)
    else:
        c.circle((cx - s * 0.7, cy), s * 0.28, color=color, width=1.0)
        c.segment((cx - s * 0.4, cy), (cx + s * 0.8, cy), color=color, width=1.0)
