"""Helpers of the figures of G2, Chapter 5, "Transcription". One unit of a drawing is one inch on the page.

RNA is orange. The two strands of DNA are two shades of grey-blue, the coding strand is the darker one, with its 5' end at the
left. RNA polymerase is one rounded body in plum, and sigma is a darker piece of it. A base always has its letter."""

import os
import csv
import math
from pathlib import Path

import numpy as np
from bhb.figlib import BACK, FILL, tint  # noqa: F401

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
RNA = "rna"
DNA1, DNA2 = tint("dna", 0.12), tint("dna", 0.5)
PLUM, SIGMA = tint("protein", 0.55), tint("protein", 0.12)
PALE, SHADE = tint("muted", 0.86), tint("muted", 0.62)
BOX = tint("dna", 0.78)
BASE = {
    "A": tint("series1", 0.5),
    "T": tint("series2", 0.5),
    "U": tint("series2", 0.5),
    "G": tint("series3", 0.5),
    "C": tint("series4", 0.5),
}
FIVE, THREE = r"$5'$", r"$3'$"
PAIR = {"A": "T", "T": "A", "G": "C", "C": "G"}
DATA = Path(__file__).resolve().parents[2] / "data" / "G2" / "ecoli-promoters" / "extract"
GAP = 0.055  # between the two strands


def rows(name):
    with open(DATA / name, encoding="ascii") as f:
        return list(csv.DictReader(f))


