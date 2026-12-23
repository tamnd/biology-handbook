"""Helpers shared by the figures of F3, Chapter 6, "Acids and bases again"."""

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


def push(c, start, mid, end, color="accent", width=0.8):
    """A curved electron-pushing arrow through three points, with the head at the end."""
    c.spline([start, mid, end], color=color, width=width, arrow="->")


def double_bond(c, p, q, offset=0.05, color="ink", width=0.8):
    """Two parallel lines for a double bond between p and q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    length = math.hypot(dx, dy) or 1.0
    px, py = -dy / length * offset, dx / length * offset
    c.segment((p[0] + px, p[1] + py), (q[0] + px, q[1] + py), color=color, width=width)
    c.segment((p[0] - px, p[1] - py), (q[0] - px, q[1] - py), color=color, width=width)


def carboxylate(c, apex, spread=0.6, up=0.55, side=0.7, color="ink", delocalised=False,
                acid=False):
    """A carboxyl carbon at `apex` with its two oxygens. A single and a double bond for a drawn form; two equal
    dashed part-bonds and two part charges for the delocalised form. With `acid` the right oxygen carries an -OH."""
    o_left = (apex[0] - side, apex[1] + up)
    o_right = (apex[0] + side, apex[1] + up)
    if delocalised:
        for o in (o_left, o_right):
            c.segment(apex, o, color=color, width=0.8)
            c.segment(apex, ((apex[0] + o[0]) / 2, (apex[1] + o[1]) / 2), color=color, width=0.8, dash="dashed")
        c.label(o_left, r"\mathrm{O}^{\,\delta-}", pos="left", size="scriptsize", color="accent")
        c.label(o_right, r"\mathrm{O}^{\,\delta-}", pos="right", size="scriptsize", color="accent")
    else:
        double_bond(c, apex, o_left, color=color)
        c.label(o_left, r"\mathrm{O}", pos="left", size="scriptsize", color=color)
        c.segment(apex, o_right, color=color, width=0.8)
        if acid:
            c.label(o_right, r"\mathrm{OH}", pos="right", size="scriptsize", color=color)
        else:
            c.label(o_right, r"\mathrm{O^-}", pos="right", size="scriptsize", color="accent")
    return o_left, o_right
