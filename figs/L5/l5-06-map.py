"""L5, Chapter 6, fig:l5-06-map (index.md). The six sections in three groups, each with a small drawing."""

import numpy as np

from _l5_06 import BROWN, CODE, WOOD, Leaf, dome, feather, head, lines, person, umbrella, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
BW, BH = 1.36, 0.84


def tree(c, x, y):
    dome(c, x + 0.08, y - 0.36, 0.70, "map-1", wide=0.36, low=0.26)
    person(c, x - 0.38, y - 0.36, 0.13)


def words(c, x, y):
    c.path([(x - 0.44, y - 0.24), (x - 0.24, y - 0.12)], color="ink", width=1.4)
    Leaf((x - 0.24, y - 0.12), 26, 0.72, 0.36, at=0.42).draw(c, veins=6, rise=0.12, arch=0.2, width=0.9, rib=0.8, vein=0.45)


def leaflet(c, x, y):
    c.path([(x - 0.42, y - 0.34), (x - 0.42, y + 0.34)], color="membrane", width=3.2)
    c.path([(x - 0.41, y - 0.16), (x - 0.16, y - 0.08)], color="ink", width=1.0)
    c.polygon(sh.place(sh.spline([(-0.04, 0), (-0.045, 0.05), (0, 0.15), (0.045, 0.05), (0.04, 0)], 8, closed=True), (x - 0.355, y - 0.12), -14), fill=tint("rna", 0.45), color="ink", width=0.8)
    feather(c, (x - 0.16, y - 0.08), 17, 0.44, 3, 0.26, 0.115, end=True, start=0.12, lean=62)


def street(c, x, y):
    c.segment((x - 0.56, y - 0.34), (x + 0.56, y - 0.34), color="muted", width=0.8)
    dome(c, x - 0.32, y - 0.34, 0.58, "map-4a", wide=0.30, low=0.30)
    umbrella(c, x + 0.24, y - 0.34, 0.66, "map-4b", wide=0.40)


def twig(c, x, y):
    c.path([(x - 0.52, y - 0.06), (x + 0.22, y + 0.02)], color="ink", width=6.4)
    c.path([(x - 0.52, y - 0.06), (x + 0.22, y + 0.02)], color=WOOD, width=4.8)
    b = sh.spline([(0, -0.06), (0.08, -0.09), (0.22, -0.035), (0.30, 0), (0.22, 0.035), (0.08, 0.09), (0, 0.06)], 8, closed=True)
    for q, a, s in (((x + 0.21, y + 0.02), 6, 1.0), ((x - 0.16, y + 0.02), 48, 0.62), ((x - 0.15, y - 0.06), -36, 0.62)):
        c.polygon(sh.place(b, q, a, s), fill=tint(BROWN, 0.1), color="ink", width=0.8)


def names(c, x, y):
    c.rounded_rect(x - 0.46, y - 0.31, x - 0.12, y + 0.31, 0.04, color="ink", fill="white", width=1.0)
    Leaf((x - 0.29, y - 0.14), 90, 0.32, 0.17).draw(c, veins=0, width=0.8, rib=0.7)
    c.text((x + 0.21, y), "\\textbf{?}", color="accent")
    c.circle((x + 0.21, y), 0.17, color="accent", fill=None, width=1.1, n=40)


STOPS = [(0.70, 2.62, tree, ["the whole", "tree"]), (2.62, 2.62, words, ["the words", "of a leaf"]), (4.55, 2.62, leaflet, ["leaf", "or leaflet"]),
         (0.70, 0.86, street, ["one", "street"]), (2.62, 0.86, twig, ["a twig", "in winter"]), (4.55, 0.86, names, ["how far to", "trust a name"])]


@figure("l5-06-map", size=(W, H), aspect="equal",
        alt="Six numbered boxes in three groups, joined by arrows. From far: 1 the whole tree. From near: 2 the words of a leaf, 3 leaf or leaflet. In the"
            " field: 4 one street, 5 a twig in winter, 6 how far to trust a name. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    head(c, 0.02, 3.36, "from far", pos="right", color="accent")
    head(c, 1.94, 3.36, "from near", pos="right", color="accent")
    head(c, 0.02, 1.53, "in the field", pos="right", color="accent")
    for row in (STOPS[:3], STOPS[3:]):
        for p, q in zip(row, row[1:]):
            c.path([(p[0] + BW / 2 + 0.06, p[1]), (q[0] - BW / 2 - 0.06, q[1])], color="accent", width=1.2, arrow="->")
    for k, (x, y, draw, label) in enumerate(STOPS):
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.05, color="ink", fill="white", width=0.9)
        draw(c, x, y)
        lines(c, x, y - BH / 2 - 0.13, [f"{k + 1}~~{label[0]}", label[1]])
