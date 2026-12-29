"""Helpers shared by the figures of F11, Chapter 11, "Working safely". The drawings are laid out in inches."""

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


def camera(c, x, y, s=1.0):
    """A camera from the front, its foot at y, 0.7 wide and 0.52 high at s = 1."""
    box(c, x - 0.14 * s, y + 0.4 * s, x + 0.14 * s, y + 0.52 * s, fill=hx("5A6069"))
    c.rounded_rect(x - 0.35 * s, y, x + 0.35 * s, y + 0.42 * s, 0.05 * s, color="ink", width=1.0, fill=hx("8A919C"))
    c.circle((x, y + 0.2 * s), 0.16 * s, color="ink", width=1.0, fill=hx("3A3F46"))
    c.circle((x, y + 0.2 * s), 0.09 * s, color="ink", width=0.8, fill=hx("C9D3E0"))
    c.circle((x + 0.26 * s, y + 0.33 * s), 0.035 * s, color="ink", width=0.7, fill="white")


def cup(c, x, y, s=1.0):
    """A cup with an ear on the right, its foot at y, 0.36 wide and 0.3 high at s = 1."""
    c.circle((x + 0.2 * s, y + 0.16 * s), 0.08 * s, color="ink", width=1.0)
    c.path([(x - 0.13 * s, y), (x + 0.13 * s, y), (x + 0.18 * s, y + 0.3 * s), (x - 0.18 * s, y + 0.3 * s)],
           closed=True, color="ink", width=1.0, fill="white")


def field_lamp(c, x, y, s=1.0):
    """A lamp on a post, its foot at y, 0.6 high at s = 1."""
    c.segment((x, y), (x, y + 0.42 * s), color="ink", width=1.4)
    c.path([(x - 0.17 * s, y + 0.42 * s), (x + 0.17 * s, y + 0.42 * s), (x + 0.07 * s, y + 0.58 * s),
            (x - 0.07 * s, y + 0.58 * s)], closed=True, color="ink", width=1.0, fill=tint("series3", 0.5))
