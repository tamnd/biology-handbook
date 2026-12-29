"""Helpers shared by the figures of F11, Chapter 2, "Tools for judging". The drawings are laid out in inches."""

import math

from _f11_table import hx
from bhb.figlib import tint  # noqa: F401

CODE = "F11"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
SIZE = "footnotesize"      # the kit raises it to 9 pt
LINE = 0.165               # inches from one line of words to the next
STONE = hx("E4E6EA")       # a fact
VALUE = hx("FBF3E2")       # a value sentence
WOOD, WOOD_EDGE = hx("F3ECDF"), hx("E3D8C6")
SHADOW = hx("DDE0E5")

LENSES = ("results", "duties", "justice", "care")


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


def oval(x, y, rx, ry, a0=0.0, a1=360.0, n=60):
    return [(x + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             y + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def walker(c, x, y, s=1.0, cloth=0.6):
    """A plain standing person, feet at y, 0.72 high at s = 1. No face and nobody in particular."""
    for d in (-1, 1):
        c.path([(x + d * 0.02 * s, y), (x + d * 0.09 * s, y), (x + d * 0.09 * s, y + 0.28 * s),
                (x + d * 0.01 * s, y + 0.28 * s)], closed=True, color="ink", width=0.7, fill=tint("ink", 0.6))
    c.rounded_rect(x - 0.12 * s, y + 0.25 * s, x + 0.12 * s, y + 0.54 * s, 0.05 * s, color="ink", width=0.8,
                   fill=tint("series1", cloth))
    c.circle((x, y + 0.63 * s), 0.085 * s, color="ink", width=0.8, fill="white")


def lens(c, x, y, r, handle=0.8, angle=-52):
    """A lens: a round glass with a rim and a handle. Draw what it shows after it."""
    a = math.radians(angle)
    p, q = (x + r * math.cos(a), y + r * math.sin(a)), (x + (1 + handle) * r * math.cos(a), y + (1 + handle) * r * math.sin(a))
    c.segment(p, q, color="ink", width=4.2)
    c.circle((x, y), r, color="ink", width=2.0, fill="white")
    c.circle((x, y), r * 0.9, color="muted", width=0.6)


def sign(c, name, x, y, s=1.0):
    """The sign of a lens, about 0.36 wide at s = 1: a pile of coins that is counted, a barrier, a balance, two people."""
    if name == "results":
        for k, n in enumerate((2, 3, 4)):
            for j in range(n):
                a, b = x + (-0.15 + 0.15 * k) * s, y + (-0.15 + 0.085 * j) * s
                c.circle((a, b), 0.036 * s, color="ink", width=0.7, fill=tint("ink", 0.45))
    elif name == "duties":
        box(c, x - 0.17 * s, y - 0.16 * s, x - 0.11 * s, y + 0.13 * s, fill=tint("ink", 0.45), width=0.7)
        box(c, x + 0.13 * s, y - 0.16 * s, x + 0.17 * s, y + 0.06 * s, fill=tint("ink", 0.45), width=0.7)
        box(c, x - 0.2 * s, y + 0.02 * s, x + 0.2 * s, y + 0.1 * s, fill="white", width=0.8)
        for k in range(4):
            a = x + (-0.15 + 0.09 * k) * s
            c.path([(a, y + 0.02 * s), (a + 0.04 * s, y + 0.02 * s), (a + 0.07 * s, y + 0.1 * s), (a + 0.03 * s, y + 0.1 * s)],
                   closed=True, color="ink", width=0.3, fill="ink")
    elif name == "justice":
        c.segment((x, y - 0.15 * s), (x, y + 0.14 * s), color="ink", width=1.2)
        c.segment((x - 0.09 * s, y - 0.15 * s), (x + 0.09 * s, y - 0.15 * s), color="ink", width=1.2)
        c.segment((x - 0.16 * s, y + 0.12 * s), (x + 0.16 * s, y + 0.12 * s), color="ink", width=1.2)
        for d in (-1, 1):
            a = x + d * 0.16 * s
            for e in (-1, 1):
                c.segment((a, y + 0.12 * s), (a + e * 0.065 * s, y - 0.03 * s), color="ink", width=0.6)
            c.path([(a - 0.08 * s, y - 0.03 * s), (a + 0.08 * s, y - 0.03 * s), (a + 0.04 * s, y - 0.08 * s),
                    (a - 0.04 * s, y - 0.08 * s)], closed=True, color="ink", width=0.7, fill=tint("ink", 0.45))
    else:
        walker(c, x - 0.09 * s, y - 0.17 * s, 0.5 * s, 0.6)
        walker(c, x + 0.1 * s, y - 0.17 * s, 0.38 * s, 0.35)
        c.segment((x - 0.03 * s, y - 0.01 * s), (x + 0.055 * s, y - 0.045 * s), color="ink", width=1.4)


def slip(c, x, y, s=1.0, turn=0.0):
    """A folded slip of paper with one line on it."""
    a = math.radians(turn)

    def r(p, q):
        return (x + s * (p * math.cos(a) - q * math.sin(a)), y + s * (p * math.sin(a) + q * math.cos(a)))
    c.path([r(-0.09, -0.05), r(0.09, -0.05), r(0.09, 0.05), r(-0.09, 0.05)], closed=True, color="ink", width=0.7,
           fill="white")
    c.segment(r(-0.05, 0), r(0.05, 0), color="muted", width=0.7)


def bowl(c, x, y, s=1.0, slips=True):
    """A bowl from the side, its rim at y, 0.8 wide at s = 1, with folded slips above the rim."""
    if slips:
        for dx, dy, t in ((-0.24, 0.05, 20), (-0.08, 0.08, -15), (0.09, 0.06, 30), (0.25, 0.05, -25), (0.01, 0.17, 8),
                          (-0.15, 0.16, -35), (0.16, 0.16, -10)):
            slip(c, x + dx * s, y + dy * s, s, t)
    c.path([(x - 0.42 * s, y)] + oval(x, y, 0.38 * s, 0.34 * s, 180, 360) + [(x + 0.42 * s, y)], closed=True, color="ink",
           width=1.1, fill=WOOD_EDGE)
    c.path([(x - 0.16 * s, y - 0.31 * s), (x + 0.16 * s, y - 0.31 * s), (x + 0.18 * s, y - 0.38 * s),
            (x - 0.18 * s, y - 0.38 * s)], closed=True, color="ink", width=1.0, fill=WOOD_EDGE)


def chair_top(c, x, y, face, s=1.0):
    """A chair from above. face is the side of the table: up, down, left or right of the chair."""
    dx, dy = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}[face]
    h = 0.17 * s
    c.rounded_rect(x - h, y - h, x + h, y + h, 0.04 * s, color="ink", width=0.9, fill=WOOD)
    bx, by = x - dx * 0.19 * s, y - dy * 0.19 * s
    if dy:
        c.rounded_rect(bx - 0.19 * s, by - 0.04 * s, bx + 0.19 * s, by + 0.04 * s, 0.03 * s, color="ink", width=0.9,
                       fill=WOOD_EDGE)
    else:
        c.rounded_rect(bx - 0.04 * s, by - 0.19 * s, bx + 0.04 * s, by + 0.19 * s, 0.03 * s, color="ink", width=0.9,
                       fill=WOOD_EDGE)


def bed_top(c, x, y, s=1.0):
    """An empty bed from above, 0.72 by 0.4 at s = 1, the pillow on the left, and a machine beside its head."""
    box(c, x - 0.36 * s, y - 0.2 * s, x + 0.36 * s, y + 0.2 * s, fill="white", width=0.9)
    c.rounded_rect(x - 0.32 * s, y - 0.13 * s, x - 0.18 * s, y + 0.13 * s, 0.04 * s, color="ink", width=0.7,
                   fill=tint("ink", 0.88))
    box(c, x - 0.1 * s, y - 0.2 * s, x + 0.36 * s, y + 0.2 * s, fill=tint("ink", 0.8), width=0.7)
    c.segment((x - 0.02 * s, y - 0.2 * s), (x - 0.02 * s, y + 0.2 * s), color="ink", width=0.5)


def machine_top(c, x, y, s=1.0):
    """The machine: a tank with a round drum and two tubes."""
    c.rounded_rect(x - 0.17 * s, y - 0.12 * s, x + 0.17 * s, y + 0.12 * s, 0.03 * s, color="ink", width=0.9, fill=STONE)
    c.circle((x - 0.05 * s, y), 0.075 * s, color="ink", width=0.8, fill="white")
    c.circle((x - 0.05 * s, y), 0.025 * s, color="ink", width=0.6, fill="ink")
    for d in (-1, 1):
        c.circle((x + 0.1 * s, y + d * 0.045 * s), 0.018 * s, color="ink", width=0.6, fill="white")
