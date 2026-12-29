"""Helpers shared by the figures of G2, Chapter 13, "Cutting and joining DNA". One unit of a drawing is one inch on the page.

The two strands of DNA are two shades of grey-blue. DNA from a second source has two shades of orange. An enzyme is plum. A resistance gene is a thick arc on a ring."""

import csv
import math
import os

import numpy as np

from bhb.figlib import BACK, FILL, MAIN, MARK, tint
from bhb.figlib.bio import shape as sh

STRAND = (tint("muted", 0.0), tint("muted", 0.45))
OTHER = ("series2", tint("series2", 0.42))
ENZ, ENZ_FILL = "protein", tint("protein", 0.62)
TET, KAN = "series1", "series2"
CELL = tint("wall", 0.80)
FAINT = tint("muted", 0.92)
GEL = tint("muted", 0.86)
CUT = "series5"
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))))
PAIR = {"A": "T", "T": "A", "G": "C", "C": "G"}


def rows(*path):
    with open(os.path.join(DATA, *path), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def inch(c, w=None, h=None):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    if w:
        c.view(0, w, 0, h)
    return c


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.5, layer=MARK)


# ------------------------------------------------------------------------------------------------ DNA as letters
def ladder(c, x, y, top, colors=STRAND, step=0.17, high=0.15, start=0, stop=None, low_start=0, low_stop=None, layer=FILL):
    """Two strands with letters: `top` from 5' to 3' above, its partner below. The four numbers say from which letter to which letter each strand goes."""
    n = len(top)
    stop = n if stop is None else stop
    low_stop = n if low_stop is None else low_stop
    for sign, word, (a, b), col in ((1, top, (start, stop), colors[0]), (-1, "".join(PAIR[k] for k in top), (low_start, low_stop), colors[1])):
        if b <= a:
            continue
        yy = y + sign * (high / 2 + 0.105)
        c.segment((x + (a + 0.08) * step, yy), (x + (b - 0.08) * step, yy), color=col, width=2.4, layer=layer)
        for k in range(a, b):
            c.text((x + (k + 0.5) * step, y + sign * high / 2), r"\strut " + word[k])


def strands(c, x0, x1, y, colors=STRAND, gap=0.05, width=1.5, layer=BACK):
    for k, dy in enumerate((gap / 2, -gap / 2)):
        c.segment((x0, y + dy), (x1, y + dy), color=colors[k], width=width, layer=layer)


# ------------------------------------------------------------------------------------------------ rings
def at(x, y, r, share):
    """The point of a ring at a share of the way round, from the top and with the clock."""
    a = 2 * math.pi * share
    return x + r * math.sin(a), y + r * math.cos(a)


def arc(x, y, r, a, b, n=60):
    return [at(x, y, r, s) for s in np.linspace(a, b, max(4, int(n * abs(b - a)) + 3))]


def ring(c, x, y, r, gene=None, color=TET, wide=1.5, gap=0.05, colors=STRAND, thick=4.2, layer=FILL):
    """A ring of two strands. gene=(from, to) draws a thick arc as shares of the way round."""
    for k, dr in enumerate((gap / 2, -gap / 2)):
        c.path(arc(x, y, r + dr, 0, 1), closed=True, color=colors[k], width=wide, layer=layer)
    for g, col in ([(gene, color)] if gene and not isinstance(gene, list) else gene or []):
        c.path(arc(x, y, r, *g), color=col, width=thick, layer=layer)


def enzyme(c, x, y, s=1.0, turn=0.0, fill=ENZ_FILL, layer=FILL):
    """An enzyme of two like halves with a slot for the DNA between them."""
    for m in (0, 180):
        half = np.array([(-0.17, 0.035), (-0.20, 0.13), (-0.10, 0.22), (0.05, 0.20), (0.18, 0.16), (0.20, 0.05), (0.10, 0.035), (0.0, 0.06)])
        c.spline(sh.place(half, (x, y), turn + m, s), closed=True, fill=fill, color=ENZ, width=1.0, layer=layer)


def ligase(c, x, y, s=1.0, turn=0.0):
    pts = np.array([(-0.17, -0.02), (-0.17, 0.12), (-0.03, 0.19), (0.12, 0.15), (0.18, 0.03), (0.10, -0.07), (0.05, 0.02), (-0.05, 0.02), (-0.09, -0.07)])
    c.spline(sh.place(pts, (x, y), turn, s), closed=True, fill=tint("series3", 0.5), color="series3", width=1.0, layer=MAIN)


def rod(c, x, y, long, wide, fill=CELL, width=1.0, dash="solid", color="ink", layer=BACK):
    c.path(sh.capsule(long, wide, 80) + np.array([x, y]), closed=True, fill=fill, color=color, width=width, dash=dash, layer=layer)


def vial(c, x, y, s=1.0, word=None):
    """A small glass bottle with a cap; (x, y) is the middle of its foot. It is 0.6 wide and 1.2 high at s = 1."""
    q = lambda pts: [(x + s * a, y + s * b) for a, b in pts]
    body = [(-0.30, 0.06), (-0.24, 0.0), (0.24, 0.0), (0.30, 0.06), (0.30, 0.70), (0.26, 0.78), (0.15, 0.84), (0.15, 0.94), (-0.15, 0.94), (-0.15, 0.84), (-0.26, 0.78), (-0.30, 0.70)]
    c.path(q(body), closed=True, fill="white", color=None, layer=BACK)
    c.path(q([(-0.285, 0.07), (-0.23, 0.015), (0.23, 0.015), (0.285, 0.07), (0.285, 0.60), (-0.285, 0.60)]), closed=True, fill=tint("water", 0.80), color=None, layer=BACK)
    c.path(q([(-0.285, 0.60), (0.285, 0.60)]), color="water", width=0.8, layer=BACK)
    c.path(q(body), closed=True, color="ink", width=1.1, layer=FILL)
    c.path(q([(-0.19, 0.94), (0.19, 0.94), (0.19, 1.08), (-0.19, 1.08)]), closed=True, fill=tint("muted", 0.35), color="ink", width=1.0, layer=FILL)
    c.path(q([(-0.17, 1.08), (0.17, 1.08), (0.15, 1.15), (-0.15, 1.15)]), closed=True, fill=tint("series2", 0.35), color="ink", width=1.0, layer=FILL)
    c.path(q([(-0.285, 0.18), (0.285, 0.18), (0.285, 0.48), (-0.285, 0.48)]), closed=True, fill="white", color="muted", width=0.7, layer=FILL)
    if word:
        say(c, x, y + 0.33 * s, word)


# ------------------------------------------------------------------------------------------------ gels
L0 = 2000.0


def way(length, long=1.0):
    """How far a piece goes in a gel that is `long`: a rule of the kind of Southern (1979), in which 1/distance grows in a straight line with the length. Made up, no measurement."""
    return long / (1 + length / L0)


def lane(c, x, y, wide, long, lengths, color="ink", start=0.0):
    """Bands of one lane that starts at the height y and runs down."""
    for n in lengths:
        yy = y - start - way(n, long)
        c.segment((x - wide / 2, yy), (x + wide / 2, yy), color=color, width=1.9, layer=MAIN)


def slab(c, x0, y0, x1, y1, wells, wide, top):
    c.rounded_rect(x0, y0, x1, y1, 0.04, fill=GEL, color="muted", width=0.8, layer=BACK)
    for x in wells:
        c.path([(x - wide / 2, top + 0.03), (x + wide / 2, top + 0.03), (x + wide / 2, top + 0.09), (x - wide / 2, top + 0.09)], closed=True, fill="white", color="muted", width=0.6, layer=FILL)
