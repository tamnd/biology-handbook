"""Shared helpers for the figures of C1, chapter 6, In and out. The drawings are schematic and our own. One colour means one thing in the whole chapter, and no part is told by its colour alone: each one has a label too."""

import csv
import os

import numpy as np

from bhb.figlib import tint

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
ION_CSV = os.path.join(ROOT, "data", "C1", "ion-gradients", "extract", "ion-gradients.csv")


def read_ions():
    """The ion table of the data set `ion-gradients`, a list of rows with named fields."""
    with open(ION_CSV, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(r for r in fh if not r.lstrip().startswith("#")))

# One colour, one meaning, through the whole chapter.
MEMBRANE = "membrane"      # the lipid bilayer, the brown of Chapter 5
WATER = "water"            # water, and the sap of a vacuole
ENERGY = "energy"          # ATP and its phosphate
PROTEIN = "protein"        # a protein in the membrane
SODIUM = "signal"          # the sodium ion
POTASSIUM = "plastid"      # the potassium ion
SOLUTE = "wall"            # a dissolved solute, salt or sugar


def bilayer(c, x0, x1, y, h=1.8, rh=0.36):
    """A horizontal lipid bilayer centred on y, from x0 to x1, total thickness h. Two rows of heads with their tails to the middle. Gives back the lower and upper edge of the oily middle."""
    s = 2 * rh + 0.06
    n = max(2, int((x1 - x0) / s))
    xs = np.linspace(x0 + rh, x1 - rh, n)
    t = h / 2 - rh
    for x in xs:
        c.circle((x, y + t), rh, fill=tint(MEMBRANE, 0.45), color=MEMBRANE)
        c.segment((x, y + t - rh), (x, y + 0.03), color=MEMBRANE, width=0.8)
        c.circle((x, y - t), rh, fill=tint(MEMBRANE, 0.45), color=MEMBRANE)
        c.segment((x, y - t + rh), (x, y - 0.03), color=MEMBRANE, width=0.8)
    return y - t, y + t


def vbilayer(c, y0, y1, x, w=1.8, rh=0.36):
    """A vertical lipid bilayer centred on x, from y0 to y1, total width w."""
    s = 2 * rh + 0.06
    n = max(2, int((y1 - y0) / s))
    ys = np.linspace(y0 + rh, y1 - rh, n)
    t = w / 2 - rh
    for yy in ys:
        c.circle((x + t, yy), rh, fill=tint(MEMBRANE, 0.45), color=MEMBRANE)
        c.segment((x + t - rh, yy), (x + 0.03, yy), color=MEMBRANE, width=0.8)
        c.circle((x - t, yy), rh, fill=tint(MEMBRANE, 0.45), color=MEMBRANE)
        c.segment((x - t + rh, yy), (x - 0.03, yy), color=MEMBRANE, width=0.8)
    return x - t, x + t


def water(c, p, r=0.3, color=WATER):
    """A small water molecule as a round glyph."""
    c.circle(p, r, fill=tint(color, 0.4), color=color)


def waters(c, pts, r=0.3, color=WATER):
    for p in pts:
        water(c, p, r=r, color=color)


def ion(c, p, sym, color, r=0.62, size=""):
    """A dissolved ion: a filled circle with its symbol in the middle."""
    c.circle(p, r, fill=tint(color, 0.45), color=color)
    c.label(p, sym, pos="center", color=color, size=size)


def crooked(c, p, q, color=WATER, amp=0.22, waves=3, width=0.9, arrow="->"):
    """A thin crooked arrow: the diffusion arrow of Chapter 2, used for water that crosses by osmosis."""
    p = np.asarray(p, float)
    q = np.asarray(q, float)
    d = q - p
    length = float(np.hypot(*d))
    if length == 0:
        return
    u = d / length
    nrm = np.array([-u[1], u[0]])
    m = waves * 2
    pts = []
    for i in range(m + 1):
        t = i / m
        side = 0.0 if i in (0, m) else (1.0 if i % 2 else -1.0)
        pts.append(p + t * d + nrm * amp * side)
    c.path(pts, color=color, width=width, arrow=arrow)


def smooth_arrow(c, p, q, color="ink", width=1.3, label=None, pos="auto"):
    """A long smooth arrow: a carried or pumped movement."""
    c.arrow(p, q, color=color, width=width, label=label, pos=pos)


def atp_token(c, p, w=1.7, h=0.95, spent=False):
    """A small token that marks the cost of a pump: ATP, or ADP and a free phosphate when spent."""
    c.rounded_rect(p[0] - w / 2, p[1] - h / 2, p[0] + w / 2, p[1] + h / 2, 0.22,
                   fill=tint(ENERGY, 0.5), color=ENERGY)
    c.label(p, r"\mathrm{ADP}+\mathrm{P}" if spent else r"\mathrm{ATP}", pos="center", color=ENERGY)


def phosphate(c, p, r=0.34):
    """A phosphate group on a pump, drawn as a small energy-coloured disc marked P."""
    c.circle(p, r, fill=tint(ENERGY, 0.4), color=ENERGY)
    c.label(p, r"\mathrm{P}", pos="center", color=ENERGY)
