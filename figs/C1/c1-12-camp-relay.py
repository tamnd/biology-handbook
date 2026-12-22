"""C1, Chapter 12, fig:camp-relay. The cyclic AMP relay of mech:camp-relay in five panels, across a patch of the
heart cell skin. Read it as a bucket chain; panel 4 makes many messengers from one. Adrenaline stays outside
throughout. A drawing of our own, not to scale. The panels match the five steps of the mechanism, so PANELS = 5."""

import numpy as np

from bhb.figlib import figure

from _c1_12 import (ENERGY, ENZYME, GPROTEIN, MESSENGER, RECEPTOR, bilayer,
                    gprotein, messenger_ring, phosphate_tag, seven_helix,
                    signal_dot)

CODE = "C1"

PANELS = 5

XR = -2.1       # the receptor
XC = 1.9        # adenylyl cyclase


def patch(c):
    bilayer(c, -3.4, 3.4, 0.0, h=1.1)
    c.text((-3.5, 1.35), "outside", pos="left", color="muted")
    c.text((-3.5, -1.35), "inside", pos="left", color="muted")


def cyclase(c, on=False):
    """Adenylyl cyclase, an enzyme in the membrane. A small glow marks it when switched on."""
    c.rounded_rect(XC - 0.5, -1.0, XC + 0.5, 1.0, 0.22, fill=None, color=ENZYME, width=2.4)
    if on:
        for a in range(0, 360, 45):
            c.segment((XC + 0.62 * np.cos(np.radians(a)), 0.62 * np.sin(np.radians(a)) + 0.0),
                      (XC + 0.9 * np.cos(np.radians(a)), 0.9 * np.sin(np.radians(a))),
                      color=ENZYME, width=0.8)


@figure("c1-12-camp-relay", size=(4.8, 2.4), panels=5,
        alt="Five panels across a patch of membrane. Panel 1, a rust-red adrenaline sits in the receptor and a "
            "three-part G protein waits inside. Panel 2, the receptor has changed shape, the G protein swaps GDP for "
            "GTP and splits, and one part slides along the inside. Panel 3, that part docks on adenylyl cyclase and "
            "switches it on. Panel 4, adenylyl cyclase turns ATP into many teal rings of cyclic AMP that spread "
            "inward. Panel 5, the rings switch on a kinase, which adds a phosphate tag to a target protein. "
            "Adrenaline stays outside in every panel.")
def camp_relay(p1, p2, p3, p4, p5):
    for k, c in enumerate((p1, p2, p3, p4, p5), start=1):
        c.label((0, 2.4), str(k), pos="above")

    # 1. adrenaline binds the receptor
    patch(p1)
    seven_helix(p1, XR, 0.0, h=2.0, color=RECEPTOR)
    signal_dot(p1, (XR, 0.95), r=0.24, key=False)
    gprotein(p1, (XR + 1.3, -1.5))
    p1.caption = "adrenaline binds"

    # 2. the G protein swaps GDP for GTP and splits; one part slides away
    patch(p2)
    seven_helix(p2, XR, 0.0, h=2.0, color=RECEPTOR, lit=True)
    signal_dot(p2, (XR, 0.95), r=0.24, key=False)
    gprotein(p2, (XR + 1.1, -1.5), split=True, slide=2.0)
    p2.label((XR + 1.1, -2.3), r"\mathrm{GDP}\!\to\!\mathrm{GTP}", pos="below", color=ENERGY, size="footnotesize")
    p2.caption = "G protein splits"

    # 3. the sliding part docks on adenylyl cyclase and switches it on
    patch(p3)
    seven_helix(p3, XR, 0.0, h=2.0, color=RECEPTOR, lit=True)
    signal_dot(p3, (XR, 0.95), r=0.24, key=False)
    cyclase(p3, on=True)
    p3.circle((XC - 0.85, -1.3), 0.32, fill=None, color=GPROTEIN, width=1.2)
    p3.label((XC - 0.85, -1.3), r"\alpha", pos="center", color=GPROTEIN)
    p3.caption = "cyclase switched on"

    # 4. many ATP become many cyclic AMP, spreading inward
    patch(p4)
    seven_helix(p4, XR, 0.0, h=2.0, color=RECEPTOR, lit=True)
    signal_dot(p4, (XR, 0.95), r=0.24, key=False)
    cyclase(p4, on=True)
    p4.label((XC, 1.5), r"\mathrm{ATP}", pos="above", color=ENERGY, size="footnotesize")
    rng = np.random.default_rng(12)
    pts = rng.uniform((-3.0, -2.6), (3.0, -0.6), size=(15, 2))
    for q in pts:
        messenger_ring(p4, q, r=0.14)
    p4.arrow((XC - 0.3, -1.1), (-1.6, -1.9), color=MESSENGER, width=1.0)
    p4.caption = "many cyclic AMP"

    # 5. cyclic AMP switches on a kinase, which tags a target protein
    patch(p5)
    seven_helix(p5, XR, 0.0, h=2.0, color=RECEPTOR, lit=True)
    signal_dot(p5, (XR, 0.95), r=0.24, key=False)
    messenger_ring(p5, (-1.3, -1.4), r=0.16)
    p5.rounded_rect(0.1, -2.0, 1.2, -0.9, 0.2, fill=None, color=ENZYME, width=2.0)   # the kinase
    p5.text((0.65, -2.5), "kinase", pos="below", color=ENZYME)
    p5.circle((2.5, -1.3), 0.4, fill=None, color="ink", width=1.2)                   # a target protein
    phosphate_tag(p5, (2.85, -0.8), r=0.17)
    p5.arrow((1.25, -1.4), (1.95, -1.35), color=ENERGY, width=1.0)
    p5.caption = "kinase tags targets"
