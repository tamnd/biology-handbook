"""Helpers shared by the figures of F11, Chapter 14, "New powers". The drawings are laid out in inches."""

import csv
import math
from pathlib import Path

from bhb.figlib import tint  # noqa: F401

CODE = "F11"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
SIZE = "footnotesize"
LINE = 0.165               # inches from one line of words to the next
DATA = Path(__file__).resolve().parents[2] / "data/F11/two-author-lists/extract"


def hx(h):
    """A colour RRGGBB in the form that the drawing program takes as a fill."""
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"{{rgb,255:red,{r};green,{g};blue,{b}}}"


WOOD, WOOD2, GLASS = hx("F3ECDF"), hx("E3D8C6"), hx("EAF1F6")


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


def bracket(c, x0, x1, y, d=0.08):
    """A flat bracket from x0 to x1 at height y; its ends point up by d."""
    c.path([(x0, y + d), (x0, y), (x1, y), (x1, y + d)], color="ink", width=1.0)


FINGERS = [((-0.27, -0.02), (-0.40, 0.33), 0.065), ((-0.11, 0.05), (-0.17, 0.52), 0.07),
           ((0.05, 0.05), (0.06, 0.57), 0.072), ((0.20, 0.0), (0.28, 0.47), 0.068), ((0.24, -0.33), (0.56, 0.02), 0.075)]


def hand(c, x, y, s=1.0, side=1, width=1.2, fill="white"):
    """A hand with the fingers up, the drawing of F3, Chapter 5. The thumb is at the right for side = 1."""
    pts = [(-0.21, -0.72), (-0.3, -0.4)]
    for (bx, by), (tx, ty), h in FINGERS:
        a = math.atan2(ty - by, tx - bx)
        nx, ny = -math.sin(a), math.cos(a)
        pts.append((bx + h * nx, by + h * ny))
        for k in range(9):
            t = a + math.pi / 2 - math.pi * k / 8
            pts.append((tx + h * math.cos(t), ty + h * math.sin(t)))
        pts.append((bx - h * nx, by - h * ny))
    pts += [(0.2, -0.5), (0.17, -0.72)]
    c.path([(x + s * side * px, y + s * py) for px, py in pts], closed=True, color="ink", width=width, fill=fill)


def sheet(c, x, y, wide, high, rows=5, fill="white", names=False):
    """A page with its middle at (x, y): grey lines for its words; names puts a dot before each line."""
    box(c, x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, fill=fill, width=0.9)
    for k in range(rows):
        h = y + high / 2 - high * (k + 0.8) / (rows + 0.6)
        x0 = x - 0.38 * wide
        if names:
            c.point((x0, h), color="ink", r=0.8)
            x0 += 0.12 * wide
        c.segment((x0, h), (x + 0.38 * wide, h), color="muted", width=0.7)


def parcel(c, x, y, s=1.0):
    """A small parcel with a strip of tape, middle at (x, y)."""
    box(c, x - 0.24 * s, y - 0.16 * s, x + 0.24 * s, y + 0.16 * s, fill=WOOD2, width=0.9)
    box(c, x - 0.035 * s, y - 0.16 * s, x + 0.035 * s, y + 0.16 * s, fill=WOOD, width=0.6)


def screen(c, x, y, s=1.0):
    """A screen on a foot with a line of text and a cursor, middle at (x, y)."""
    box(c, x - 0.27 * s, y - 0.1 * s, x + 0.27 * s, y + 0.23 * s, fill=GLASS, width=1.0)
    c.segment((x, y - 0.1 * s), (x, y - 0.19 * s), color="ink", width=1.4)
    c.segment((x - 0.12 * s, y - 0.19 * s), (x + 0.12 * s, y - 0.19 * s), color="ink", width=1.4)
    c.segment((x - 0.19 * s, y + 0.13 * s), (x + 0.1 * s, y + 0.13 * s), color="muted", width=0.8)
    c.segment((x - 0.19 * s, y + 0.03 * s), (x - 0.06 * s, y + 0.03 * s), color="muted", width=0.8)
    c.segment((x - 0.02 * s, y - 0.01 * s), (x - 0.02 * s, y + 0.07 * s), color="ink", width=1.0)


def crossing(c, x, y, s=1.0):
    """Two lines that cross, the small form of the dilemma."""
    c.path([(x - 0.27 * s, y + 0.2 * s), (x - 0.27 * s, y - 0.18 * s), (x + 0.27 * s, y - 0.18 * s)], color="ink", width=0.9)
    c.segment((x - 0.23 * s, y - 0.13 * s), (x + 0.23 * s, y + 0.17 * s), color="ink", width=1.3)
    c.segment((x - 0.23 * s, y + 0.17 * s), (x + 0.23 * s, y - 0.13 * s), color="ink", width=1.3, dash="dashed")


def rows(name, column):
    """The rows of one of our tables with a count above zero: (label, count), the largest first."""
    with open(DATA / name, encoding="utf-8", newline="") as f:
        got = [(r[next(iter(r))], int(r[column])) for r in csv.DictReader(f)]
    return sorted(((a, n) for a, n in got if n), key=lambda t: (-t[1], t[0]))
