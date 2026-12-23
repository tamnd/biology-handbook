"""Helpers shared by the figures of F1, Chapter 1, "The ladder of sizes"."""

import math

CODE = "F1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def ladder_y(value: float, lo: float, hi: float, y0: float, y1: float) -> float:
    """The height on a logarithmic ladder for a length, with lo at y0 and hi at y1."""
    f = (math.log10(value) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    return y0 + f * (y1 - y0)


def ladder_x(value: float, lo: float, hi: float, x0: float, x1: float) -> float:
    """The position on a horizontal logarithmic axis for a value, with lo at x0 and hi at x1."""
    f = (math.log10(value) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    return x0 + f * (x1 - x0)


# ------------------------------------------------------------------ small schematic shapes, each in a 0..10 box
def molecule(c, cx, cy, r=1.2, color="ink"):
    """A small ball-and-stick molecule: one central atom and three around it."""
    for a in (90, 210, 330):
        px = cx + 2.0 * r * math.cos(math.radians(a))
        py = cy + 2.0 * r * math.sin(math.radians(a))
        c.segment((cx, cy), (px, py), color=color, width=1.0)
        c.circle((px, py), r * 0.7, color=color, width=1.0, fill="white")
    c.circle((cx, cy), r, color=color, width=1.2, fill="white")


def blob(c, cx, cy, rx, ry, color="ink", fill="white", seed=0):
    """A rounded, slightly irregular blob, for a protein or a cell."""
    pts = []
    n = 10
    for i in range(n):
        a = 2 * math.pi * i / n
        wob = 1.0 + 0.14 * math.sin(3 * a + seed)
        pts.append((cx + rx * wob * math.cos(a), cy + ry * wob * math.sin(a)))
    pts.append(pts[0])
    c.spline(pts, color=color, width=1.2, closed=True, fill=fill)


def ribosome(c, cx, cy, r=1.6, color="ink"):
    """Two stacked subunits, a large one below and a small one above."""
    c.circle((cx, cy - 0.3 * r), r, color=color, width=1.2, fill="white")
    c.circle((cx, cy + 0.9 * r), 0.65 * r, color=color, width=1.2, fill="white")


def virus(c, cx, cy, r=1.6, color="ink"):
    """A round capsid with a ring of spikes."""
    c.circle((cx, cy), r, color=color, width=1.2, fill="white")
    for a in range(0, 360, 30):
        x0 = cx + r * math.cos(math.radians(a))
        y0 = cy + r * math.sin(math.radians(a))
        x1 = cx + 1.35 * r * math.cos(math.radians(a))
        y1 = cy + 1.35 * r * math.sin(math.radians(a))
        c.segment((x0, y0), (x1, y1), color=color, width=0.9)


def rod(c, cx, cy, half=2.6, r=1.0, color="ink", flagella=True):
    """A rod bacterium, a capsule with a wavy tail."""
    c.rounded_rect(cx - half, cy - r, cx + half, cy + r, r, color=color, width=1.2, fill="white")
    if flagella:
        pts = [(cx - half, cy)]
        for k in range(1, 7):
            pts.append((cx - half - 0.5 * k, cy + (0.5 if k % 2 else -0.5)))
        c.spline(pts, color=color, width=0.8)


def animal_cell(c, cx, cy, r=2.4, color="ink"):
    """A round cell with a nucleus."""
    c.circle((cx, cy), r, color=color, width=1.2, fill="white")
    c.circle((cx + 0.3 * r, cy - 0.2 * r), 0.42 * r, color=color, width=1.0, fill="white")


def brick(c, cx, cy, hw=3.0, hh=1.6, color="ink"):
    """A box cell, as a plant cell seen from the side."""
    c.rounded_rect(cx - hw, cy - hh, cx + hw, cy + hh, 0.4, color=color, width=1.2, fill="white")
    c.circle((cx - 0.4 * hw, cy), 0.5 * hh, color=color, width=0.9, fill="white")


def grain(c, cx, cy, rx=2.6, ry=1.2, color="ink"):
    """A grain of rice, a slim ellipse."""
    blob(c, cx, cy, rx, ry, color=color, seed=1.0)


def bee(c, cx, cy, color="ink"):
    """A small bee, a striped body with two wings."""
    blob(c, cx, cy, 2.2, 1.3, color=color, seed=0.5)
    for dx in (-0.6, 0.4, 1.4):
        c.segment((cx + dx, cy - 1.1), (cx + dx, cy + 1.1), color=color, width=0.8)
    c.spline([(cx - 0.4, cy + 0.9), (cx - 1.2, cy + 2.2), (cx + 0.4, cy + 1.4)], color=color, width=0.8, closed=True)


def mouse(c, cx, cy, color="ink"):
    """A small mammal, a body with an ear, an eye and a long tail."""
    blob(c, cx - 0.4, cy, 2.3, 1.5, color=color, seed=0.8)
    c.circle((cx + 1.7, cy + 0.5), 1.0, color=color, width=1.1, fill="white")   # head
    c.circle((cx + 1.1, cy + 1.4), 0.6, color=color, width=0.9, fill="white")   # ear
    c.point((cx + 2.2, cy + 0.6), color=color, r=0.9)                           # eye
    c.spline([(cx - 2.6, cy), (cx - 4.2, cy - 0.6), (cx - 4.6, cy + 0.6)], color=color, width=0.8)


def cat(c, cx, cy, color="ink"):
    """A seated cat in silhouette."""
    pts = [(cx - 2.2, cy - 2.4), (cx - 2.0, cy + 0.6), (cx - 2.4, cy + 1.6), (cx - 1.6, cy + 1.2),
           (cx - 1.1, cy + 2.4), (cx - 0.6, cy + 1.3), (cx + 0.1, cy + 1.3), (cx + 0.6, cy + 2.4),
           (cx + 1.1, cy + 1.2), (cx + 1.9, cy + 0.2), (cx + 2.2, cy - 2.4)]
    c.spline(pts, color=color, width=1.2, closed=True, fill="white")
    c.spline([(cx + 2.0, cy - 2.2), (cx + 3.4, cy - 1.8), (cx + 2.6, cy - 0.6)], color=color, width=1.0)


def whale(c, cx, cy, color="ink"):
    """A whale in silhouette, a long body with a tail fluke."""
    pts = [(cx - 3.8, cy + 0.2), (cx - 1.5, cy + 1.6), (cx + 2.2, cy + 1.2), (cx + 3.4, cy + 0.2),
           (cx + 4.4, cy + 1.0), (cx + 4.2, cy - 0.8), (cx + 3.2, cy - 0.3), (cx + 1.2, cy - 1.4),
           (cx - 2.0, cy - 1.0), (cx - 3.8, cy + 0.2)]
    c.spline(pts, color=color, width=1.2, closed=True, fill="white")
    c.point((cx - 3.1, cy + 0.5), color=color, r=0.8)
