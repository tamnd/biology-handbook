"""Shared helpers for the figures of C1, chapter 11, Holding on. The drawings are schematic and our own. One colour
means one thing in the whole chapter, and no part is told by its colour alone: each one has a shape and a label too.

Colours (from the bio families of the figure library):
    MEMBRANE   the skin of the cell
    REACH      the cadherin, integrin or claudin that reaches across the gap
    ACTIN      the actin cables inside the cell
    KERATIN    the keratin cables inside the cell
    MATRIX     the mat of the basement membrane and the plant wall
    PORE       the gap-junction pore and the plasmodesma channel
    SMALL      the small molecule that passes
The rust-red accent marks the one key thing in each figure, and never sits on a chapter colour.
"""

import numpy as np

from bhb.figlib import tint

# One colour, one meaning, through the whole chapter.
MEMBRANE = "membrane"      # the lipid bilayer, the skin of the cell
REACH = "protein"          # cadherin, integrin, claudin: the join that reaches across
ACTIN = "rna"              # actin filaments inside the cell
KERATIN = "plastid"        # keratin filaments inside the cell
MATRIX = "wall"            # the basement membrane mat and the plant wall
PORE = "water"             # the gap-junction pore and the plasmodesma channel
SMALL = "signal"           # the small molecule that passes a pore


def membrane_v(c, x, y0, y1, t=1.1):
    """A vertical membrane band centred on x, from y0 to y1, with half-thickness t. Two leaflets with a pale oily
    middle. Gives back the left and right edge."""
    c.polygon([(x - t, y0), (x + t, y0), (x + t, y1), (x - t, y1)], fill=tint(MEMBRANE, 0.6), color=None)
    for xx in (x - t, x + t):
        c.segment((xx, y0), (xx, y1), color=MEMBRANE, width=1.1)
    return x - t, x + t


def membrane_h(c, y, x0, x1, t=1.1):
    """A horizontal membrane band centred on y, from x0 to x1, with half-thickness t. Gives back the lower and upper
    edge."""
    c.polygon([(x0, y - t), (x1, y - t), (x1, y + t), (x0, y + t)], fill=tint(MEMBRANE, 0.6), color=None)
    for yy in (y - t, y + t):
        c.segment((x0, yy), (x1, yy), color=MEMBRANE, width=1.1)
    return y - t, y + t


def small_molecule(c, p, r=0.9, color=SMALL, label=None):
    """A small molecule that passes a pore: a round glyph."""
    c.circle(p, r, fill=tint(color, 0.4), color=color)
    if label:
        c.label(p, label, pos="center", color=color)


def rod_pair(c, gap_left, gap_right, y, color=REACH, width=1.8, knob=0.0):
    """A pair of rods, one from each cell, that meet in the gap at the middle. gap_left and gap_right are the inner
    edges of the two membranes; y is the height of the rod. A join that holds is a pair of rods that meet."""
    mid = (gap_left + gap_right) / 2
    c.segment((gap_left, y), (mid, y), color=color, width=width)
    c.segment((gap_right, y), (mid, y), color=color, width=width)
    if knob:
        c.circle((gap_left, y), knob, fill=tint(color, 0.4), color=color)
        c.circle((gap_right, y), knob, fill=tint(color, 0.4), color=color)


def cable(c, pts, color=ACTIN, width=2.2):
    """A cable of the cytoskeleton inside a cell: a thick soft line."""
    c.curve(pts, color=color, width=width, smooth=True)


def job_tag(c, p, word, pos="right"):
    """The one job of a join, in a small box set off to the side."""
    c.text(p, word, pos=pos, color="ink")


def ruler_v(c, x, marks, length_label=None):
    """A vertical ruler at x. marks is a list of (value, text): a tick with its number. The ruler runs from the
    lowest to the highest value, one drawn unit for each unit of value."""
    vals = [v for v, _ in marks]
    lo, hi = min(vals), max(vals)
    c.segment((x, lo), (x, hi), color="muted", width=0.7)
    for v, text in marks:
        c.segment((x - 0.6, v), (x + 0.6, v), color="muted", width=0.7)
        c.label((x + 0.9, v), text, pos="right", color="muted", tick=True)


def wobble_net(c, x0, x1, y0, y1, color=MATRIX, n=5, seed=0, width=0.9):
    """A woven net for the matrix mat: crossing wavy strands in a box, drawn with a fixed seed."""
    rng = np.random.default_rng(seed)
    for _ in range(n):
        ys = y0 + (y1 - y0) * rng.uniform(0.1, 0.9)
        xs = np.linspace(x0, x1, 40)
        amp = (y1 - y0) * 0.06
        c.polyline(list(zip(xs, ys + amp * np.sin(xs * 1.3 + rng.uniform(0, 6)))), color=color, width=width)
    for _ in range(n):
        xs = x0 + (x1 - x0) * rng.uniform(0.1, 0.9)
        ys = np.linspace(y0, y1, 40)
        amp = (x1 - x0) * 0.04
        c.polyline(list(zip(xs + amp * np.sin(ys * 1.3 + rng.uniform(0, 6)), ys)), color=color, width=width)
