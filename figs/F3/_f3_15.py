"""Helpers shared by the figures of F3, Chapter 15, "The molecules of life"."""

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


def carbonyl(c, base, up=0.5, color="ink", width=0.9, o_size="small"):
    """A carbonyl: a short stub up from the carbon at `base` to a double-bonded O. Returns the O position."""
    top = (base[0], base[1] + up)
    double_bond(c, base, top, offset=0.045, color=color, width=width)
    c.label((top[0], top[1] + 0.12), r"\mathrm{O}", pos="center", size=o_size, color=color)
    return top


def water(c, x, y, color="mutedtext", size="scriptsize"):
    """A small water molecule."""
    c.label((x, y), r"\mathrm{H_2O}", pos="center", size=size, color=color)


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
    """A flat aromatic ring: a regular n-gon with an inner circle for the shared ring of electrons."""
    pts = ring_points(cx, cy, r, n, start_deg)
    c.polygon(pts, color=color, width=width)
    c.circle((cx, cy), r * circle_frac, color=color, width=0.6)
    return pts


def sugar_ring(c, cx, cy, r=0.28, color="ink", width=0.9, label=True):
    """A schematic sugar ring: a six-membered ring with an O marked at the top. Returns the vertices."""
    pts = ring_points(cx, cy, r, 6, start_deg=90)
    c.polygon(pts, color=color, width=width)
    if label:
        c.label((cx, cy + r + 0.1), r"\mathrm{O}", pos="center", size="scriptsize", color=color)
    return pts


def fatty_tail(c, start, length=1.4, n=6, amp=0.1, color="ink", width=0.9, kink=None):
    """A zigzag hydrocarbon tail from `start` going right. If `kink` is an index, put a bend there (a cis bond)."""
    step = length / n
    pts = [start]
    x, y = start
    up = True
    for k in range(n):
        x += step
        yy = y + (amp if up else -amp)
        if kink is not None and k == kink:
            yy += 0.22      # a visible bend standing for a cis double bond
        pts.append((x, yy))
        up = not up
    c.polyline(pts, color=color, width=width)
    return pts[-1]


def balance(c, p, q, color="ink", width=0.9, top="", bottom=""):
    """A forward-and-back pair of arrows for a balance, with a label above and below."""
    mid_y = (p[1] + q[1]) / 2
    c.arrow((p[0], mid_y + 0.05), (q[0], mid_y + 0.05), color=color, width=width)
    c.arrow((q[0], mid_y - 0.05), (p[0], mid_y - 0.05), color=color, width=width)
    if top:
        c.text(((p[0] + q[0]) / 2, mid_y + 0.22), top, pos="center", size="scriptsize", color="mutedtext")
    if bottom:
        c.text(((p[0] + q[0]) / 2, mid_y - 0.26), bottom, pos="center", size="scriptsize", color="mutedtext")
