"""Helpers shared by the figures of F11, Chapter 7, "The start and the end of life". The drawings are laid out in inches."""

import math

from _f11_table import hx
from bhb.figlib import tint  # noqa: F401

CODE = "F11"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
SIZE = "footnotesize"      # the kit raises it to 9 pt
LINE = 0.165               # inches from one line of words to the next
STONE = hx("E4E6EA")           # a fact
VALUE = hx("FBF3E2")           # a value sentence
CELL = hx("F6DDC4")            # a cell of an embryo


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


def card(c, x, y, lines, wide=1.0, high=0.36, fill="white", dash="solid", r=0.07):
    """A box with round corners and words in its middle (x, y)."""
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, r, color="ink", width=1.1, fill=fill, dash=dash)
    mid(c, x, y, lines)


def go(c, p, q, width=1.4):
    """An arrow from p to q."""
    c.segment(p, q, color="ink", width=width, arrow="->")


def stone(c, x0, y0, x1, y1, kind="fact", r=0.07):
    """A stone of an argument: a fact is grey, a value sentence has a double outline."""
    c.rounded_rect(x0, y0, x1, y1, r, color="ink", width=1.0, fill=VALUE if kind == "value" else STONE)
    if kind == "value":
        d = 0.045
        c.rounded_rect(x0 + d, y0 + d, x1 - d, y1 - d, r - 0.02, color="ink", width=0.8)


# ------------------------------------------------------------------------------------------ small drawings
def post(c, x, y0, y1, gap=0.045):
    """The line that people drew: two posts side by side."""
    for d in (-gap / 2, gap / 2):
        c.segment((x + d, y0), (x + d, y1), color="ink", width=1.4)


def oval(x, y, rx, ry, n=48):
    return [(x + rx * math.cos(2 * math.pi * k / n), y + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]


def one_cell(c, x, y, r=0.17):
    c.circle((x, y), r, color="ink", width=1.0, fill=CELL)
    c.circle((x, y), 0.3 * r, color="ink", width=0.7, fill="white")


def ball(c, x, y, r=0.17):
    """A ball of cells."""
    s = 0.36 * r
    for px, py in ((-1.55, 0.75), (0, 1.6), (1.55, 0.75), (-1.55, -0.85), (0, -1.6), (1.55, -0.85), (0, 0)):
        c.circle((x + px * s, y + py * s), 0.4 * r, color="ink", width=0.8, fill=CELL)


def hollow(c, x, y, r=0.2):
    """A hollow ball of cells with a small group of cells inside."""
    c.circle((x, y), r, color="ink", width=0.9, fill="white")
    n = 14
    for k in range(n):
        a = 2 * math.pi * k / n
        c.circle((x + 0.88 * r * math.cos(a), y + 0.88 * r * math.sin(a)), 0.19 * r, color="ink", width=0.6, fill=CELL)
    for px, py in ((-0.25, 0.5), (0.05, 0.6), (0.3, 0.45), (0.0, 0.3)):
        c.circle((x + px * r, y + py * r), 0.17 * r, color="ink", width=0.6, fill="ink")


def disc(c, x, y, rx=0.15, ry=0.22):
    """The oval disc with its streak."""
    c.path(oval(x, y, rx, ry), closed=True, color="ink", width=1.0, fill=CELL)
    c.segment((x, y - 0.85 * ry), (x, y + 0.05 * ry), color="ink", width=2.2)


def ring(c, x, y, r=0.17):
    """A ring with a gap: the ring of breath and blood is broken at the brain."""
    c.arc((x, y), r, 125, 415, color="ink", width=1.6, arrow="->")
    c.circle((x, y + r), 0.05, color="ink", width=0.9, fill="white", dash="dashed")


def gift(c, x, y, s=1.0):
    """Two open hands with a round thing between them."""
    for d in (-1, 1):
        pts = ((0.36, 0.06), (0.35, -0.05), (0.24, -0.15), (0.03, -0.17), (0.03, -0.11), (0.13, -0.08), (0.2, 0.0), (0.27, 0.1))
        c.spline([(x + d * px * s, y + py * s) for px, py in pts], closed=True, color="ink", width=1.0, fill=CELL)
    c.circle((x, y + 0.1 * s), 0.095 * s, color="ink", width=1.0, fill=tint("series1", 0.4))


def lamp_and_chair(c, x, y, s=1.0):
    """A lamp that is lit, beside an empty chair. The floor is at y."""
    c.segment((x - 0.2 * s, y), (x - 0.2 * s, y + 0.3 * s), color="ink", width=1.2)
    c.segment((x - 0.27 * s, y), (x - 0.13 * s, y), color="ink", width=1.6)
    c.path([(x - 0.31 * s, y + 0.28 * s), (x - 0.09 * s, y + 0.28 * s), (x - 0.14 * s, y + 0.45 * s),
            (x - 0.26 * s, y + 0.45 * s)], closed=True, color="ink", width=0.9, fill=hx("FBE7A8"))
    for a, b in (((0.03, 0.0), (0.03, 0.42)), ((0.25, 0.0), (0.25, 0.19)), ((0.03, 0.19), (0.27, 0.19))):
        c.segment((x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s), color="ink", width=1.8)
