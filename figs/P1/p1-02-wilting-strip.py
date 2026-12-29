"""P1, Chapter 2, fig:p1-02-wilting-strip (04-turgor-holds-the-leaf.md). A leaf wilts and stands up again, with three of its cells. The shrinking is drawn too large."""

from _p1_02 import cell, leaf, line, oval, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
PW, PH = 2.55, 1.42
BLUE = tint("water", 0.0)


def plant(c, spine, wide=0.36):
    c.segment((0.04, 0.06), (1.02, 0.06), color="ink", width=0.8)
    line(c, (0.30, 0.06), (0.30, 0.28), spine[0], color=tint("plastid", 0.15), width=2.6)
    leaf(c, spine, wide)


def push(c, x, y, a, b):
    """Four short arrows from the middle of a cell to its walls."""
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        c.arrow((x + dx * a * 0.25, y + dy * b * 0.25), (x + dx * a, y + dy * b), color="ink", width=1.2)


def cells3(c, slack, press=True):
    for k in range(3):
        y0 = 0.10 + 0.43 * k
        cell(c, 1.50, y0, 2.26, y0 + 0.40, slack=slack, coat=0.045, r=0.07)
        if press:
            push(c, 1.88, y0 + 0.20, 0.32, 0.145)


def water(c, out):
    for k in range(3):
        y = 0.30 + 0.43 * k
        for x0, x1 in ((2.20, 2.50), (1.56, 1.26)):
            p, q = ((x0, y), (x1, y)) if out else ((x1, y), (x0, y))
            c.arrow(p, q, color=BLUE, width=1.0)


PANELS = 4


@figure("p1-02-wilting-strip", size=(W, H), panels=PANELS, cols=2, aspect="equal",
        alt="Four panels. Each shows a small leaf on its stalk at the left and three of its cells enlarged at the right. Panel a: the leaf stands, the cells are plump, "
            "and short arrows in them push on the walls. Panel b: the leaf bends a little, thin blue arrows leave the cells, and the walls are straight. Panel c: the "
            "leaf hangs, and the walls of the cells are wavy. Panel d: the leaf stands again, and thin blue arrows go into the plump cells.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, PW, 0, PH)
    up = [(0.31, 0.42), (0.37, 0.75), (0.45, 1.05), (0.55, 1.36)]
    plant(a, up)
    cells3(a, 0.0)
    a.caption = "firm"
    plant(b, [(0.31, 0.42), (0.38, 0.75), (0.55, 1.00), (0.82, 1.12)])
    cells3(b, 0.0, press=False)
    water(b, True)
    b.caption = "water is leaving"
    plant(d, [(0.31, 0.42), (0.40, 0.74), (0.62, 0.72), (0.76, 0.46), (0.80, 0.20)], 0.28)
    cells3(d, 0.028, press=False)
    d.caption = "slack"
    plant(e, up)
    cells3(e, 0.0)
    for k in range(3):
        y = 0.30 + 0.43 * k
        for x0, x1 in ((2.50, 2.30), (1.26, 1.46)):
            e.arrow((x0, y), (x1, y), color=BLUE, width=1.0)
    e.caption = "water has come back"
