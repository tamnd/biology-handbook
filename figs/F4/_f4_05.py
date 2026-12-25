"""Helpers shared by the figures of F4, Chapter 5, "Taking a sample"."""

import math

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


def cell_box(c, x0, y0, x1, y1, ncol, nrow, col, row, color="ink", fill=None):
    """Shade the one grid cell at column `col`, row `row`, counting from zero at the lower left."""
    cw = (x1 - x0) / ncol
    ch = (y1 - y0) / nrow
    cx0 = x0 + col * cw
    cy0 = y0 + row * ch
    c.polygon([(cx0, cy0), (cx0 + cw, cy0), (cx0 + cw, cy0 + ch), (cx0, cy0 + ch)],
              color=color, width=0.9, fill=(fill if fill is not None else tint("accent", 0.8)))


def cell_centre(x0, y0, x1, y1, ncol, nrow, col, row):
    """The centre point of a grid cell."""
    cw = (x1 - x0) / ncol
    ch = (y1 - y0) / nrow
    return (x0 + (col + 0.5) * cw, y0 + (row + 0.5) * ch)


def die(c, cx, cy, s=0.5, color="ink"):
    """A small die with five pips."""
    c.rounded_rect(cx - s, cy - s, cx + s, cy + s, s * 0.25, color=color, width=1.0)
    for (dx, dy) in [(-0.45, 0.45), (0.45, 0.45), (0, 0), (-0.45, -0.45), (0.45, -0.45)]:
        c.point((cx + dx * s, cy + dy * s), color=color, r=1.4)


def target(c, cx, cy, r=1.0, shots=None, color="ink"):
    """Concentric rings with a cross at the centre, and a list of (x, y) shot offsets."""
    for k in (1.0, 0.66, 0.33):
        c.circle((cx, cy), r * k, color="muted", width=0.8)
    c.segment((cx - r * 0.18, cy), (cx + r * 0.18, cy), color="mutedtext", width=0.9)
    c.segment((cx, cy - r * 0.18), (cx, cy + r * 0.18), color="mutedtext", width=0.9)
    for (sx, sy) in (shots or []):
        c.point((cx + sx * r, cy + sy * r), color=color, r=1.6)


def plant(c, cx, cy, h=0.6, color="ink"):
    """A single plant: a stem with a small leaf each side."""
    c.segment((cx, cy), (cx, cy + h), color=color, width=0.9)
    c.segment((cx, cy + h * 0.6), (cx - 0.18, cy + h * 0.85), color=color, width=0.8)
    c.segment((cx, cy + h * 0.75), (cx + 0.18, cy + h), color=color, width=0.8)


def ring(c, cx, cy, r=0.28, color="accent"):
    """A ring drawn around a sampled item."""
    c.circle((cx, cy), r, color=color, width=1.1)


def rays(c, cx, cy, r=0.5, color="ink"):
    """Short rays around a point, for a sun or a highlight."""
    for a in range(0, 360, 45):
        dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((cx + r * 1.2 * dx, cy + r * 1.2 * dy), (cx + r * 1.7 * dx, cy + r * 1.7 * dy),
                  color=color, width=0.8)
