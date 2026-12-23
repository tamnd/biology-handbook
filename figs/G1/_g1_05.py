"""Helpers shared by the figures of G1, Chapter 5, "What alleles do"."""

import math

from _g1_01 import tag, w  # noqa: F401
from bhb.figlib import tint

CODE = "G1"

# flower colours: red is the accent, pink a light accent, white is white
RED = "accent"
PINK = tint("accent", 0.55)
WHITE = "white"


def petal_flower(c, x, y, r=0.3, fill=WHITE, outline="ink"):
    """A round five-petal flower centred at (x, y), with a petal fill of its own and an ink outline. Used for the
    red, pink and white snapdragon forms."""
    for a in range(0, 360, 72):
        px = x + r * math.cos(math.radians(a + 90))
        py = y + r * math.sin(math.radians(a + 90))
        c.circle((px, py), r * 0.52, color=outline, width=1.0, fill=fill)
    c.circle((x, y), r * 0.34, color=outline, width=1.0, fill=tint("ink", 0.4))


def mouse(c, x, y, s=0.4, fill=None, outline="ink"):
    """A small mouse seen from the side, the body a rounded oval, with one ear, an eye and a curling tail, rooted so
    that (x, y) is the middle of the body."""
    body = [(x + 1.15 * s * math.cos(math.radians(t)), y + 0.72 * s * math.sin(math.radians(t)))
            for t in range(0, 360, 20)]
    c.spline(body, color=outline, width=1.1, closed=True, fill=fill)
    c.circle((x + 0.95 * s, y + 0.5 * s), 0.3 * s, color=outline, width=1.0, fill=fill)   # head-top ear
    c.circle((x + 1.25 * s, y + 0.12 * s), 0.06 * s, color=outline, width=1.0, fill="ink")  # eye
    tail = [(x - 1.1 * s, y), (x - 1.7 * s, y + 0.25 * s), (x - 1.9 * s, y - 0.2 * s)]
    c.spline(tail, color=outline, width=0.9)


def blood_cell(c, x, y, r=0.34, a=False, b=False, outline="ink"):
    """A red blood cell as a disc, with the A antigen drawn as small filled squares on the rim and the B antigen as
    small filled triangles. No marks means the O cell."""
    c.circle((x, y), r, color=outline, width=1.1, fill=tint("accent", 0.4))
    c.circle((x, y), r * 0.42, color=outline, width=0.7, fill=tint("accent", 0.6))
    marks = []
    if a:
        marks += [90, 210, 330]
    if b:
        marks += [30, 150, 270]
    for ang in marks:
        px = x + r * math.cos(math.radians(ang))
        py = y + r * math.sin(math.radians(ang))
        if ang in (90, 210, 330) and a:
            c.polygon([(px - 0.07, py - 0.07), (px + 0.07, py - 0.07), (px + 0.07, py + 0.07),
                       (px - 0.07, py + 0.07)], fill="ink", color="ink", width=0.6)
        else:
            c.polygon([(px, py + 0.09), (px - 0.08, py - 0.06), (px + 0.08, py - 0.06)],
                      fill=outline, color=outline, width=0.6)


def bar(c, x, y0, y1, width, fill="accent", edge="ink"):
    """A vertical bar from y0 to y1, centred on x."""
    c.polygon([(x - width / 2, y0), (x + width / 2, y0), (x + width / 2, y1), (x - width / 2, y1)],
              fill=fill, color=edge, width=0.8)


def punnett(c, x0, y0, cell, top, side, body):
    """A two by two Punnett square with its top gametes and side gametes, rooted with the bottom-left corner of the
    four cells at (x0, y0). `body` is a function body(c, cx, cy, i, j) that draws cell (i, j)."""
    for k in range(3):
        c.segment((x0 + k * cell, y0), (x0 + k * cell, y0 + 2 * cell), color="muted", width=0.9)
        c.segment((x0, y0 + k * cell), (x0 + 2 * cell, y0 + k * cell), color="muted", width=0.9)
    for j, g in enumerate(top):
        c.text((x0 + (j + 0.5) * cell, y0 + 2 * cell + 0.22), g, pos="center", size="footnotesize", math=True)
    for i, g in enumerate(side):
        c.text((x0 - 0.22, y0 + (1.5 - i) * cell), g, pos="center", size="footnotesize", math=True)
    for i in range(2):
        for j in range(2):
            body(c, x0 + (j + 0.5) * cell, y0 + (1.5 - i) * cell, i, j)
