"""C1, Chapter 11, fig:anchor. How an integrin anchors a cell, in the four steps of mech:anchor: one integrin grips
the mat, many gather to share the pull, the inside ties through a plaque to actin and keratin, and the whole chain
runs unbroken from the skeleton to the mat. A drawing of our own, not to scale."""

from _c1_11 import ACTIN, KERATIN, MATRIX, MEMBRANE, REACH, membrane_h

from bhb.figlib import figure, tint

CODE = "C1"

PANELS = 4


@figure("c1-11-anchor", size=(4.45, 2.2), panels=4,
        alt="Four numbered panels. One: a single integrin in the membrane reaches down and grips a strand of the "
            "laminin and collagen net of the basement membrane. Two: many integrins gather at one spot and grip the "
            "mat together, so the pull is shared. Three: inside the cell, the integrins tie through a plaque to the "
            "skeleton, to actin at a focal adhesion and to keratin at a hemidesmosome. Four: the whole chain runs "
            "unbroken from the skeleton, through the membrane, into the mat, so the cell is held down.")
def anchor(one, two, three, four):
    for n, c in enumerate((one, two, three, four), start=1):
        _base(c, n)
    _one(one)
    _many(two)
    _inside(three)
    _chain(four)


def _base(c, n):
    membrane_h(c, 1.3, -2.8, 2.8, t=0.4)              # the cell base membrane
    c.polygon([(-2.8, -2.2), (2.8, -2.2), (2.8, -1.2), (-2.8, -1.2)], fill=tint(MATRIX, 0.7), color=None)  # the mat
    for x in (-2.2, -0.9, 0.4, 1.7):
        c.polyline([(x, -1.9), (x + 0.6, -1.5), (x + 1.2, -1.9)], color=MATRIX, width=0.8)
    c.label((0.0, 3.0), str(n), pos="above", color="ink")


def _integrin(c, x, color=REACH):
    c.segment((x, 1.7), (x, -1.2), color=color, width=2.0)
    c.circle((x, -1.3), 0.5, fill=tint(color, 0.4), color=color)       # its grip on the mat


def _one(c):
    _integrin(c, 0.0)
    c.text((0.0, -3.1), r"\text{one grip}", pos="below", color=REACH)


def _many(c):
    for x in (-1.5, -0.5, 0.5, 1.5):
        _integrin(c, x)
    c.arrow((0.0, 2.6), (0.0, 1.9), color="ink", width=1.0)
    c.text((0.0, -3.1), r"\text{pull shared}", pos="below", color=REACH)


def _inside(c):
    for x in (-1.6, -0.9):
        _integrin(c, x)
    c.segment((-2.0, 1.7), (-0.5, 1.7), color="ink", width=2.4)        # the plaque
    c.curve([(-2.2, 2.6), (-1.2, 2.0), (-0.3, 2.6)], color=ACTIN, width=2.2, smooth=True)
    c.text((-2.8, 2.4), r"\text{actin}", pos="left", color=ACTIN)
    for x in (0.9, 1.6):
        _integrin(c, x, color=REACH)
    c.segment((0.6, 1.7), (2.0, 1.7), color=KERATIN, width=2.6)        # the hemidesmosome plaque
    c.curve([(1.3, 2.0), (2.2, 2.6), (0.8, 3.0)], color=KERATIN, width=2.2, smooth=True)
    c.text((1.6, -3.1), r"\text{keratin}", pos="below", color=KERATIN)


def _chain(c):
    _integrin(c, 0.0, color="accent")
    c.curve([(-1.0, 2.8), (0.0, 2.0), (1.0, 2.8)], color="accent", width=2.0, smooth=True)   # skeleton
    c.text((0.0, -3.1), r"\text{held down}", pos="below", color="accent")
