"""Helpers shared by the figures of F4, Chapter 4, "The unit"."""

import math

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

# the three mouse colours, from the fixed series order, so each mouse keeps its colour across the figures
MOUSE = ["series1", "series2", "series3"]


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def mouse(c, cx, cy, s=1.0, color="ink"):
    """A small mouse outline, seen from the side: a body, a head, an ear and a tail, centred near (cx, cy)."""
    c.rounded_rect(cx - 1.0 * s, cy - 0.5 * s, cx + 0.7 * s, cy + 0.5 * s, 0.45 * s, color=color, width=1.1)
    c.circle((cx + 0.95 * s, cy + 0.05 * s), 0.34 * s, color=color, width=1.1)       # head
    c.circle((cx + 0.78 * s, cy + 0.42 * s), 0.16 * s, color=color, width=1.0)       # ear
    c.point((cx + 1.22 * s, cy + 0.12 * s), r=1.0, color=color)                      # eye
    c.spline([(cx - 1.0 * s, cy - 0.1 * s), (cx - 1.7 * s, cy - 0.1 * s),
              (cx - 1.9 * s, cy + 0.3 * s)], color=color, width=0.9)                 # tail


def cells(c, cx, cy, n=12, spread=0.75, color="ink", seed=0):
    """A spray of n small filled dots for the cells measured from one unit, scattered inside a disc at (cx, cy)."""
    rng = random_points(n, spread, seed)
    for dx, dy in rng:
        c.point((cx + dx, cy + dy), r=1.3, color=color)


def random_points(n, spread, seed):
    """n points in a disc of radius `spread`, laid out by a fixed pattern so the figure is the same every build."""
    pts = []
    g = 2.399963  # the golden angle, for an even spread
    for k in range(n):
        rad = spread * math.sqrt((k + 0.5) / n)
        ang = (seed * 1.7) + k * g
        pts.append((rad * math.cos(ang), rad * math.sin(ang)))
    return pts


def errorbar(c, cx, cy, half, color="ink", cap=0.18):
    """A vertical error bar centred on the mean dot at (cx, cy), with a half height `half` and small caps."""
    c.segment((cx, cy - half), (cx, cy + half), color=color, width=1.1)
    c.segment((cx - cap, cy - half), (cx + cap, cy - half), color=color, width=1.0)
    c.segment((cx - cap, cy + half), (cx + cap, cy + half), color=color, width=1.0)
    c.point((cx, cy), r=2.0, color=color)


def warning(c, x, y, s=0.5):
    """A small warning triangle with an exclamation mark, in the accent colour."""
    c.spline([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)],
             color="accent", width=1.1, closed=True)
    c.text((x, y - 0.22), "!", pos="center", size="footnotesize", color="accent")
