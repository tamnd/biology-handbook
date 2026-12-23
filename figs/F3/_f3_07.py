"""Helpers shared by the figures of F3, Chapter 7, "The curved arrow"."""

import math

CODE = "F3"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def proton(c, x, y, r=0.14, color="accent"):
    """A small circle marked H+ for a proton on the move."""
    c.circle((x, y), r, color=color, width=0.8, fill="white")
    c.label((x, y), r"\mathrm{H^+}", pos="center", size="scriptsize", color=color)


def lone_pair(c, centre, angle_deg, dist=0.26, sep=0.07, color="ink", r=1.3):
    """Two small dots standing for a lone pair of electrons, placed off an atom in the given direction."""
    a = math.radians(angle_deg)
    bx = centre[0] + dist * math.cos(a)
    by = centre[1] + dist * math.sin(a)
    px, py = -math.sin(a), math.cos(a)
    c.point((bx + sep * px, by + sep * py), color=color, r=r)
    c.point((bx - sep * px, by - sep * py), color=color, r=r)


def push(c, start, mid, end, color="accent", width=0.9):
    """A full-headed curved electron-pushing arrow through three points, with the head at the end."""
    c.spline([start, mid, end], color=color, width=width, arrow="->")


def fish_hook(c, start, mid, end, color="accent", width=0.9, barb=0.16):
    """A half-headed curved arrow: the curve with a single barb at the head, for one electron."""
    c.spline([start, mid, end], color=color, width=width)
    dx, dy = end[0] - mid[0], end[1] - mid[1]
    length = math.hypot(dx, dy) or 1.0
    ux, uy = dx / length, dy / length
    a = math.radians(150)
    bx = ux * math.cos(a) - uy * math.sin(a)
    by = ux * math.sin(a) + uy * math.cos(a)
    c.segment(end, (end[0] + barb * bx, end[1] + barb * by), color=color, width=width)


def double_bond(c, p, q, offset=0.05, color="ink", width=0.9):
    """Two parallel lines for a double bond between p and q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    length = math.hypot(dx, dy) or 1.0
    px, py = -dy / length * offset, dx / length * offset
    c.segment((p[0] + px, p[1] + py), (q[0] + px, q[1] + py), color=color, width=width)
    c.segment((p[0] - px, p[1] - py), (q[0] - px, q[1] - py), color=color, width=width)


def tick_mark(c, x, y, color="accent", s=0.15):
    """A tick, for a right arrow."""
    c.path([(x - s, y), (x - 0.25 * s, y - 0.55 * s), (x + s, y + 0.9 * s)], color=color, width=1.3)


def cross_mark(c, x, y, color="mutedtext", s=0.13):
    """A cross, for a wrong arrow."""
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=1.3)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=1.3)
