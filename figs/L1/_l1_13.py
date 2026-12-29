"""Helpers shared by the figures of L1, Chapter 13, "Diversity".

The drawings of the chapter are drawn in inches, so a length in a program is a length on paper."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib import physics as ph
from bhb.figlib.bio import shape as sh

CODE = "L1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # the distance of two lines of a label, in inches

WOOD = "membrane"          # wood and soil
GREEN = "plastid"          # leaves
BLUE = "water"             # water


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def at(pts, x, y, s=1.0, mirror=False, angle=0.0):
    """The points of a shape in its own units, put at (x, y) with the scale s."""
    return sh.place(np.asarray(pts, dtype=float), (x, y), angle, s, mirror)


def lines(c, x, y, words, step=LINE, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - step * k), "\\strut " + one, **kw)


def ellipse(a, b, x=0.0, y=0.0, n=30):
    """The outline of an ellipse with the half axes a and b."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def crown(a, b, x, y, bumps=9, depth=0.09, n=72, turn=0.4):
    """The outline of a leafy crown: an ellipse whose edge has round bumps."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    r = 1 - depth + depth * np.abs(np.sin(bumps * t / 2 + turn)) * 2 - depth
    return np.stack([x + a * r * np.cos(t), y + b * r * np.sin(t)], axis=1)


# Kinds of tree, each with its own outline, so that a kind can be told with no colour. Height 1, foot at (0, 0).
KINDS = ("round", "umbrella", "cone", "palm", "column", "tiers", "buttress", "broad", "small")
SHADE = {"round": 0.45, "umbrella": 0.25, "cone": 0.1, "palm": 0.35, "column": 0.6, "tiers": 0.3, "buttress": 0.5, "broad": 0.2, "small": 0.7}


def tree(c, kind, x, y, s, width=0.6, shade=None, trunk=0.035):
    """A tree of one kind, its foot at (x, y), s high."""
    leaf = tint(GREEN, SHADE[kind] if shade is None else shade)
    wood = tint(WOOD, 0.3)

    def stem(top, half=trunk, base=None):
        base = half if base is None else base
        c.polygon(at([(-base, 0), (base, 0), (half, 0.12), (0.7 * half, top), (-0.7 * half, top), (-half, 0.12)], x, y, s), fill=wood, color="ink", width=width)

    def leaves(pts):
        c.polygon(at(pts, x, y, s), fill=leaf, color="ink", width=width)

    if kind == "round":
        stem(0.6)
        leaves(crown(0.25, 0.27, 0, 0.72))
    elif kind == "umbrella":
        stem(0.8)
        for q in (-0.2, 0.2):
            c.path(at([(0, 0.55), (q, 0.86)], x, y, s), color="ink", width=1.1 * width + 0.3)
        leaves(crown(0.42, 0.11, 0, 0.88, bumps=11, depth=0.07))
    elif kind == "cone":
        stem(0.3)
        for base, half in ((0.18, 0.24), (0.42, 0.19), (0.64, 0.13)):
            leaves([(-half, base), (-0.4 * half, base + 0.05), (0, base - 0.01), (0.4 * half, base + 0.05), (half, base), (0, base + 0.37)])
    elif kind == "palm":
        c.polygon(at([(-0.03, 0), (0.03, 0), (0.05, 0.4), (0.03, 0.78), (0.0, 0.78), (0.015, 0.4)], x, y, s), fill=wood, color="ink", width=width)
        for a in (-12, 22, 58, 90, 122, 158, 192):
            r = np.radians(a)
            tip = np.array([0.015 + 0.34 * np.cos(r), 0.78 + 0.26 * np.sin(r) - 0.10 * abs(np.cos(r))])
            mid = np.array([0.015 + 0.2 * np.cos(r), 0.80 + 0.22 * np.sin(r)])
            n = np.array([-np.sin(r), np.cos(r)]) * 0.045
            leaves([(0.015, 0.78), mid + n, tip, mid - n])
    elif kind == "column":
        stem(0.4)
        leaves(crown(0.13, 0.40, 0, 0.6, bumps=11, depth=0.07))
    elif kind == "tiers":
        stem(0.95, half=0.028)
        for h, a in ((0.42, 0.30), (0.64, 0.24), (0.85, 0.16)):
            leaves(crown(a, 0.075, 0, h, bumps=9, depth=0.08))
    elif kind == "buttress":
        c.polygon(at([(-0.13, 0), (-0.05, 0.08), (-0.032, 0.25), (-0.025, 0.75), (0.025, 0.75), (0.032, 0.25), (0.05, 0.08), (0.13, 0)], x, y, s), fill=wood, color="ink", width=width)
        leaves(crown(0.27, 0.17, 0, 0.83, bumps=8, depth=0.10))
    elif kind == "broad":
        stem(0.45, half=0.045)
        leaves(crown(0.36, 0.31, 0, 0.67, bumps=12, depth=0.06))
    else:
        for q in (-0.16, 0.0, 0.16):
            c.path(at([(0, 0), (q, 0.55)], x, y, s), color="ink", width=width + 0.3)
        leaves(crown(0.33, 0.27, 0, 0.7, bumps=7, depth=0.12))


def seedling(c, x, y, s, fill=None, color="ink", width=0.7, dead=False):
    """A seedling with a stem and two pairs of leaves, its foot at (x, y), s high; a dead one hangs and has no fill."""
    if dead:
        c.path(at([(0, 0), (0.02, 0.45), (0.16, 0.62), (0.34, 0.5)], x, y, s), color="muted", width=width, dash=None)
        c.polygon(at([(0.34, 0.5), (0.44, 0.38), (0.4, 0.2), (0.3, 0.34)], x, y, s), fill="white", color="muted", width=width)
        c.polygon(at([(0.02, 0.45), (-0.14, 0.36), (-0.2, 0.16), (-0.05, 0.26)], x, y, s), fill="white", color="muted", width=width)
        return
    fill = tint(GREEN, 0.35) if fill is None else fill
    c.path(at([(0, 0), (0, 0.8)], x, y, s), color=color, width=width)
    for h, r in ((0.45, 0.42), (0.8, 0.34)):
        for m in (False, True):
            leaf = np.array([(0, 0), (0.45 * r, 0.42 * r), (r, 0.35 * r), (0.6 * r, 0.02 * r)])
            leaf = leaf * ([-1, 1] if m else [1, 1]) + [0, h]
            c.polygon(at(leaf, x, y, s), fill=fill, color=color, width=width)


def beetle(c, x, y, s, angle=0.0):
    """A small beetle from above, s long, its head to the right."""
    for q in (-0.22, 0.0, 0.22):
        for m in (1, -1):
            c.path(at([(q, 0.16 * m), (q + 0.07, 0.42 * m)], x, y, s, angle=angle), color="ink", width=0.5)
    c.polygon(at(ellipse(0.36, 0.24, -0.06, 0, 18), x, y, s, angle=angle), fill="accent", color="ink", width=0.5)
    c.polygon(at(ellipse(0.13, 0.14, 0.36, 0, 12), x, y, s, angle=angle), fill="ink", color="ink", width=0.4)


def chart(c, xr, yr, xname, yname, xticks, yticks, xlabels=None, ylabels=None, over=(0, 0), gap=16):
    """The axes of a graph; the names of the axes stand under the middle and over the upper left corner."""
    kw = {}
    if xlabels:
        kw["xticklabels"] = xlabels
    if ylabels:
        kw["yticklabels"] = ylabels
    ph.Frame(c, xr, yr).axes("", "", xticks=xticks, yticks=yticks, grid=False, over=over, **kw)
    c.text(((xr[0] + xr[1]) / 2, yr[0]), xname, pos="below", gap=gap, color="mutedtext")
    c.text((xr[0], yr[1] + over[1]), yname, pos="above right", gap=2, color="mutedtext")


# The trees of each of the 225 species in the 50 hectares of Barro Colorado Island, trees at least 10 cm thick, census of
# 1982, from the table BCI of the R package vegan [@condit2002]. The most common species comes first.
BCI = [1717, 1681, 983, 788, 755, 724, 681, 644, 617, 381, 379, 376, 364, 346, 345, 325, 322, 294, 289, 288, 285, 264, 248, 244, 236,
       236, 229, 218, 203, 201, 188, 184, 177, 167, 164, 163, 156, 149, 147, 143, 121, 118, 111, 101, 100, 99, 98, 98, 98, 93, 92, 92,
       88, 87, 85, 85, 82, 81, 80, 78, 76, 70, 68, 68, 67, 67, 64, 63, 63, 61, 58, 55, 55, 55, 54, 52, 52, 51, 50, 49, 47, 45, 45, 43,
       43, 41, 40, 39, 39, 38, 38, 36, *[33] * 5, 32, 31, 30, 29, 29, 28, 28, 28, 27, 27, 27, *[26] * 4, *[25] * 4, *[23] * 4, 22, 22,
       22, *[21] * 4, 20, 19, 18, 17, 16, 16, 16, 15, 15, 15, 14, 14, 14, *[13] * 5, *[12] * 7, *[10] * 7, 9, 9, 8, 8, 8, *[7] * 6, 6,
       *[5] * 8, *[4] * 5, *[3] * 9, *[2] * 13, *[1] * 19]
assert len(BCI) == 225 and sum(BCI) == 21457

# The mean number of species in a block of 1, 2, 4 ... neighbouring hectares, over all places of the block in the same table.
BLOCKS = [(1, 90.8), (2, 117.8), (4, 143.6), (8, 169.4), (16, 192.5), (32, 215.8)]

# Plots of the ForestGEO network [@andersonteixeira2015]: latitude in degrees, species of stems at least 1 cm thick, hectares.
# From the table of sites that the network keeps in public; only plots of 18 to 60 ha, and Mpala with 120 ha.
PLOTS = {"Lambir": (4.19, 1182, 52), "Yasuni": (-0.69, 1114, 50), "Pasoh": (2.98, 814, 50), "Kuala Belalong": (4.54, 1266, 25),
         "Amacayacu": (-3.81, 1133, 25), "Khao Chong": (7.54, 593, 24), "Korup": (5.07, 494, 50), "Ituri": (1.44, 445, 40),
         "Rabi": (-1.92, 342, 25), "La Planada": (1.16, 240, 25), "Sinharaja": (6.40, 204, 25), "Barro Colorado": (9.15, 299, 50),
         "Bidoup": (12.17, 450, 25), "Mudumalai": (11.60, 72, 50), "Mpala": (0.29, 22, 120), "Huai Kha Khaeng": (15.63, 251, 50),
         "Mo Singto": (14.43, 262, 30.5), "Jianfengling": (18.73, 291, 60), "Xishuangbanna": (21.61, 468, 20),
         "Dinghushan": (23.17, 210, 20), "Heishiding": (23.27, 245, 50), "Lienhuachih": (23.91, 144, 25), "Fushan": (24.76, 110, 25),
         "Gutianshan": (29.25, 159, 24), "Badagongshan": (29.46, 238, 25), "Tiantongshan": (29.81, 153, 20),
         "Baotianman": (33.50, 126, 25), "Donglingshan": (39.96, 58, 20), "Changbaishan": (42.38, 52, 25),
         "Daxinganling": (51.82, 18, 25), "Harvard Forest": (42.54, 60, 35), "Tyson": (38.52, 42, 20.16), "SCBI": (38.89, 64, 25.6),
         "Lilly Dickey": (39.24, 35, 25), "Michigan Big Woods": (42.47, 41, 23), "Wabikon": (45.55, 42, 25.2),
         "Wind River": (45.82, 26, 27.2), "Yosemite": (37.77, 23, 25.6), "Niobrara": (42.78, 26, 20.16), "Indian Cave": (40.25, 43, 28),
         "Speulderbos": (52.25, 13, 27), "Zofin": (48.66, 12, 25), "Traunstein": (47.94, 29, 25), "Wytham Woods": (51.77, 23, 18)}
DRY = ("Mudumalai", "Mpala")
