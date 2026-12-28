"""Helpers shared by the figures of F4, Chapter 5, "Taking a sample"."""

from _f4_01 import w  # noqa: F401
from bhb.figlib import tint

CODE = "F4"


def bird(c, cx, cy, s=0.5, color="ink"):
    """A small schematic bird: a round body, a head, a beak and a tail."""
    c.circle((cx, cy), s * 0.5, color=color, width=1.0)
    c.circle((cx + s * 0.55, cy + s * 0.3), s * 0.22, color=color, width=0.9)
    c.segment((cx + s * 0.75, cy + s * 0.3), (cx + s * 1.05, cy + s * 0.35), color=color, width=0.9)
    c.segment((cx - s * 0.5, cy), (cx - s * 0.95, cy + s * 0.2), color=color, width=0.9)


def figure_person(c, cx, cy, s=1.0, color="ink"):
    """A small stick figure standing at (cx, cy), the feet on the line y = cy."""
    c.circle((cx, cy + s * 0.9), s * 0.18, color=color, width=1.0)
    c.segment((cx, cy + s * 0.72), (cx, cy + s * 0.3), color=color, width=1.0)
    c.segment((cx, cy + s * 0.6), (cx - s * 0.2, cy + s * 0.42), color=color, width=0.9)
    c.segment((cx, cy + s * 0.6), (cx + s * 0.2, cy + s * 0.42), color=color, width=0.9)
    c.segment((cx, cy + s * 0.3), (cx - s * 0.18, cy), color=color, width=1.0)
    c.segment((cx, cy + s * 0.3), (cx + s * 0.18, cy), color=color, width=1.0)


def member(c, cx, cy, s=0.5, color="ink"):
    """A tiny figure standing for one member of a population."""
    c.circle((cx, cy + s * 0.5), s * 0.16, color=color, width=0.9)
    c.segment((cx, cy + s * 0.34), (cx, cy + s * 0.08), color=color, width=0.9)
    c.segment((cx, cy + s * 0.08), (cx - s * 0.12, cy - s * 0.1), color=color, width=0.8)
    c.segment((cx, cy + s * 0.08), (cx + s * 0.12, cy - s * 0.1), color=color, width=0.8)


def grid(c, x0, y0, x1, y1, ncol, nrow, color="muted", width=0.7):
    """A rectangular grid of ncol by nrow cells spanning the box (x0, y0) to (x1, y1)."""
    for k in range(ncol + 1):
        x = x0 + (x1 - x0) * k / ncol
        c.segment((x, y0), (x, y1), color=color, width=width)
    for k in range(nrow + 1):
        y = y0 + (y1 - y0) * k / nrow
        c.segment((x0, y), (x1, y), color=color, width=width)


def cell_box(c, x0, y0, x1, y1, ncol, nrow, col, row):
    """Shade the one grid cell at column `col`, row `row`, counting from zero at the lower left. The tint lies under
    the lines and the drawings of the cell."""
    cw = (x1 - x0) / ncol
    ch = (y1 - y0) / nrow
    x, y = x0 + col * cw, y0 + row * ch
    c.region([(x, y), (x + cw, y), (x + cw, y + ch), (x, y + ch)], k=0.8)


def die(c, cx, cy, s=0.5, color="ink", r=1.4):
    """A small die with five pips."""
    c.rounded_rect(cx - s, cy - s, cx + s, cy + s, s * 0.25, color=color, width=1.0)
    for (dx, dy) in [(-0.45, 0.45), (0.45, 0.45), (0, 0), (-0.45, -0.45), (0.45, -0.45)]:
        c.point((cx + dx * s, cy + dy * s), color=color, r=r)


def target(c, cx, cy, r=1.0, shots=None, color="accent"):
    """Concentric rings with a cross at the centre, and a list of (x, y) shot offsets."""
    for k in (1.0, 0.66, 0.33):
        c.circle((cx, cy), r * k, color="muted", width=0.7)
    c.segment((cx - r * 0.18, cy), (cx + r * 0.18, cy), width=1.1)
    c.segment((cx, cy - r * 0.18), (cx, cy + r * 0.18), width=1.1)
    for (sx, sy) in (shots or []):
        c.point((cx + sx * r, cy + sy * r), color=color, r=1.6)


def plant(c, cx, cy, h=0.6, color="ink", leaf=0.18):
    """A single plant: a stem with a small leaf each side."""
    c.segment((cx, cy), (cx, cy + h), color=color, width=0.9)
    c.segment((cx, cy + h * 0.6), (cx - leaf, cy + h * 0.85), color=color, width=0.8)
    c.segment((cx, cy + h * 0.75), (cx + leaf, cy + h), color=color, width=0.8)


def hand(c, cx, cy, s=0.4, color="ink"):
    """A small open hand, seen from the palm: four fingers up and a thumb to the left."""
    pts = [(-0.38, -1.0), (-0.45, -0.45), (-0.95, 0.05), (-0.8, 0.25), (-0.42, 0.0), (-0.42, 0.75), (-0.24, 0.75),
           (-0.2, 0.15), (-0.18, 0.98), (0.0, 0.98), (0.02, 0.15), (0.06, 0.92), (0.23, 0.92), (0.23, 0.12),
           (0.3, 0.65), (0.45, 0.65), (0.45, -0.4), (0.33, -1.0)]
    c.path([(cx + s * x, cy + s * y) for x, y in pts], color=color, width=0.9, closed=True, fill="white")
