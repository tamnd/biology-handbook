"""Helpers shared by the figures of G1, Chapter 2, "Mendel's factors"."""

import math

from bhb.figlib import tint

CODE = "G1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def round_seed(c, x, y, r=0.3, colour="ink", fill=None):
    """A round pea seed: a smooth circle."""
    c.circle((x, y), r, color=colour, width=1.1, fill="white" if fill is None else fill)


def wrinkled_seed(c, x, y, r=0.3, colour="ink", fill=None):
    """A wrinkled pea seed: a closed outline that wrinkles in and out."""
    pts = []
    for t in range(0, 360, 12):
        rad = r * (1.0 + 0.18 * math.cos(math.radians(6 * t)))
        pts.append((x + rad * math.cos(math.radians(t)), y + rad * math.sin(math.radians(t))))
    c.spline(pts, color=colour, width=1.1, closed=True, fill="white" if fill is None else fill)


def seed(c, x, y, kind="round", r=0.3, colour="ink", fill=None):
    (round_seed if kind == "round" else wrinkled_seed)(c, x, y, r=r, colour=colour, fill=fill)


def pod(c, x, y, length=0.9, kind="inflated", colour="ink", fill=None):
    """A pea pod lying flat, centred at (x, y). Inflated is a plump lens; pinched is nipped in between the seeds."""
    a, b = length / 2, length * 0.22
    pts = []
    for t in range(0, 360, 10):
        rad_x = a
        rad_y = b
        if kind == "pinched":
            rad_y = b * (0.6 + 0.4 * abs(math.cos(math.radians(2 * t))))
        pts.append((x + rad_x * math.cos(math.radians(t)), y + rad_y * math.sin(math.radians(t))))
    c.spline(pts, color=colour, width=1.1, closed=True, fill="white" if fill is None else fill)
    for dx in (-0.28 * length, 0.0, 0.28 * length):
        c.circle((x + dx, y), 0.09 * length, color=colour, width=0.7)


def plant(c, x, y, h=1.0, colour="muted"):
    """A short pea plant: a stem with two leaves, rooted at (x, y). Seeds or a pod are drawn by the caller above it."""
    c.segment((x, y), (x, y + h), color=colour, width=1.3)
    c.segment((x, y + h * 0.4), (x - 0.26, y + h * 0.56), color=colour, width=1.0)
    c.segment((x, y + h * 0.58), (x + 0.26, y + h * 0.74), color=colour, width=1.0)


def seed_plant(c, x, y, kind="round", h=0.95, colour="ink", fill=None):
    """A pea plant bearing three seeds of the given kind at its top."""
    plant(c, x, y, h=h)
    for dx in (-0.22, 0.0, 0.22):
        seed(c, x + dx, y + h + 0.26, kind, r=0.15, colour=colour, fill=fill)


def tag(c, x, y, letter, s=0.22, colour="ink", fill="white"):
    """A small allele tag carrying one letter, the picture of one allele."""
    c.rounded_rect(x - s, y - 0.66 * s, x + s, y + 0.66 * s, 0.25 * s, color=colour, width=1.0, fill=fill)
    c.text((x, y), letter, pos="center", size="footnotesize", color=colour)


def allele_pair(c, x, y, left, right, s=0.2, colour="ink"):
    """A pair of allele tags side by side, a genotype such as R r."""
    tag(c, x - 1.15 * s, y, left, s=s, colour=colour)
    tag(c, x + 1.15 * s, y, right, s=s, colour=colour)


def punnett(c, x0, ytop, cell, top, side, contents, shaded=(), colour="ink", tones=None):
    """A Punnett square with its top-left corner at (x0, ytop). `top` are the column labels (left to right), `side`
    the row labels (top to bottom), `contents` a list of rows of cell texts, and `shaded` the set of (row, col)
    cells to fill in the accent tint; `tones` gives a fill of its own to (row, col) cells instead. Rows grow downward, columns rightward."""
    ncol, nrow = len(top), len(side)
    for i in range(nrow):
        for j in range(ncol):
            cx0, cy1 = x0 + j * cell, ytop - i * cell
            fill = tones.get((i, j)) if tones else tint("accent", 0.4) if (i, j) in shaded else None
            if fill:
                c.polygon([(cx0, cy1), (cx0 + cell, cy1), (cx0 + cell, cy1 - cell), (cx0, cy1 - cell)],
                          fill=fill, color="light", width=0.6)
    # grid lines
    for j in range(ncol + 1):
        c.segment((x0 + j * cell, ytop), (x0 + j * cell, ytop - nrow * cell), color=colour, width=0.9)
    for i in range(nrow + 1):
        c.segment((x0, ytop - i * cell), (x0 + ncol * cell, ytop - i * cell), color=colour, width=0.9)
    # cell contents
    for i in range(nrow):
        for j in range(ncol):
            c.text((x0 + (j + 0.5) * cell, ytop - (i + 0.5) * cell), contents[i][j], pos="center",
                   size="footnotesize")
    # labels
    for j in range(ncol):
        c.text((x0 + (j + 0.5) * cell, ytop + 0.24 * cell), top[j], pos="above", size="footnotesize",
               color="mutedtext")
    for i in range(nrow):
        c.text((x0 - 0.24 * cell, ytop - (i + 0.5) * cell), side[i], pos="left", size="footnotesize",
               color="mutedtext")


# the four seed forms of the dihybrid cross and the fill of each group in a four by four square
GROUPS = [("round yellow", tint("accent", 0.4)), ("round green", tint("ink", 0.6)),
          ("wrinkled yellow", tint("accent", 0.8)), ("wrinkled green", "white")]


def group_of(genotype):
    """The place in GROUPS of a genotype such as RrYy."""
    return (0 if "R" in genotype else 2) + (0 if "Y" in genotype else 1)
