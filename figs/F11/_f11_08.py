"""Helpers shared by the figures of F11, Chapter 8, "Animals". The drawings are laid out in inches."""

import math

from _f11_table import hx, mouse, table  # noqa: F401
from bhb.figlib import tint  # noqa: F401

CODE = "F11"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
SIZE = "footnotesize"      # the kit raises it to 9 pt
LINE = 0.165               # inches from one line of words to the next
STONE = hx("E4E6EA")           # a fact
VALUE = hx("FBF3E2")           # a value sentence


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, pos="right", color="ink", step=LINE):
    """Lines of words under each other; the first stands at height y."""
    for k, line in enumerate((lines,) if isinstance(lines, str) else lines):
        c.text((x, y - k * step), line, pos=pos, size=SIZE, color=color)


def mid(c, x, y, lines, color="ink", step=LINE):
    """Lines of words in the middle of the point (x, y)."""
    lines = (lines,) if isinstance(lines, str) else lines
    words(c, x, y + (len(lines) - 1) * step / 2, lines, pos="center", color=color, step=step)


def box(c, x0, y0, x1, y1, fill=None, color="ink", width=1.0, dash="solid"):
    """A rectangle with square corners."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=color, width=width, fill=fill, dash=dash)


def stone(c, x0, y0, x1, y1, kind="fact", r=0.07):
    """A stone of an argument: a fact is grey, a value sentence has a double outline, a missing one is dashed."""
    if kind == "missing":
        c.rounded_rect(x0, y0, x1, y1, r, color="ink", width=1.2, dash="dashed", fill="white")
        return
    c.rounded_rect(x0, y0, x1, y1, r, color="ink", width=1.0, fill=VALUE if kind == "value" else STONE)
    if kind == "value":
        d = 0.045
        c.rounded_rect(x0 + d, y0 + d, x1 - d, y1 - d, r - 0.02, color="ink", width=0.8)


def slab(c, x0, y0, x1, y1):
    """The conclusion: a flat slab that lies on the stones."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=1.4, fill=hx("CDD1D8"))


# ------------------------------------------------------------------------------------------ small drawings
def dots(c, x, y, r=0.035, colors=("muted", "ink")):
    """Two groups of six dots: the two groups of a trial."""
    for g, col in enumerate(colors):
        for i in range(2):
            for j in range(3):
                c.circle((x + (-0.2 if g == 0 else 0.1) + 0.1 * i, y - 0.1 + 0.1 * j), r, color="ink", width=0.7,
                         fill=tint(col, 0.75 if g == 0 else 0.2))


def bubble(c, x0, y0, x1, y1, tail=0.12):
    """A speech bubble with its tail below."""
    m = (x0 + x1) / 2
    c.path([(x0, y0), (m - 0.07, y0), (m - 0.02, y0 - tail), (m + 0.05, y0), (x1, y0), (x1, y1), (x0, y1)],
           closed=True, color="ink", width=1.0, fill="white")


