"""Helpers shared by the figures of F9, Chapter 10, "Bodies used". The drawings are laid out in inches."""

from bhb.figlib import tint  # noqa: F401

CODE = "F9"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
SIZE = "footnotesize"
LINE = 0.165               # inches from one line of words to the next


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, pos="right", color="ink", step=LINE):
    """Lines of words under each other; the first stands at height y."""
    for k, line in enumerate((lines,) if isinstance(lines, str) else lines):
        c.text((x, y - k * step), line, pos=pos, size=SIZE, color=color)


def box(c, x0, y0, x1, y1, fill=None, color="ink", width=1.0, dash="solid"):
    """A rectangle with square corners."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=color, width=width, fill=fill, dash=dash)


def bracket(c, x0, x1, y, d=0.08, color="ink"):
    """A flat bracket from x0 to x1 at height y; its ends point up by d (down when d is below zero)."""
    c.path([(x0, y + d), (x0, y), (x1, y), (x1, y + d)], color=color, width=1.0)


def dish(c, x, y, r=0.24, dots=True):
    """A round culture dish seen from above, with a few dots for the cells."""
    c.circle((x, y), r, color="ink", width=1.0, fill="white")
    c.circle((x, y), 0.84 * r, color="muted", width=0.6)
    if dots:
        for dx, dy in ((-0.4, 0.2), (0.1, 0.45), (0.42, 0.0), (-0.1, -0.1), (-0.3, -0.45), (0.25, -0.42)):
            c.circle((x + dx * r, y + dy * r), 0.1 * r, color="accent", width=0.6, fill="accent")


def axis(c, x0, x1, at, years, labelled, y=0.0):
    """A time line from x0 to x1 with a tick for each of `years` and a number under those in `labelled`."""
    c.segment((x0, y), (x1, y), color="ink", width=1.0, arrow="->")
    for year in years:
        c.segment((at(year), y - 0.045), (at(year), y + 0.045), color="muted", width=0.7)
        if year in labelled:
            c.text((at(year), y - 0.15), str(year), pos="center", size=SIZE, color="mutedtext", math=False)


def leader(c, x, y, y0=0.0, r=2.0):
    """A dot on the time line and a thin line to the height of its words."""
    c.segment((x, y0), (x, y), color="muted", width=0.7)
    c.point((x, y0), color="ink", r=r)
