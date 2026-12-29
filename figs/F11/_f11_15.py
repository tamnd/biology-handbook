"""Helpers shared by the figures of F11, Chapter 15, "Speaking up". The drawings are laid out in inches."""

from _f11_table import hx
from bhb.figlib import tint  # noqa: F401

CODE = "F11"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
SIZE = "footnotesize"      # the kit raises it to 9 pt
LINE = 0.165               # inches from one line of words to the next
GREY = hx("E4E6EA")
SAND = hx("FBF3E2")
WOOD = hx("E3D8C6")
TOP = hx("F3ECDF")
DARK = hx("3A3F46")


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


# ------------------------------------------------------------------------------------------ small drawings
def phone(c, x, y, h=0.4, lines=3):
    """A phone from the front with its middle at (x, y); grey lines stand for a message."""
    b = 0.55 * h
    c.rounded_rect(x - b / 2, y - h / 2, x + b / 2, y + h / 2, 0.09 * h, color="ink", width=1.0, fill=DARK)
    box(c, x - 0.41 * b, y - 0.41 * h, x + 0.41 * b, y + 0.41 * h, fill="white", width=0.5)
    for k in range(lines):
        yy = y + (0.24 - 0.5 * k / max(lines - 1, 1)) * h
        c.segment((x - 0.27 * b, yy), (x + (0.27 if k < lines - 1 else 0.05) * b, yy), color="muted", width=1.2)


def page(c, x, y, h=0.4, lines=4):
    """A sheet of paper from the front with its middle at (x, y)."""
    b = 0.74 * h
    box(c, x - b / 2, y - h / 2, x + b / 2, y + h / 2, fill="white")
    for k in range(lines):
        yy = y + (0.3 - 0.6 * k / max(lines - 1, 1)) * h
        c.segment((x - 0.34 * b, yy), (x + (0.34 if k < lines - 1 else 0.0) * b, yy), color="muted", width=0.8)


def door(c, x, y, h=0.4, open_=False):
    """A door in its frame with its floor at y."""
    b = 0.55 * h
    box(c, x - b / 2, y, x + b / 2, y + h, fill="white" if open_ else WOOD)
    if open_:
        c.path([(x - b / 2, y), (x - b / 2, y + h), (x + 0.12 * b, y + 0.88 * h), (x + 0.12 * b, y - 0.1 * h)],
               closed=True, color="ink", width=1.0, fill=WOOD)
        c.circle((x, y + 0.42 * h), 0.03 * h, color="ink", width=0.5, fill="ink")
    else:
        c.circle((x + 0.3 * b, y + 0.45 * h), 0.03 * h, color="ink", width=0.5, fill="ink")


def shield(c, x, y, h=0.4):
    """A shield with its middle at (x, y)."""
    r = 0.42 * h
    c.path([(x - r, y + 0.42 * h), (x, y + 0.5 * h), (x + r, y + 0.42 * h), (x + r, y - 0.05 * h),
            (x + 0.6 * r, y - 0.32 * h), (x, y - 0.5 * h), (x - 0.6 * r, y - 0.32 * h), (x - r, y - 0.05 * h)],
           closed=True, color="ink", width=1.1, fill=GREY)
    c.segment((x, y - 0.42 * h), (x, y + 0.43 * h), color="ink", width=0.8)


def range_mark(c, x, y, half=0.26):
    """A point with a bar on both sides: a number with its range."""
    c.segment((x - half, y), (x + half, y), color="ink", width=1.4)
    for d in (-1, 1):
        c.segment((x + d * half, y - 0.06), (x + d * half, y + 0.06), color="ink", width=1.4)
    c.circle((x, y), 0.055, color="ink", width=0.8, fill="ink")


def bubble(c, x0, y0, x1, y1, tail=0.1, side=0):
    """A speech bubble with its tail below, in the middle or towards one side."""
    m = (x0 + x1) / 2 + side * (x1 - x0) * 0.25
    c.path([(x0, y0), (m - 0.05, y0), (m + side * 0.07, y0 - tail), (m + 0.05, y0), (x1, y0), (x1, y1), (x0, y1)],
           closed=True, color="ink", width=1.0, fill="white")


