"""Helpers shared by the figures of F11, Chapter 3, "Never again". The drawings are laid out in inches.

A harm is a circle with a dark outline, a rule is a square in series5 (law and rules), and a lens stands for looking."""

from _f11_table import hx
from bhb.figlib import tint

CODE = "F11"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
SIZE = "footnotesize"      # the kit raises it to 9 pt
LINE = 0.165               # inches from one line of words to the next
PAPER = hx("FBF8F0")


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, pos="right", color="ink", step=LINE, size=SIZE):
    """Lines of words under each other; the first stands at height y."""
    for k, line in enumerate((lines,) if isinstance(lines, str) else lines):
        c.text((x, y - k * step), line, pos=pos, size=size, color=color)


def mid(c, x, y, lines, pos="center", color="ink", step=LINE, size=SIZE):
    """Lines of words with their middle at the height y."""
    lines = (lines,) if isinstance(lines, str) else lines
    words(c, x, y + (len(lines) - 1) * step / 2, lines, pos=pos, color=color, step=step, size=size)


def box(c, x0, y0, x1, y1, fill=None, color="ink", width=1.0, dash="solid"):
    """A rectangle with square corners."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=color, width=width, fill=fill, dash=dash)


def harm(c, x, y, r=0.06):
    c.circle((x, y), r, color="ink", width=1.2, fill=tint("ink", 0.45))


def rule(c, x, y, r=0.06):
    box(c, x - r, y - r, x + r, y + r, fill=tint("series5", 0.6), color="series5", width=1.4)


def lens(c, x, y, r=0.13, handle=0.16, fill=None):
    """A lens: a circle with a handle to the lower right."""
    d = 0.707
    c.segment((x + d * r, y - d * r), (x + d * (r + handle), y - d * (r + handle)), color="ink", width=2.6)
    c.circle((x, y), r, color="ink", width=1.4, fill=fill)


def page(c, x0, y0, x1, y1, lines=(), fill="white", dash="solid"):
    """A page with grey lines for its words; `lines` holds heights above y0."""
    box(c, x0, y0, x1, y1, fill=fill, dash=dash)
    for h in lines:
        c.segment((x0 + 0.08, y0 + h), (x1 - 0.08, y0 + h), color="muted", width=0.8)


def calendar(c, x, y, s=0.4, cols=4, rows=3):
    """A leaf of a calendar with its lower left corner at (x, y) and the width s."""
    h = 0.9 * s
    box(c, x, y, x + s, y + h, fill="white")
    box(c, x, y + h - 0.2 * s, x + s, y + h, fill=tint("ink", 0.7))
    for i in range(cols):
        for j in range(rows):
            a, b = x + s * (0.17 + 0.22 * i), y + s * (0.13 + 0.2 * j)
            c.circle((a, b), 0.045 * s, color="muted", width=0.6, fill=tint("ink", 0.75))


def walker(c, x, y, s=1.0, cloth=0.6):
    """A plain standing person, feet at y, 0.72 high at s = 1. No face and nobody in particular."""
    for d in (-1, 1):
        c.path([(x + d * 0.02 * s, y), (x + d * 0.09 * s, y), (x + d * 0.09 * s, y + 0.28 * s),
                (x + d * 0.01 * s, y + 0.28 * s)], closed=True, color="ink", width=0.7, fill=tint("ink", 0.6))
    c.rounded_rect(x - 0.12 * s, y + 0.25 * s, x + 0.12 * s, y + 0.54 * s, 0.05 * s, color="ink", width=0.8,
                   fill=tint("series1", cloth))
    c.circle((x, y + 0.63 * s), 0.085 * s, color="ink", width=0.8, fill="white")


def tick(c, x, y, r=0.06):
    c.path([(x - r, y), (x - 0.3 * r, y - 0.7 * r), (x + r, y + r)], color="ink", width=1.6)


def clock(c, x, y, r=0.17):
    """A clock that shows eight."""
    c.circle((x, y), r, color="ink", width=1.2, fill="white")
    c.segment((x, y), (x, y + 0.75 * r), color="ink", width=1.2)
    c.segment((x, y), (x - 0.45 * r, y - 0.26 * r), color="ink", width=1.6)
