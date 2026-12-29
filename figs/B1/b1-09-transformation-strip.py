"""B1, Chapter 9, fig:b1-09-transformation-strip (section 3). A cell takes up free DNA, in four steps."""

import numpy as np

from _b1_09 import cell, ladder, lead, say, w
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:b1-09-transformation
W, H = w(1), 3.35
VX, VY = 1.28, 0.62
O = 0.036


def strand(c, pts, color="dna", width=1.5):
    c.path(pts, color=color, width=width)


def double(c, x0, x1, y, piece=None, top=None):
    """Two strands of the cell's own DNA from x0 to x1. piece=(a, b): the upper strand is of guest DNA there. top=(a, b): an open gap there."""
    c.segment((x0, y - O), (x1, y - O), color="dna", width=1.6)
    a, b = piece or top or (x1, x1)
    c.segment((x0, y + O), (a, y + O), color="dna", width=1.6)
    if b < x1:
        c.segment((b, y + O), (x1, y + O), color="dna", width=1.6)
    if piece:
        c.segment((a, y + O), (b, y + O), color="accent", width=3.0)


@figure("b1-09-transformation-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. Panel a: a rod-shaped cell with a stretch of its own double DNA drawn as two blue lines. A red piece of double DNA from a dead cell touches the "
            "cell wall. Panel b: one red strand is inside the cell, and the other has fallen into bits outside. Panel c: the red strand lies in the place of a stretch of "
            "the upper blue strand, and the old blue stretch hangs loose. Panel d: two daughter cells. The left one has red in both strands at this place, and the right "
            "one has blue strands only.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-VX, VX, -VY, VY)
    # a: a piece of DNA at the wall
    cell(a, 0.30, -0.06, 1.66, 0.78)
    double(a, -0.25, 0.92, -0.10)
    ladder(a, (-1.18, 0.40), (-0.50, 0.17), rungs=9, gap=2 * O)
    say(a, -0.50, 0.50, "free DNA", pos="right")
    say(a, 0.36, 0.10, "own DNA")
    a.caption = "a piece touches the cell"
    # b: one strand inside
    cell(b, 0.30, -0.06, 1.66, 0.78)
    double(b, -0.25, 0.92, -0.20)
    b.path([(-0.62, 0.10), (-0.05, 0.06)], color="accent", width=3.0)
    for x, y in ((-1.16, 0.36), (-1.02, 0.20), (-0.86, 0.36), (-0.72, 0.46), (-1.12, 0.02)):
        b.segment((x, y), (x + 0.09, y - 0.03), color="accent", width=1.6)
    say(b, 0.02, 0.09, "one strand", pos="right")
    say(b, -0.60, 0.52, "bits", pos="right")
    b.caption = "one strand goes in"
    # c: exchange
    cell(d, 0.30, -0.06, 1.66, 0.78)
    double(d, -0.25, 0.92, -0.14, piece=(0.08, 0.62))
    d.spline([(0.12, 0.00), (0.26, 0.10), (0.46, 0.07), (0.62, 0.16)], color="dna", width=1.6)
    d.caption = "it replaces a strand of the cell"
    # d: daughters
    for x, m in ((-0.62, True), (0.62, False)):
        cell(e, x, -0.06, 1.12, 0.62)
        double(e, x - 0.38, x + 0.38, -0.06, piece=(x - 0.2, x + 0.2) if m else None)
        if m:
            e.segment((x - 0.2, -0.06 - O), (x + 0.2, -0.06 - O), color="accent", width=3.0)
    say(e, -0.62, 0.42, "changed")
    say(e, 0.62, 0.42, "as before")
    e.caption = "the two daughters"