def two_bubbles(c, x, y, s=1.0):
    bubble(c, x - 0.3 * s, y + 0.02 * s, x - 0.03 * s, y + 0.2 * s, tail=0.1 * s, side=-1)
    bubble(c, x + 0.03 * s, y - 0.1 * s, x + 0.3 * s, y + 0.08 * s, tail=0.1 * s, side=1)


def heads(c, x, y, n=5, step=0.125):
    """n heads behind a small table."""
    for k in range(n):
        xx = x + (k - (n - 1) / 2) * step
        c.rounded_rect(xx - 0.05, y - 0.1, xx + 0.05, y + 0.07, 0.03, color="ink", width=0.7,
                       fill=tint("series1", (0.4, 0.75, 0.55, 0.85, 0.65)[k % 5]))
        c.circle((xx, y + 0.12), 0.045, color="ink", width=0.7, fill="white")
    b = n * step / 2 + 0.03
    box(c, x - b, y - 0.13, x + b, y - 0.03, fill=WOOD)


def walker(c, x, y, s=1.0, cloth=0.6, pale=False):
    """A plain standing person, feet at y, 0.72 high at s = 1. No face and nobody in particular."""
    kw = dict(color="muted", width=0.6, dash="dashed") if pale else dict(color="ink", width=0.7)
    for d in () if pale else (-1, 1):
        c.path([(x + d * 0.02 * s, y), (x + d * 0.09 * s, y), (x + d * 0.09 * s, y + 0.28 * s),
                (x + d * 0.01 * s, y + 0.28 * s)], closed=True, fill=tint("ink", 0.6), **kw)
    c.rounded_rect(x - 0.12 * s, y + (0.0 if pale else 0.25) * s, x + 0.12 * s, y + 0.54 * s, 0.05 * s,
                   fill="white" if pale else tint("series1", cloth), **kw)
    c.circle((x, y + 0.63 * s), 0.085 * s, fill="white", **kw)


def house(c, x, y, s=0.3, windows=(True, True)):
    """A house with its floor at y; windows says which of the two windows is lit (white) or dark."""
    box(c, x - s / 2, y, x + s / 2, y + 0.7 * s, fill="white")
    c.path([(x - 0.6 * s, y + 0.7 * s), (x, y + 1.15 * s), (x + 0.6 * s, y + 0.7 * s)], closed=True, color="ink",
           width=1.0, fill=GREY)
    for k, lit in enumerate(windows or ()):
        m = x + (-0.25 + 0.5 * k) * s
        box(c, m - 0.12 * s, y + 0.24 * s, m + 0.12 * s, y + 0.5 * s, fill=SAND if lit else "ink", width=0.7)


def reed(c, x, y, h=0.3):
    """A stalk of reed with two leaves and its brown head."""
    c.segment((x, y), (x, y + h), color="series3", width=1.1)
    for d, a in ((-1, 0.35), (1, 0.5)):
        c.segment((x, y + a * h), (x + d * 0.22 * h, y + (a + 0.3) * h), color="series3", width=0.9)
    c.segment((x, y + 0.86 * h), (x, y + 1.05 * h), color="ink", width=2.0)


def lamp(c, x, y, h=1.0, side=1):
    """A street lamp with a pale cone of light below."""
    xx = x + side * 0.2
    c.path([(xx - 0.05, y + h - 0.05), (xx + 0.05, y + h - 0.05), (xx + 0.26, y), (xx - 0.26, y)], closed=True,
           color="light", width=0.4, fill=hx("FFF6D2"))
    c.segment((x, y), (x, y + h), color="ink", width=1.6)
    c.segment((x, y + h), (xx, y + h), color="ink", width=1.6)
    c.path([(xx - 0.09, y + h - 0.05), (xx + 0.09, y + h - 0.05), (xx + 0.05, y + h + 0.03), (xx - 0.05, y + h + 0.03)],
           closed=True, color="ink", width=0.8, fill=GREY)


def badge(c, x, y, n):
    """A number in a circle."""
    c.circle((x, y), 0.105, color="ink", width=1.1, fill="white")
    mid(c, x, y, str(n))