def lpp():
    """The bases of lpp from place -50 to place 330; place 1 has the index 50."""
    return "".join(open(DATA / "lpp.fa", encoding="ascii").read().split("\n")[1:])


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines: "the rate|law". The key in a sidecar has two backslashes in the place of the bar."""
    r = words.split("|")
    c.text(
        p, "\\\\".join(r), pos=pos, size=f"{size},align={align}",
        box=(max(len(w) for w in r) * 0.165 + 0.1, len(r) * 0.388 + 0.1), **kw
    )


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def dna(c, x0, x1, y, ends=True, width=1.5, layer=FILL):
    """Two strands from x0 to x1, the coding strand above."""
    for d, col in ((GAP / 2, DNA1), (-GAP / 2, DNA2)):
        c.path([(x0, y + d), (x1, y + d)], color=col, width=width, layer=layer)
    if ends:
        tips(c, x0, x1, y, y)


def tips(c, x0, x1, y0, y1, d=0.075):
    for x, y, up, low, pos in ((x0, y0, FIVE, THREE, "left"), (x1, y1, THREE, FIVE, "right")):
        c.text((x, y + d), up, pos=pos, gap=2)
        c.text((x, y - d), low, pos=pos, gap=2)


def bubble(c, x0, a, b, x1, y, h=0.12, ends=True, width=1.5):
    """DNA from x0 to x1 that is open between a and b."""
    s = np.linspace(0, 1, 9)
    for sign, col in ((1, DNA1), (-1, DNA2)):
        up = [(a + 0.13 * t, y + sign * (GAP / 2 + h * (3 * t * t - 2 * t**3))) for t in s]
        down = [(2 * ((a + b) / 2) - x, v) for x, v in reversed(up)]
        c.path([(x0, y + sign * GAP / 2), *up, *down, (x1, y + sign * GAP / 2)], color=col, width=width)
    if ends:
        tips(c, x0, x1, y, y)


BODY = [(-0.47, 0.03), (-0.44, 0.24), (-0.22, 0.33), (0.10, 0.33), (0.38, 0.26), (0.47, 0.10), (0.45, -0.10), (0.32, -0.26),
        (0.02, -0.31), (-0.28, -0.28), (-0.44, -0.17)]


def pol(c, x, y, s=1.0, wide=1.0, fill=PLUM, layer=BACK):
    """RNA polymerase: one rounded body behind the DNA, about 0.94 s wide."""
    c.spline([(x + s * wide * a, y + s * b) for a, b in BODY], closed=True, fill=fill, color="ink", width=0.9, layer=layer)


def sigma(c, x0, x1, y, h=0.11, letter=True):
    """Sigma as a dark bar with two feet, over the boxes at x0 and x1."""
    top = y + 0.12
    pts = [(x0 - 0.1, y + 0.02), (x0 - 0.1, top + h), (x1 + 0.1, top + h), (x1 + 0.1, y + 0.02), (x1 - 0.08, y + 0.02), (x1 - 0.1, top),
           (x0 + 0.1, top), (x0 + 0.08, y + 0.02)]
    c.path(pts, closed=True, fill=SIGMA, color="ink", width=0.8)
    if letter:
        c.text(((x0 + x1) / 2, top + h / 2 + 0.002), r"\smash{$\sigma$}\vphantom{x}", color="white")


def boxes(c, x35, x10, y, w=0.17):
    """The two boxes of a promoter as pale fields behind the DNA."""
    for x in (x35, x10):
        c.rounded_rect(x - w / 2, y - 0.085, x + w / 2, y + 0.085, 0.015, fill=BOX, color=DNA1, width=0.6, layer=FILL)


def letters(c, x, y, seq, step=0.2, r=0.085, long=0.17, up=True, tall=True, size=None, layer=FILL):
    """A row of bases as boxes with their letters. A purine is longer than a pyrimidine. up=True: upward from the line y."""
    kw = {"size": size} if size else {}
    for k, b in enumerate(seq):
        h = long + (0.045 if b in "AG" and tall else 0)
        a, z = (y, y + h) if up else (y - h, y)
        c.rounded_rect(x + k * step - r, a, x + k * step + r, z, 0.015, fill=BASE[b], color="ink", width=0.6, layer=layer)
        c.text((x + k * step, (a + z) / 2), r"\smash{" + b + r"}\vphantom{H}", **kw)


def ribosome(c, x, y, s=1.0, fill=None, small=None):
    """A ribosome: a large part above and a small part below; a message passes between them."""
    c.spline([(x + s * a, y + s * b) for a, b in ((-0.17, 0.03), (-0.16, 0.17), (-0.05, 0.25), (0.08, 0.24), (0.17, 0.15), (0.16, 0.03), (0, 0.015))],
             closed=True, fill=fill or SHADE, color="ink", width=0.8)
    c.spline([(x + s * a, y + s * b) for a, b in ((-0.15, -0.03), (-0.13, -0.11), (0, -0.14), (0.13, -0.11), (0.15, -0.03), (0, -0.02))],
             closed=True, fill=small or PALE, color="ink", width=0.8)


def thread(c, pts, width=1.8, **kw):
    c.spline(pts, color=RNA, width=width, **kw)


def hairpin(c, x, y, h=0.34, w=0.05, turn=0.0, width=1.8):
    """A small hairpin of RNA that stands on the point (x, y): two sides and a round head. Gives back its two feet."""
    a = math.radians(turn)
    r = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    t = np.linspace(-50, 230, 14) * math.pi / 180
    head = [(0.075 * math.cos(v), h + 0.055 + 0.075 * math.sin(v)) for v in t]
    pts = np.array([(w, 0), (w, h), *head, (-w, h), (-w, 0)]) @ r.T + np.array([x, y])
    for k in np.linspace(0.12, 0.92, 5):
        p, q = (np.array([(w, k * h), (-w, k * h)]) @ r.T) + np.array([x, y])
        c.path([p, q], color=RNA, width=0.8)
    c.path(list(pts), color=RNA, width=width)
    return pts[-1], pts[0]


def start_arrow(c, x, y, up=0.24, far=0.3, on=True):
    """The bent arrow of a start: a line up from the first base and an arrow in the direction of the reading."""
    c.path([(x, y), (x, y + up)], width=1.1)
    c.arrow((x, y + up), (x + far, y + up), width=1.1)
