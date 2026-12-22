"""C1, Chapter 12, fig:opening-plate. One molecule, sent once, reaches many organs at once, and at each cell it speaks
from outside through the skin. The adrenal gland on a kidney pours a cloud of signal molecules into the blood; they
reach the heart, the liver and the lungs. To the side, one heart cell is drawn much larger: a single signal molecule
sits on a receptor in its skin, and a chain of arrows runs from the receptor to a small machine that makes the cell
contract. No signal molecule is ever inside the cell. A clock reads about one second. A schematic of our own, not to
scale.

Numbers: about one second, from ev:heart-rate-timing."""

from bhb.figlib import figure
from bhb.figlib import bio
from bhb.figlib import tint

from _c1_12 import (ENERGY, RECEPTOR, RELAY_INK, RESPONSE, SIGNAL, bilayer, clock,
                    seven_helix, signal_dot)

CODE = "C1"


@figure("c1-12-opening-plate", size=(5.3, 3.5),
        alt="On the left, a schematic person. An adrenal gland on a kidney releases a cloud of rust-red signal "
            "molecules into the blood, which reach the heart, the liver and the lungs. A clock reads about one "
            "second. On the right, one heart cell is drawn much larger: a single signal molecule sits in a receptor "
            "in its skin, outside the cell, and a chain of three arrows runs down from the receptor to a small machine "
            "that makes the cell contract. No signal molecule is inside the cell.")
def opening_plate(c):
    body = bio.person(c, at=(0.0, 0.0), level=3, long=9.0)
    spot = body.spots

    # the adrenal gland pours a cloud of signal molecules into the blood
    gland = (spot["kidney"][0] + 0.2, spot["kidney"][1] + 0.5)
    c.circle(gland, 0.2, fill=tint(ENERGY, 0.35), color=ENERGY, width=1.0)
    c.text((gland[0] + 0.3, gland[1]), "adrenal gland", pos="right", color=ENERGY, math=False)

    # the signal reaches the heart, the liver and the lungs
    for name in ("heart", "liver", "lung"):
        p = spot[name]
        signal_dot(c, (p[0], p[1]), r=0.16, key=False)
        c.text((p[0] - 0.2, p[1]), name, pos="left", color="muted", math=False)
    # a small cloud rising from the gland into the vessels
    for dp in ((0.0, 0.5), (-0.3, 0.9), (0.25, 1.2), (-0.1, 1.5)):
        signal_dot(c, (gland[0] + dp[0], gland[1] + dp[1]), r=0.1, key=False)

    clock(c, (-2.9, 8.2), r=0.7, text="about 1 s")

    # the enlarged heart cell, to the right
    x0, x1, y0, y1 = 4.8, 9.2, 2.0, 7.0
    c.rounded_rect(x0, y0, x1, y1, 0.5, fill=tint("ink", 0.94), color="muted", width=1.0)
    bilayer(c, x0 + 0.3, x1 - 0.3, y1, h=0.7, rh=0.2)
    xr = (x0 + x1) / 2
    seven_helix(c, xr, y1, h=1.6, color=RECEPTOR, lit=True, pocket=True)
    signal_dot(c, (xr, y1 + 1.0), r=0.26, key=True)

    # the relay: a chain of three arrows down to the machine
    ys = (y1 - 1.0, y1 - 1.9, y1 - 2.8)
    for yy in ys:
        c.arrow((xr, yy + 0.05), (xr, yy - 0.6), color=RELAY_INK, width=1.3)

    # a small machine that makes the cell contract
    for yy in (y0 + 0.6, y0 + 0.9, y0 + 1.2):
        c.segment((xr - 1.2, yy), (xr + 1.2, yy), color=RESPONSE, width=1.3)
    c.text((xr, y0 + 0.2), "contracts", pos="below", color=RESPONSE, math=False)
    c.text((xr, y1 + 1.6), "one heart cell, enlarged", pos="above", color="ink", math=False)

    # zoom lines from the heart to the enlarged cell
    hx, hy = spot["heart"]
    c.segment((hx + 0.2, hy + 0.2), (x0, y1), color="light", width=0.7, dash="dashed")
    c.segment((hx + 0.2, hy - 0.2), (x0, y0), color="light", width=0.7, dash="dashed")
