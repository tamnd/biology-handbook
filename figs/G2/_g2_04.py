"""Helpers of the figures of G2, Chapter 4, "Genes and proteins". One unit of a drawing is one inch on the page.

DNA is grey-blue, the protein chain grey, a spot on the paper purple, and the changed place orange. RNA is teal."""

import csv
import math
import os

import numpy as np
from bhb.figlib import BACK, style
from bhb.figlib import tint as named_tint

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
DNA, DNA2 = "#4F6389", "#8FA1C4"
RNA = "#0D9488"
HOT = "#C85A12"  # the changed place
SPOT = "#7A4C93"  # a spot of ninhydrin


def tint(color, k):
    """The colour mixed with the share k of white, for a name of the palette and for a hex colour."""
    return "#" + style.tint(color, k) if color.startswith("#") else named_tint(color, k)


PALE = tint("muted", 0.86)
SHADE = tint("muted", 0.6)
PAPER = "#FAF6EC"
BASE = {"A": tint("series1", 0.6), "T": tint("series2", 0.6), "G": tint("series3", 0.6), "C": tint("series4", 0.6)}

ALPHA = ("VLSPADKTNVKAAWGKVGAHAGEYGAEALERMFLSFPTTKTYFPHFDLSHGSAQVKGHGKKVADALTNAVAHVDDMPNALSALSDLHAHKLRVDPVNFKLLSHCLLV"
         "TLAAHLPAEFTPAVHASLDKFLASVSTVLTSKYR")
BETA = ("VHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKVKAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLL"
        "GNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVANALAHKYH")
OIL = dict(zip("ARNDCQEGHILKMFPSTWYV", (1.8, -4.5, -3.5, -3.5, 2.5, -3.5, -3.5, -0.4, -3.2, 4.5, 3.8, -3.9, 1.9, 2.8, -1.6, -0.8,
                                         -0.7, -0.9, -1.3, 4.2), strict=True))  # Kyte and Doolittle, 1982
MASS = dict(zip("ARNDCQEGHILKMFPSTWYV", (71.08, 156.19, 114.10, 115.09, 103.14, 128.13, 129.12, 57.05, 137.14, 113.16, 113.16, 128.17,
                                          131.19, 147.18, 97.12, 87.08, 101.10, 186.21, 163.18, 99.13), strict=True))


def cut(chain):
    """The pieces of trypsin: a cut behind each K and each R."""
    out, piece = [], ""
    for a in chain:
        piece += a
        if a in "KR":
            out.append(piece)
            piece = ""
    return [*out, piece] if piece else out


def charge(piece, ph=6.4):
    """The net charge with the values of pK of the free ends and side chains."""
    plus = [8.0] + [{"K": 10.4, "R": 12.5, "H": 6.5}[a] for a in piece if a in "KRH"]
    minus = [3.7] + [{"D": 4.0, "E": 4.4}[a] for a in piece if a in "DE"]
    return sum(1 / (1 + 10 ** (ph - k)) for k in plus) - sum(1 / (1 + 10 ** (k - ph)) for k in minus)


def oil(piece):
    return sum(OIL[a] for a in piece) / len(piece)


def mass(piece):
    return 18.02 + sum(MASS[a] for a in piece)


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    kw.setdefault("gap", 0)
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    kw.setdefault("gap", 0)
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def box(c, x0, x1, y, h=0.2, fill=PALE, color="ink", width=0.8, words="", r=0.02, **kw):
    """A filled box with its middle at the height y."""
    c.rounded_rect(x0, y - h / 2, x1, y + h / 2, r, fill=fill, color=color, width=width, **kw)
    if words:
        c.text(((x0 + x1) / 2, y), r"\smash{" + words + r"}\vphantom{H}", gap=0)


def spot(c, x, y, a=0.09, b=0.065, color=SPOT, k=0.35):
    """A spot on the paper: an ellipse with a darker rim."""
    t = np.linspace(0, 2 * math.pi, 28, endpoint=False)
    c.polygon(np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1), fill=tint(color, k), color=color, width=0.6)


def beads(c, pts, r=0.06, fill=SHADE, hot=(), color="ink"):
    """A chain of amino acids as beads on a line; `hot` has the numbers of the orange ones."""
    pts = np.asarray(pts, float)
    c.path(pts, color="muted", width=1.4)
    for k, p in enumerate(pts):
        c.circle(p, r, fill=HOT if k in hot else fill, color=color, width=0.6)


def helix(c, x, y, wide, gap=0.1, turns=2.5):
    """A double helix as two waves with rungs; (x, y) is its centre."""
    t = np.linspace(0, 1, 60)
    w = 2 * math.pi * turns
    top = np.stack([x - wide / 2 + wide * t, y + gap * np.sin(w * t)], axis=1)
    low = np.stack([x - wide / 2 + wide * t, y - gap * np.sin(w * t)], axis=1)
    for k in range(3, 60, 5):
        c.segment(top[k], low[k], color="muted", width=0.5, layer=BACK)
    c.path(top, color=DNA, width=1.8)
    c.path(low, color=DNA2, width=1.8)


def rows(folder, name):
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), folder, "extract", name)
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))
