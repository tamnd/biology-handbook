"""Helpers shared by the figures of F3, Chapter 8, "Substitution"."""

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


def box(c, centre, half_w, half_h, label, color="ink", fill="white", size="footnotesize", width=0.9):
    """A rounded rectangle with a label in it, for a group drawn as a block."""
    x, y = centre
    c.path([(x - half_w, y - half_h), (x + half_w, y - half_h), (x + half_w, y + half_h),
            (x - half_w, y + half_h)], color=color, width=width, closed=True, fill=fill)
    c.text((x, y), label, pos="center", size=size, color=color)


def tick_mark(c, x, y, color="accent", s=0.15):
    """A tick, for a good case."""
    c.path([(x - s, y), (x - 0.25 * s, y - 0.55 * s), (x + s, y + 0.9 * s)], color=color, width=1.3)


def cross_mark(c, x, y, color="mutedtext", s=0.13):
    """A cross, for a poor case."""
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=1.3)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=1.3)


def methyl(c, x, y, color="ink", size="footnotesize"):
    """A methyl group drawn as a carbon with three hydrogens."""
    c.label((x, y), r"\mathrm{CH_3}", pos="center", size=size, color=color)


def umbrella(c, cx, cy, direction=1, color="ink", width=1.0, flat=False):
    """A small umbrella of a central node and three ribs; direction +1 opens right, -1 opens left. flat draws the
    three ribs in a vertical line."""
    if flat:
        for dy in (0.42, 0.0, -0.42):
            c.segment((cx, cy), (cx, cy + dy), color=color, width=width)
        return
    for dy in (0.34, 0.0, -0.34):
        c.segment((cx, cy), (cx - direction * 0.44, cy + dy), color=color, width=width)
