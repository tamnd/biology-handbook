"""Helpers shared by the figures of F3, Chapter 10, "The carbonyl group"."""

import math

CODE = "F3"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def lone_pair(c, centre, angle_deg, dist=0.22, sep=0.07, color="ink", r=1.3):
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


def double_bond(c, p, q, offset=0.05, color="ink", width=0.9):
    """Two parallel lines for a double bond between p and q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    length = math.hypot(dx, dy) or 1.0
    px, py = -dy / length * offset, dx / length * offset
    c.segment((p[0] + px, p[1] + py), (q[0] + px, q[1] + py), color=color, width=width)
    c.segment((p[0] - px, p[1] - py), (q[0] - px, q[1] - py), color=color, width=width)


def carbonyl(c, cx, cy, length=0.5, color="ink", clabel=r"\mathrm{C}", oxlabel=r"\mathrm{O}",
             delta=False, lone=True):
    """A carbonyl group drawn across the page: the carbon at (cx, cy), the oxygen `length` to the right, joined by a
    double bond. With delta=True the carbon gets a delta plus and the oxygen a delta minus, both in the accent."""
    c.label((cx, cy), clabel, pos="center", size="small", color=color)
    ox = cx + length
    double_bond(c, (cx + 0.17, cy), (ox - 0.17, cy), color=color, width=0.9)
    c.label((ox, cy), oxlabel, pos="center", size="small", color=color)
    if lone:
        lone_pair(c, (ox, cy + 0.2), 90, dist=0.1, color=color)
        lone_pair(c, (ox + 0.19, cy), 0, dist=0.1, color=color)
    if delta:
        c.label((cx - 0.02, cy - 0.33), r"\delta^+", pos="center", size="footnotesize", color="accent")
        c.label((ox + 0.02, cy - 0.33), r"\delta^-", pos="center", size="footnotesize", color="accent")
    return (cx, cy), (ox, cy)


def ring(c, cx, cy, r=0.5, color="ink", width=0.9):
    """A flat six-membered sugar ring, a pointy-top hexagon, with the ring oxygen at the top vertex. Gives back the
    six vertices by name: o (the ring oxygen), then clockwise c1, c2, c3, c4, c5."""
    angs = {"o": 90, "c1": 30, "c2": -30, "c3": -90, "c4": -150, "c5": 150}
    pts = {k: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for k, a in angs.items()}
    poly = [pts[k] for k in ("o", "c1", "c2", "c3", "c4", "c5")]
    c.polygon(poly, color=color, width=width)
    return pts
