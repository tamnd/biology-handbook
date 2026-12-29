"""M1, Chapter 11, fig:m1-11-one-round (section 3). The three steps of the picture with one complex, in four panels."""

from _m1_11 import enzyme, five, say, six, sucrose, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 1.98


@figure("m1-11-one-round", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="A strip of four panels, each with a round plum enzyme that has a notch at its top. Panel a: a blue pair of rings, one with six corners and one with "
            "five, comes down towards the notch, with the letter k with index 1. Panel b: the pair sits in the notch. Panel c: the whole pair goes up again, with "
            "k index minus 1. Panel d: the two rings leave apart, one to the left and one to the right, with k index 2, and the notch is empty.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-0.62, 0.62, -0.46, 1.16)
    y = 0.80
    enzyme(a, 0, 0)
    sucrose(a, 0, y, 0.95)
    a.arrow((0, y - 0.16), (0, 0.30), width=1.6)
    a.label((0.10, 0.50), r"k_1", pos="right")
    a.caption = "they meet"
    floor = enzyme(b, 0, 0)
    sucrose(b, 0, floor + 0.12, 0.95)
    b.caption = "the complex"
    enzyme(d, 0, 0)
    sucrose(d, 0, y, 0.95)
    d.arrow((0, 0.20), (0, y - 0.16), width=1.6)
    d.label((0.10, 0.50), r"k_{-1}", pos="right")
    d.caption = "back again"
    enzyme(e, 0, 0)
    six(e, -0.36, y, 0.95)
    five(e, 0.36, y, 0.95)
    e.arrow((-0.10, 0.22), (-0.29, y - 0.15), width=1.6)
    e.arrow((0.10, 0.22), (0.29, y - 0.15), width=1.6)
    e.label((0.0, 0.62), r"k_2", pos="center")
    e.caption = "products leave"
    say(a, 0, 1.06, "substrate")
    say(e, 0, 1.06, "products")
    say(b, 0, -0.12, "enzyme")