def globe(c, x, y, r=0.17):
    c.circle((x, y), r, color="ink", width=1.0, fill="white")
    c.segment((x - r, y), (x + r, y), color="muted", width=0.7)
    c.segment((x, y - r), (x, y + r), color="muted", width=0.7)
    c.spline([(x, y - r), (x - 0.5 * r, y - 0.5 * r), (x - 0.62 * r, y), (x - 0.5 * r, y + 0.5 * r), (x, y + r)],
             color="muted", width=0.7)
    c.spline([(x, y - r), (x + 0.5 * r, y - 0.5 * r), (x + 0.62 * r, y), (x + 0.5 * r, y + 0.5 * r), (x, y + r)],
             color="muted", width=0.7)


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def oval(x, y, rx, ry, a0=0.0, a1=360.0, n=48):
    return [(x + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             y + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def nest(c, x, y, s=1.0):
    """A round heap of paper strips with its floor at y, 0.62 s wide."""
    c.path([(x - 0.31 * s, y), *oval(x, y, 0.31 * s, 0.24 * s, 180, 0), (x + 0.31 * s, y)], closed=True, color="ink",
           width=0.9, fill=hx("F6EFDC"))
    for a, b, h in ((-0.27, -0.05, 0.05), (-0.2, 0.08, 0.12), (0.0, 0.26, 0.06), (-0.1, 0.16, 0.18), (0.04, 0.22, 0.12)):
        c.spline([(x + a * s, y + h * s), (x + (a + b) / 2 * s, y + (h + 0.035) * s), (x + b * s, y + (h - 0.01) * s)],
                 color="muted", width=0.9)


def tunnel(c, x, y, s=1.0):
    """A short tube that lies on the floor y, 0.6 s long."""
    c.path([(x - 0.3 * s, y), (x + 0.24 * s, y), *oval(x + 0.24 * s, y + 0.13 * s, 0.06 * s, 0.13 * s, -90, 90),
            (x - 0.3 * s, y + 0.26 * s)], closed=True, color="ink", width=0.9, fill=hx("E6EDF2"))
    c.path(oval(x - 0.3 * s, y + 0.13 * s, 0.06 * s, 0.13 * s), closed=True, color="ink", width=0.9, fill=hx("AEB8C1"))


def form(c, x, y, s=1.0, rows=3):
    """A sheet with rows of a number and an empty line; (x, y) is its middle."""
    box(c, x - 0.17 * s, y - 0.21 * s, x + 0.17 * s, y + 0.21 * s, fill="white", width=0.9)
    for k in range(rows):
        h = y + (0.12 - 0.12 * k) * s
        c.circle((x - 0.1 * s, h), 0.018 * s, color="ink", width=0.6, fill="ink")
        c.segment((x - 0.05 * s, h), (x + 0.12 * s, h), color="muted", width=0.9)


def balance(c, x, y, s=1.0, tilt=0.03):
    """A pair of scales with its foot at y, 0.42 s high."""
    top = y + 0.38 * s
    c.segment((x, y), (x, top), color="ink", width=1.3)
    c.segment((x - 0.1 * s, y), (x + 0.1 * s, y), color="ink", width=1.8)
    c.segment((x - 0.23 * s, top + tilt * s), (x + 0.23 * s, top - tilt * s), color="ink", width=1.3)
    for d in (-1, 1):
        px, py = x + d * 0.23 * s, top - d * tilt * s
        for e in (-1, 1):
            c.segment((px, py), (px + e * 0.08 * s, py - 0.17 * s), color="ink", width=0.7)
        c.path(oval(px, py - 0.17 * s, 0.09 * s, 0.05 * s, 180, 360), closed=True, color="ink", width=0.9, fill=STONE)


def dish(c, x, y, s=1.0):
    """A round dish from the side and above with cells in it; (x, y) is its middle."""
    c.path([(x - 0.24 * s, y + 0.02 * s), *oval(x, y - 0.06 * s, 0.24 * s, 0.09 * s, 180, 360),
            (x + 0.24 * s, y + 0.02 * s)], closed=True, color="ink", width=0.9, fill="white")
    c.path(oval(x, y + 0.02 * s, 0.24 * s, 0.09 * s), closed=True, color="ink", width=0.9, fill=hx("F9E3E0"))
    for px, py in ((-0.12, 0.03), (-0.04, 0.0), (0.04, 0.05), (0.12, 0.02), (0.02, -0.03)):
        c.circle((x + px * s, y + (0.02 + py * 0.9) * s), 0.02 * s, color="ink", width=0.5, fill=tint("ink", 0.6))


def head_front(c, x, y, s=1.0):
    """The head of a calm mouse from the front; (x, y) lies between the eyes, 1.6 s wide with the ears."""
    fur, inner = tint("series2", 0.6), tint("series2", 0.82)
    for d in (-1, 1):
        c.path(oval(x + d * 0.48 * s, y + 0.42 * s, 0.31 * s, 0.33 * s), closed=True, color="ink", width=1.0, fill=fur)
        c.path(oval(x + d * 0.48 * s, y + 0.41 * s, 0.21 * s, 0.23 * s), closed=True, color="ink", width=0.6, fill=inner)
    c.spline([(x, y + 0.36 * s), (x + 0.3 * s, y + 0.25 * s), (x + 0.43 * s, y - 0.02 * s), (x + 0.36 * s, y - 0.3 * s),
              (x + 0.17 * s, y - 0.5 * s), (x, y - 0.56 * s), (x - 0.17 * s, y - 0.5 * s), (x - 0.36 * s, y - 0.3 * s),
              (x - 0.43 * s, y - 0.02 * s), (x - 0.3 * s, y + 0.25 * s)], closed=True, color="ink", width=1.0, fill=fur)
    for d in (-1, 1):
        for ang in (18, 2, -14, -30):
            a = math.radians(ang)
            c.segment((x + d * 0.12 * s, y - 0.4 * s), (x + d * (0.12 + 0.62 * math.cos(a)) * s,
                      y + (-0.4 + 0.62 * math.sin(a)) * s), color="muted", width=0.6)
        c.circle((x + d * 0.22 * s, y), 0.085 * s, color="ink", width=0.8, fill="ink")
        c.circle((x + d * 0.22 * s + 0.025 * s, y + 0.03 * s), 0.022 * s, color="white", width=0.4, fill="white")
    c.path(oval(x, y - 0.38 * s, 0.075 * s, 0.05 * s), closed=True, color="ink", width=0.8, fill=hx("E9A9A0"))
    c.segment((x, y - 0.43 * s), (x, y - 0.48 * s), color="ink", width=0.8)
