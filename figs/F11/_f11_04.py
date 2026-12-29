"""Helpers shared by the figures of F11, Chapter 4, "Yes, no and not now". The drawings are laid out in inches."""

from _f11_table import hx  # noqa: F401
from bhb.figlib import tint

CODE = "F11"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
SIZE = "footnotesize"      # the kit raises it to 9 pt
LINE = 0.165               # inches from one line of words to the next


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


def bubble(c, x0, y0, x1, y1, tail=0.12):
    """A speech bubble with its tail below."""
    m = (x0 + x1) / 2
    c.path([(x0, y0), (m - 0.07, y0), (m - 0.02, y0 - tail), (m + 0.05, y0), (x1, y0), (x1, y1), (x0, y1)],
           closed=True, color="ink", width=1.0, fill="white")


def walker(c, x, y, s=1.0, cloth=0.6):
    """A plain standing person, feet at y, 0.72 high at s = 1. No face and nobody in particular."""
    for d in (-1, 1):
        c.path([(x + d * 0.02 * s, y), (x + d * 0.09 * s, y), (x + d * 0.09 * s, y + 0.28 * s),
                (x + d * 0.01 * s, y + 0.28 * s)], closed=True, color="ink", width=0.7, fill=tint("ink", 0.6))
    c.rounded_rect(x - 0.12 * s, y + 0.25 * s, x + 0.12 * s, y + 0.54 * s, 0.05 * s, color="ink", width=0.8,
                   fill=tint("series1", cloth))
    c.circle((x, y + 0.63 * s), 0.085 * s, color="ink", width=0.8, fill="white")


def tube(c, x, y, h=0.4, r=0.075):
    """A small tube with a cap and a label, its foot at y."""
    c.path([(x - r, y + h), (x - r, y + r), (x - 0.6 * r, y + 0.25 * r), (x, y), (x + 0.6 * r, y + 0.25 * r),
            (x + r, y + r), (x + r, y + h)], closed=True, color="ink", width=1.0, fill="white")
    c.path([(x - r, y + 0.1 * h), (x + r, y + 0.1 * h), (x + r, y + 0.32 * h), (x - r, y + 0.32 * h)], closed=True,
           color="ink", width=0.5, fill=tint("series4", 0.5))
    box(c, x - 1.35 * r, y + h, x + 1.35 * r, y + h + 0.07, fill=tint("ink", 0.6), width=0.8)
    box(c, x - r, y + 0.45 * h, x + r, y + 0.8 * h, fill=hx("F3ECDF"), width=0.7)
