"""L1, Chapter 17, fig:l1-17-heat-strip. Where the heat goes in a field and in a street, by day and by night. Our own
drawing: red arrows are heat, blue arrows are water that evaporates, and a thicker arrow stands for more."""

from _l1_17 import ASPHALT, CODE, DAY, NIGHT, SOIL, WALL, box, house, rice, stars, sun, tint, tree, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.5
PW, PH = 2.5, 1.36
G = 0.34

PANELS = 4


def ground(c, night, street):
    c.view(0, PW, 0, PH)
    box(c, 0, PW, G, PH, NIGHT if night else DAY, edge=None)
    box(c, 0, PW, 0, G, SOIL, edge=None)
    if street:
        box(c, 0.62, 1.88, G - 0.07, G, ASPHALT, width=0.6)
        for a, b in ((0.06, 0.62), (1.88, 2.44)):
            house(c, a, b, G, 0.72, floors=2, wide=2, lit=((1, 1),) if night else (), roof=0.13, wall=tint("ink", 0.88), width=0.7)
    else:
        c.segment((0, G), (PW, G), color="ink", width=0.7)
        tree(c, 0.52, G, 0.72)
        for k in range(6):
            rice(c, 1.06 + 0.25 * k, G, 0.17)
    if night:
        stars(c, [(0.95, 1.24), (1.14, 1.14), (1.62, 1.27), (0.12, 1.28), (2.30, 1.29), (2.10, 1.19)])


def heat(c, p, q, k):
    c.arrow(p, q, color="accent", width=k)


def damp(c, p, q, k):
    c.arrow(p, q, color="water", width=k)


@figure("l1-17-heat-strip", size=(W, H), panels=4, cols=2, aspect="equal",
        alt="Four panels. By day the field sends up thick blue arrows of vapour and takes in little heat, while the walls and the road of the street take in thick red arrows of heat."
            " At night the field sends its heat to the sky, and the walls of the street send theirs to the opposite wall.")
def heat_strip(*cs):
    for c, name in zip(cs, ("field, afternoon", "street, afternoon", "field, night", "street, night"), strict=True):
        c.caption = name
    a, b, d, e = cs
    ground(a, False, False)
    sun(a, 2.22, 1.14, 0.09)
    damp(a, (0.40, 0.98), (0.40, 1.30), 3.0)
    damp(a, (0.66, 0.98), (0.66, 1.30), 3.0)
    for x in (1.18, 1.68):
        damp(a, (x, 0.62), (x, 1.00), 3.0)
    heat(a, (1.43, 0.30), (1.43, 0.08), 1.0)
    ground(b, False, True)
    sun(b, 1.25, 1.14, 0.09)
    tree(b, 1.56, G, 0.36, width=0.6)
    damp(b, (1.56, 0.73), (1.56, 0.95), 1.0)
    heat(b, (0.96, 1.00), (0.64, 0.80), 3.0)
    heat(b, (1.50, 1.10), (1.86, 0.95), 3.0)
    heat(b, (1.25, 0.74), (1.25, 0.32), 3.0)
    ground(d, True, False)
    for x in (0.98, 1.30, 1.62, 1.94, 2.26):
        heat(d, (x, 0.60), (x, 1.05), 2.2)
    ground(e, True, True)
    heat(e, (0.66, 0.94), (1.84, 0.94), 2.2)
    heat(e, (1.84, 0.76), (0.66, 0.76), 2.2)
    heat(e, (0.66, 0.58), (1.84, 0.58), 2.2)
    heat(e, (1.25, 0.99), (1.25, 1.30), 1.4)
