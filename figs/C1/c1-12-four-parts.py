"""C1, Chapter 12, fig:four-parts. The four parts of every cell signal, at one heart cell: the signal molecule, the
receptor, the relay and the response. The signal molecule stays outside in every panel. A drawing of our own, not to
scale."""

from bhb.figlib import figure

from _c1_12 import (RECEPTOR, RELAY_INK, RESPONSE, SIGNAL, bilayer, seven_helix,
                    signal_dot)

CODE = "C1"

X = 0.0         # the receptor sits at x = 0; the membrane is on y = 0


def patch(c):
    """A patch of the cell skin, outside above and inside below."""
    bilayer(c, -2.6, 2.6, 0.0, h=1.2)
    c.text((-2.7, 1.5), "outside", pos="left", color="muted")
    c.text((-2.7, -1.5), "inside", pos="left", color="muted")


def relay_chain(c, n):
    """The relay: a chain of n arrows that carries the change down through the cytoplasm."""
    ys = [-1.2, -2.0, -2.8]
    for i in range(n):
        c.arrow((X, ys[i] + 0.05), (X, ys[i] - 0.6), color=RELAY_INK, width=1.3)


@figure("c1-12-four-parts", size=(5.3, 2.5), panels=4,
        alt="Four panels at one cell, left to right. Panel 1, a rust-red signal molecule approaches the skin from "
            "outside. Panel 2, it sits in a receptor that spans the skin, and the inner foot of the receptor has "
            "swung out, marked by a small arrow. Panel 3, a chain of three arrows carries the change down through the "
            "cytoplasm. Panel 4, the chain reaches a channel that opens and the heart cell contracts. The signal "
            "molecule stays outside in every panel.")
def four_parts(p1, p2, p3, p4):
    for k, c in enumerate((p1, p2, p3, p4), start=1):
        c.label((0, 2.3), str(k), pos="above")

    # 1. the signal molecule arrives from outside
    patch(p1)
    seven_helix(p1, X, 0.0, h=2.0, color=RECEPTOR)
    signal_dot(p1, (X, 1.9), r=0.3)
    p1.arrow((X, 1.45), (X, 0.95), color=SIGNAL, width=1.2)
    p1.caption = "signal molecule"

    # 2. the receptor catches it; the inner foot changes shape (seven_helix draws the arrow when lit)
    patch(p2)
    seven_helix(p2, X, 0.0, h=2.0, color=RECEPTOR, lit=True)
    signal_dot(p2, (X, 0.95), r=0.26, key=False)
    p2.caption = "receptor"

    # 3. the relay carries the change inward
    patch(p3)
    seven_helix(p3, X, 0.0, h=2.0, color=RECEPTOR, lit=True)
    signal_dot(p3, (X, 0.95), r=0.26, key=False)
    relay_chain(p3, 3)
    p3.caption = "relay"

    # 4. the response: a channel opens and the cell contracts
    patch(p4)
    seven_helix(p4, X, 0.0, h=2.0, color=RECEPTOR, lit=True)
    signal_dot(p4, (X, 0.95), r=0.26, key=False)
    relay_chain(p4, 2)
    # a channel in the skin to the left, drawn open in the response colour
    p4.rounded_rect(-2.0, -0.7, -1.5, 0.7, 0.18, fill=None, color=RESPONSE, width=1.6)
    p4.rounded_rect(-1.4, -0.7, -0.9, 0.7, 0.18, fill=None, color=RESPONSE, width=1.6)
    for yy in (0.3, -0.2, -0.7):
        p4.circle((-1.45, yy - 1.2), 0.09, fill=None, color=RESPONSE, width=1.0)
    p4.arrow((-0.4, -2.6), (-1.45, -0.9), color=RESPONSE, width=1.1)
    p4.text((0.9, -2.8), "contracts", pos="right", color=RESPONSE)
    p4.caption = "response"
