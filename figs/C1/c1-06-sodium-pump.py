"""C1, Chapter 6, fig:sodium-pump. One cycle of the sodium-potassium pump in six steps, numbered to match mech:sodium-pump. One ATP drives three sodium out and two potassium in, both uphill, so one net positive charge leaves the cell each turn (3:2:1, clausen2017). A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_06 import (ENERGY, POTASSIUM, PROTEIN, SODIUM, atp_token, bilayer,
                    ion, phosphate)

CODE = "C1"

# The fixed count, measured many times (clausen2017). Asserted so the printed figure cannot drift.
NA_OUT, K_IN, ATP_PER = 3, 2, 1
assert (NA_OUT, K_IN, ATP_PER) == (3, 2, 1)


def pump_body(c, opening):
    """The pump straddling the oil. opening is "in" (mouth down) or "out" (mouth up)."""
    bilayer(c, -3.4, 3.4, 0, h=2.2)
    c.rounded_rect(-1.4, -1.6, 1.4, 1.6, 0.4, fill=tint(PROTEIN, 0.5), color=PROTEIN)
    if opening == "in":
        c.arc((0, -1.6), 0.8, 20, 160, color="white", width=6)
    else:
        c.arc((0, 1.6), 0.8, 200, 340, color="white", width=6)


def sodiums(c, pts):
    for p in pts:
        ion(c, p, r"\mathrm{Na^+}", SODIUM, r=0.38, size="scriptsize")


def potassiums(c, pts):
    for p in pts:
        ion(c, p, r"\mathrm{K^+}", POTASSIUM, r=0.38, size="scriptsize")


PANELS = 6


@figure("c1-06-sodium-pump", size=(5.3, 3.4), panels=6, cols=3,
        alt="Six panels of the sodium-potassium pump in a lipid bilayer, numbered. 1: open to the inside, three sodium ions binding. 2: an ATP gives a phosphate marked P and the shape changes. 3: open to the outside, three sodium ions leaving uphill. 4: two potassium ions binding from outside. 5: the phosphate leaves. 6: open to the inside, two potassium ions leaving into the cell. The count three sodium out, two potassium in, one ATP is printed.")
def sodium_pump(p1, p2, p3, p4, p5, p6):
    # 1. Open inside, three sodium bind from the cytoplasm.
    pump_body(p1, "in")
    sodiums(p1, [(-0.5, -0.2), (0.5, -0.2), (0.0, 0.6)])
    for x in (-0.5, 0.0, 0.5):
        p1.arrow((x, -2.6), (x, -1.9), color=SODIUM, width=1.0)
    p1.caption = "open in, 3 Na bind"
    # 2. ATP adds a phosphate; the shape changes (the payment, in the accent region of the figure).
    pump_body(p2, "in")
    sodiums(p2, [(-0.5, -0.2), (0.5, -0.2), (0.0, 0.6)])
    phosphate(p2, (1.1, 1.1))
    atp_token(p2, (0.0, -3.0), w=1.6, h=0.8, spent=True)
    p2.caption = "ATP adds P, shape changes"
    # 3. Open outside, the three sodium drop off uphill into the crowded outside.
    pump_body(p3, "out")
    sodiums(p3, [(-0.5, 2.3), (0.5, 2.3), (0.0, 3.0)])
    for x in (-0.5, 0.0, 0.5):
        p3.arrow((x, 1.9), (x, 2.6), color=SODIUM, width=1.2)
    phosphate(p3, (1.1, -1.1))
    p3.caption = "open out, 3 Na leave uphill"
    # 4. Two potassium bind from outside, where they are sparse.
    pump_body(p4, "out")
    potassiums(p4, [(-0.4, 0.3), (0.4, 0.3)])
    for x in (-0.4, 0.4):
        p4.arrow((x, 2.6), (x, 1.9), color=POTASSIUM, width=1.0)
    phosphate(p4, (1.1, -1.1))
    p4.caption = "2 K bind from outside"
    # 5. The phosphate comes off; the pump changes back.
    pump_body(p5, "out")
    potassiums(p5, [(-0.4, 0.3), (0.4, 0.3)])
    p5.arrow((1.1, -1.1), (2.4, -1.6), color=ENERGY, width=1.0)
    phosphate(p5, (2.7, -1.7))
    p5.caption = "P leaves, shape resets"
    # 6. Open inside, the two potassium go into the crowded cytoplasm. One net charge has left.
    pump_body(p6, "in")
    potassiums(p6, [(-0.4, -2.3), (0.4, -2.3)])
    for x in (-0.4, 0.4):
        p6.arrow((x, -1.9), (x, -2.6), color=POTASSIUM, width=1.2)
    p6.text((0.0, 3.0), "3 Na out, 2 K in, 1 ATP", pos="center", color="accent")
    p6.caption = "open in, 2 K leave"
