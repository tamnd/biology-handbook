"""Helpers shared by the figures of F11, Chapter 6, "Editing people". The drawings are laid out in inches."""

from _f11_table import hx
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
def walker(c, x, y, s=1.0, cloth=0.6):
    """A plain standing person, feet at y, 0.72 high at s = 1. No face and nobody in particular."""
    for d in (-1, 1):
        c.path([(x + d * 0.02 * s, y), (x + d * 0.09 * s, y), (x + d * 0.09 * s, y + 0.28 * s),
                (x + d * 0.01 * s, y + 0.28 * s)], closed=True, color="ink", width=0.7, fill=tint("ink", 0.6))
    c.rounded_rect(x - 0.12 * s, y + 0.25 * s, x + 0.12 * s, y + 0.54 * s, 0.05 * s, color="ink", width=0.8,
                   fill=tint("series1", cloth))
    c.circle((x, y + 0.63 * s), 0.085 * s, color="ink", width=0.8, fill="white")


def drop(c, x, y, s=1.0, fill=None):
    """A drop with its middle at (x, y), 0.3 high at s = 1."""
    c.spline([(x, y + 0.17 * s), (x + 0.06 * s, y + 0.04 * s), (x + 0.1 * s, y - 0.05 * s), (x + 0.06 * s, y - 0.13 * s),
              (x, y - 0.15 * s), (x - 0.06 * s, y - 0.13 * s), (x - 0.1 * s, y - 0.05 * s), (x - 0.06 * s, y + 0.04 * s)],
             closed=True, color="ink", width=1.0, fill=fill or tint("series1", 0.6))


def member(c, x, y, sex, dot=False, r=0.12):
    """One person in a family tree: a circle (f), a square (m) or a diamond (x). A dot inside marks the change."""
    if sex == "f":
        c.circle((x, y), r, color="ink", width=1.1, fill="white")
    elif sex == "m":
        box(c, x - r, y - r, x + r, y + r, fill="white", width=1.1)
    else:
        q = 1.3 * r
        c.path([(x - q, y), (x, y - q), (x + q, y), (x, y + q)], closed=True, color="ink", width=1.1, fill="white")
    if dot:
        c.circle((x, y), 0.5 * r, color="series1", width=0.6, fill="series1")
