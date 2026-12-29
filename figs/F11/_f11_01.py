"""Helpers shared by the figures of F11, Chapter 1, "A hard case". The drawings are laid out in inches."""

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


def cross(c, x, y, r=0.05):
    c.segment((x - r, y), (x + r, y), color="ink", width=1.6)
    c.segment((x, y - r), (x, y + r), color="ink", width=1.6)


def house(c, x, y, s=0.3, windows=(True, True)):
    """A house with its floor at y; windows says which of the two windows is lit (white) or dark."""
    box(c, x - s / 2, y, x + s / 2, y + 0.7 * s, fill="white")
    c.path([(x - 0.6 * s, y + 0.7 * s), (x, y + 1.15 * s), (x + 0.6 * s, y + 0.7 * s)], closed=True, color="ink",
           width=1.0, fill=STONE)
    for k, lit in enumerate(windows or ()):
        m = x + (-0.25 + 0.5 * k) * s
        box(c, m - 0.12 * s, y + 0.24 * s, m + 0.12 * s, y + 0.5 * s, fill="white" if lit else "ink", width=0.7)


def walker(c, x, y, s=1.0, cloth=0.6):
    """A plain standing person, feet at y, 0.72 high at s = 1. No face and nobody in particular."""
    for d in (-1, 1):
        c.path([(x + d * 0.02 * s, y), (x + d * 0.09 * s, y), (x + d * 0.09 * s, y + 0.28 * s),
                (x + d * 0.01 * s, y + 0.28 * s)], closed=True, color="ink", width=0.7, fill=tint("ink", 0.6))
    c.rounded_rect(x - 0.12 * s, y + 0.25 * s, x + 0.12 * s, y + 0.54 * s, 0.05 * s, color="ink", width=0.8,
                   fill=tint("series1", cloth))
    c.circle((x, y + 0.63 * s), 0.085 * s, color="ink", width=0.8, fill="white")


def fork(c, x, y, s=1.0):
    """A path that forks."""
    for d in (-1, 1):
        c.spline([(x - 0.28 * s, y), (x - 0.05 * s, y), (x + 0.1 * s, y + d * 0.08 * s), (x + 0.28 * s, y + d * 0.16 * s)],
                 color="ink", width=1.4, arrow="->")
