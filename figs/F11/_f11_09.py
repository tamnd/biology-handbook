"""Helpers shared by the figures of F11, Chapter 9, "Seeds, herds and wild places". The drawings are laid out in inches."""

import math

from _f11_table import HAIR, SKIN, hx  # noqa: F401
from bhb.figlib import tint  # noqa: F401

CODE = "F11"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
SIZE = "footnotesize"      # the kit raises it to 9 pt
LINE = 0.165               # inches from one line of words to the next
STONE = hx("E4E6EA")           # a fact
VALUE = hx("FBF3E2")           # a value sentence
SOIL = hx("D9C6A5")


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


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


def oval(x, y, rx, ry, a0=0.0, a1=360.0, n=48):
    return [(x + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             y + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def stone(c, x0, y0, x1, y1, kind="fact", r=0.07):
    """A stone of an argument: a fact is grey, a value sentence has a double outline."""
    c.rounded_rect(x0, y0, x1, y1, r, color="ink", width=1.0, fill=VALUE if kind == "value" else STONE)
    if kind == "value":
        d = 0.045
        c.rounded_rect(x0 + d, y0 + d, x1 - d, y1 - d, r - 0.02, color="ink", width=0.8)


def slab(c, x0, y0, x1, y1):
    """The conclusion: a flat slab that lies on the stones."""
    box(c, x0, y0, x1, y1, fill=hx("CDD1D8"), width=1.4)


def bubble(c, x0, y0, x1, y1, at, tail=0.13):
    """A speech bubble with its tail below, at the place `at`."""
    c.path([(x0, y0), (at - 0.06, y0), (at, y0 - tail), (at + 0.06, y0), (x1, y0), (x1, y1), (x0, y1)],
           closed=True, color="ink", width=1.0, fill="white")


# ------------------------------------------------------------------------------------------ people and animals
def stand(c, x, y, s=1.0, skin="a", hair="black", cloth=0.6, cut="short", hat=False, coat=False):
    """A person who stands and looks at the reader, 1.9 s tall; no face. cut: short or bun."""
    sk, hr = SKIN[skin], HAIR[hair]
    cl = "white" if coat else tint("series1", cloth)
    for d in (-1, 1):
        c.path([(x + d * 0.03 * s, y + 0.05 * s), (x + d * 0.15 * s, y + 0.05 * s), (x + d * 0.19 * s, y + 0.86 * s),
                (x, y + 0.86 * s)], closed=True, color="ink", width=0.7, fill=tint("muted", 0.35))
        c.path(oval(x + d * 0.1 * s, y + 0.04 * s, 0.09 * s, 0.045 * s), closed=True, color="ink", width=0.7,
               fill=hx("3A3F46"))
        c.path(oval(x + d * 0.3 * s, y + 0.78 * s, 0.045 * s, 0.06 * s), closed=True, color="ink", width=0.7, fill=sk)
    c.path([(x - 0.07 * s, y + 1.36 * s), (x + 0.07 * s, y + 1.36 * s), (x + 0.07 * s, y + 1.54 * s),
            (x - 0.07 * s, y + 1.54 * s)], closed=True, color="ink", width=0.7, fill=sk)
    low = 0.62 if coat else 0.78
    c.path([(x - 0.21 * s, y + low * s), (x + 0.21 * s, y + low * s), (x + 0.19 * s, y + 1.1 * s),
            (x + 0.25 * s, y + 0.83 * s), (x + 0.35 * s, y + 0.84 * s), (x + 0.29 * s, y + 1.3 * s),
            (x + 0.17 * s, y + 1.42 * s), (x + 0.07 * s, y + 1.44 * s), (x, y + 1.38 * s), (x - 0.07 * s, y + 1.44 * s),
            (x - 0.17 * s, y + 1.42 * s), (x - 0.29 * s, y + 1.3 * s), (x - 0.35 * s, y + 0.84 * s),
            (x - 0.25 * s, y + 0.83 * s), (x - 0.19 * s, y + 1.1 * s)], closed=True, color="ink", width=0.8, fill=cl)
    head = y + 1.67 * s
    if cut == "bun":
        c.circle((x, head + 0.19 * s), 0.07 * s, color="ink", width=0.7, fill=hr)
    c.circle((x, head), 0.16 * s, color="ink", width=0.8, fill=sk)
    c.path([*oval(x, head + 0.01 * s, 0.17 * s, 0.17 * s, 12, 168), (x - 0.09 * s, head + 0.08 * s),
            (x + 0.09 * s, head + 0.08 * s)], closed=True, color="ink", width=0.7, fill=hr)
    if hat:
        c.path(oval(x, head + 0.075 * s, 0.33 * s, 0.06 * s), closed=True, color="ink", width=0.8, fill=hx("EADFBF"))
        c.path([(x - 0.16 * s, head + 0.09 * s), (x - 0.11 * s, head + 0.24 * s), (x + 0.11 * s, head + 0.24 * s),
                (x + 0.16 * s, head + 0.09 * s)], closed=True, color="ink", width=0.8, fill=hx("EADFBF"))


def cow(c, x, y, s=1.0, horns=False, face=1):
    """A cow from the side that stands on the height y, 1.0 s long. face = 1 looks right, -1 left."""
    f, fur = face * s, tint("series2", 0.72)
    for px in (-0.24, 0.17):                                   # the two legs of the far side
        box(c, x + px * f - 0.03 * s, y + 0.02 * s, x + px * f + 0.03 * s, y + 0.25 * s, fill=tint("series2", 0.5),
            width=0.7)
    c.spline([(x - 0.37 * f, y + 0.52 * s), (x - 0.43 * f, y + 0.4 * s), (x - 0.41 * f, y + 0.24 * s)], color="ink",
             width=1.1)
    c.path(oval(x - 0.41 * f, y + 0.2 * s, 0.025 * s, 0.05 * s), closed=True, color="ink", width=0.6, fill="series2")
    c.path(oval(x - 0.14 * f, y + 0.24 * s, 0.075 * s, 0.055 * s), closed=True, color="ink", width=0.7,
           fill=hx("F2C9C0"))
    c.spline([(x - 0.37 * f, y + 0.5 * s), (x - 0.3 * f, y + 0.55 * s), (x, y + 0.53 * s), (x + 0.2 * f, y + 0.56 * s),
              (x + 0.31 * f, y + 0.5 * s), (x + 0.28 * f, y + 0.32 * s), (x + 0.15 * f, y + 0.25 * s),
              (x - 0.15 * f, y + 0.26 * s), (x - 0.33 * f, y + 0.28 * s)], closed=True, color="ink", width=0.9, fill=fur)
    for px in (-0.31, 0.25):                                   # the two legs of the near side
        box(c, x + px * f - 0.035 * s, y, x + px * f + 0.035 * s, y + 0.29 * s, fill=fur, width=0.8)
    c.path(oval(x - 0.08 * f, y + 0.42 * s, 0.11 * s, 0.07 * s), closed=True, color="ink", width=0.6,
           fill=tint("series2", 0.3))
    c.path([(x + 0.2 * f, y + 0.54 * s), (x + 0.38 * f, y + 0.66 * s), (x + 0.44 * f, y + 0.5 * s),
            (x + 0.29 * f, y + 0.36 * s)], closed=True, color="ink", width=0.8, fill=fur)
    if horns:
        for a in (0.0, 0.07):
            c.spline([(x + (0.36 + a) * f, y + 0.68 * s), (x + (0.35 + a) * f, y + 0.77 * s),
                      (x + (0.41 + a) * f, y + 0.83 * s)], color="ink", width=1.8)
    c.path([(x + 0.33 * f, y + 0.68 * s), (x + 0.44 * f, y + 0.7 * s), (x + 0.6 * f, y + 0.53 * s),
            (x + 0.57 * f, y + 0.45 * s), (x + 0.4 * f, y + 0.51 * s)], closed=True, color="ink", width=0.9, fill=fur)
    c.path(oval(x + 0.32 * f, y + 0.64 * s, 0.065 * s, 0.028 * s), closed=True, color="ink", width=0.7,
           fill=tint("series2", 0.5))
    c.circle((x + 0.44 * f, y + 0.62 * s), 0.013 * s, color="ink", width=0.5, fill="ink")


def insect(c, x, y, s=1.0):
    """A small insect seen from above: a body, two wings and thin legs; no kind that a reader could name."""
    for d in (-1, 1):
        for dx in (-0.06, 0.02, 0.09):
            c.segment((x + dx * s, y), (x + (dx * 1.8) * s, y + d * 0.17 * s), color="ink", width=0.5)
        c.path(oval(x - 0.03 * s, y + d * 0.075 * s, 0.13 * s, 0.05 * s), closed=True, color="ink", width=0.6, fill="white")
    c.path(oval(x, y, 0.13 * s, 0.028 * s), closed=True, color="ink", width=0.7, fill="series2")
    c.circle((x + 0.15 * s, y), 0.033 * s, color="ink", width=0.7, fill="series2")


# ------------------------------------------------------------------------------------------ plants and things
def plant(c, x, y, s=1.0, fill=None):
    """A young plant with four leaves; its foot is at (x, y) and it is 0.5 s tall."""
    fill = fill or tint("series3", 0.35)
    c.segment((x, y), (x, y + 0.42 * s), color="ink", width=1.2)
    for d, h, r in ((-1, 0.12, 0.2), (1, 0.2, 0.2), (-1, 0.28, 0.16), (1, 0.36, 0.14)):
        c.spline([(x, y + h * s), (x + d * 0.5 * r * s, y + (h + 0.11) * s), (x + d * r * s, y + (h + 0.1) * s),
                  (x + d * 0.6 * r * s, y + (h + 0.01) * s)], closed=True, color="ink", width=0.7, fill=fill)


def house(c, x, y, s=1.0):
    """A small house with its floor at y, 0.36 s wide."""
    box(c, x - 0.15 * s, y, x + 0.15 * s, y + 0.2 * s, fill=hx("F3ECDF"), width=0.8)
    c.path([(x - 0.2 * s, y + 0.2 * s), (x + 0.2 * s, y + 0.2 * s), (x, y + 0.37 * s)], closed=True, color="ink",
           width=0.8, fill=hx("D9C6A5"))
    box(c, x - 0.04 * s, y, x + 0.04 * s, y + 0.12 * s, fill=hx("8A7355"), width=0.6)


def balance(c, x, y, s=1.0, tilt=0.03):
    """A pair of scales with its foot at y, 0.42 s high."""
    top = y + 0.38 * s
    c.segment((x, y), (x, top), color="ink", width=1.3)
    c.segment((x - 0.1 * s, y), (x + 0.1 * s, y), color="ink", width=1.8)
    c.segment((x - 0.23 * s, top + tilt * s), (x + 0.23 * s, top - tilt * s), color="ink", width=1.3)
    for d in (-1, 1):
        px, py = x + d * 0.23 * s, top - d * tilt * s
        for e in (-1, 1):
            c.segment((px, py), (px + e * 0.08 * s, py - 0.17 * s), color="ink", width=0.7)
        c.path(oval(px, py - 0.17 * s, 0.09 * s, 0.05 * s, 180, 360), closed=True, color="ink", width=0.9, fill=STONE)


def sack(c, x, y, s=1.0):
    """An open sack of seed with its floor at y, 0.4 s high."""
    c.spline([(x - 0.14 * s, y), (x - 0.2 * s, y + 0.14 * s), (x - 0.14 * s, y + 0.33 * s), (x + 0.14 * s, y + 0.33 * s),
              (x + 0.2 * s, y + 0.14 * s), (x + 0.14 * s, y)], closed=True, color="ink", width=0.9, fill=hx("E3D3B2"))
    c.path(oval(x, y + 0.33 * s, 0.15 * s, 0.055 * s), closed=True, color="ink", width=0.9, fill=hx("8A7355"))
    for dx, dy in ((-0.08, 0.33), (-0.02, 0.35), (0.04, 0.33), (0.09, 0.34), (0.0, 0.31)):
        c.path(oval(x + dx * s, y + dy * s, 0.026 * s, 0.018 * s), closed=True, color="ink", width=0.4, fill="white")


def card(c, x, y, s=1.0):
    """A role card with a head and three lines; its foot is at y, 0.42 s high."""
    c.rounded_rect(x - 0.15 * s, y, x + 0.15 * s, y + 0.42 * s, 0.03, color="ink", width=0.9, fill="white")
    c.circle((x, y + 0.31 * s), 0.05 * s, color="ink", width=0.7, fill=tint("series1", 0.6))
    for k in range(3):
        c.segment((x - 0.09 * s, y + (0.19 - 0.055 * k) * s), (x + 0.09 * s, y + (0.19 - 0.055 * k) * s), color="muted",
                  width=0.8)


def paw(c, x, y, s=1.0):
    """The print of a paw with a broken outline; its foot is at y."""
    kw = dict(closed=True, color="ink", width=0.9, dash="dashed", fill="white")
    c.path(oval(x, y + 0.11 * s, 0.12 * s, 0.09 * s), **kw)
    for dx, dy in ((-0.17, 0.23), (-0.06, 0.32), (0.06, 0.32), (0.17, 0.23)):
        c.path(oval(x + dx * s, y + dy * s, 0.045 * s, 0.065 * s), **kw)


def globe(c, x, y, r=0.17):
    c.circle((x, y), r, color="ink", width=1.0, fill="white")
    c.segment((x - r, y), (x + r, y), color="muted", width=0.7)
    c.segment((x, y - r), (x, y + r), color="muted", width=0.7)
    for d in (-1, 1):
        c.spline([(x, y - r), (x + d * 0.5 * r, y - 0.5 * r), (x + d * 0.62 * r, y), (x + d * 0.5 * r, y + 0.5 * r),
                  (x, y + r)], color="muted", width=0.7)
