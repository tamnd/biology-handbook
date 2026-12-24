"""Helpers shared by the figures of F3, Chapter 14, "Redox and radicals"."""

import math

CODE = "F3"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def lone_pair(c, centre, angle_deg, dist=0.24, sep=0.07, color="ink", r=1.3):
    """Two small dots standing for a lone pair of electrons, placed off an atom in the given direction."""
    a = math.radians(angle_deg)
    bx = centre[0] + dist * math.cos(a)
    by = centre[1] + dist * math.sin(a)
    px, py = -math.sin(a), math.cos(a)
    c.point((bx + sep * px, by + sep * py), color=color, r=r)
    c.point((bx - sep * px, by - sep * py), color=color, r=r)


def radical_dot(c, centre, angle_deg=90, dist=0.2, color="accent", r=1.7):
    """A single dot standing for one unpaired electron, placed off an atom in the given direction."""
    a = math.radians(angle_deg)
    c.point((centre[0] + dist * math.cos(a), centre[1] + dist * math.sin(a)), color=color, r=r)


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


def proton(c, x, y, r=0.14, color="accent"):
    """A small circle marked H+ for a proton on the move."""
    c.circle((x, y), r, color=color, width=0.8, fill="white")
    c.label((x, y), r"\mathrm{H^+}", pos="center", size="scriptsize", color=color)


def water(c, x, y, color="ink", size="footnotesize"):
    """A small water molecule with a lone pair on its oxygen."""
    c.label((x, y), r"\mathrm{H_2O}", pos="center", size=size, color=color)
    lone_pair(c, (x, y + 0.18), 90, dist=0.12, color=color)


def carbonyl(c, base, up=0.52, color="ink", width=0.9, o_size="small"):
    """A carbonyl: a short stub up from the carbon at `base` to a double-bonded O. Returns the O position."""
    top = (base[0], base[1] + up)
    double_bond(c, base, top, offset=0.045, color=color, width=width)
    c.label((top[0], top[1] + 0.12), r"\mathrm{O}", pos="center", size=o_size, color=color)
    return top


def ring_points(cx, cy, r, n, start_deg=90):
    """The n vertices of a regular polygon, the first at `start_deg`, going counter-clockwise."""
    return [(cx + r * math.cos(math.radians(start_deg + 360 * k / n)),
             cy + r * math.sin(math.radians(start_deg + 360 * k / n))) for k in range(n)]


def hexagon(c, cx, cy, r, color="ink", width=0.9, start_deg=90):
    """A six-membered ring. Returns its six vertices."""
    pts = ring_points(cx, cy, r, 6, start_deg)
    c.polygon(pts, color=color, width=width)
    return pts


def aromatic_ring(c, cx, cy, r, n=6, color="ink", width=0.9, start_deg=90, circle_frac=0.55):
    """A flat aromatic ring: a regular n-gon with an inner circle for the shared ring of electrons. Returns vertices."""
    pts = ring_points(cx, cy, r, n, start_deg)
    c.polygon(pts, color=color, width=width)
    c.circle((cx, cy), r * circle_frac, color=color, width=0.6)
    return pts


def tick_mark(c, x, y, color="accent", s=0.15):
    """A tick, for a right choice."""
    c.path([(x - s, y), (x - 0.25 * s, y - 0.55 * s), (x + s, y + 0.9 * s)], color=color, width=1.3)


def arrow_label(c, x0, x1, y, text, color="ink", size="scriptsize", width=0.9):
    """A horizontal reaction arrow from x0 to x1 at height y, with a label above it."""
    c.arrow((x0, y), (x1, y), color=color, width=width)
    c.text(((x0 + x1) / 2, y + 0.16), text, pos="center", size=size, color=color)
