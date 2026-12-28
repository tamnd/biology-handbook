"""C1, Chapter 12, fig:camp-relay. The cyclic AMP relay of mech:camp-relay in five panels, across a patch of the
heart cell skin. Read it as a bucket chain; panel 4 makes many messengers from one. Adrenaline stays outside
throughout. A drawing of our own, not to scale. The panels match the five steps of the mechanism, so PANELS = 5."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure
from bhb.figlib.bio import shape
from _c1_12 import (ENERGY, GPROTEIN, MESSENGER, alpha, cyclase, dot, enzyme, nucleotide, partner, patch, pocket, ring, seven,
    tag, target, wide7)


CODE = "C1"

PANELS = 5

XR = -2.1       # the receptor
XC = 1.9        # adenylyl cyclase


@figure("c1-12-camp-relay", size=(5.3, 2.75), alt="Five panels across a patch of membrane. Panel 1, a rust-red adrenaline sits in the receptor and a "
            "three-part G protein waits inside. Panel 2, the receptor has changed shape, the G protein swaps GDP for "
            "GTP and splits, and one part slides along the inside. Panel 3, that part docks on adenylyl cyclase and "
            "switches it on. Panel 4, adenylyl cyclase turns ATP into many teal rings of cyclic AMP that spread "
            "inward. Panel 5, the rings switch on a kinase, which adds a phosphate tag to a target protein. "
            "Adrenaline stays outside in every panel.")
def camp_relay(c):
    inches(c, 5.3, 2.75)
    wide, y0, y1, y = 0.88, 0.56, 2.42, 1.86
    x = [0.58 + 0.93 * k for k in range(5)]
    x = [a if k < 1 else a for k, a in enumerate(x)]
    words = (r"adrenaline\\binds", r"G protein\\splits", r"cyclase\\switched on", r"many\\cyclic AMP", r"kinase tags\\targets")
    m = [a + wide / 2 for a in x]
    w = wide7(0.058)
    holes = ([(m[0] - w, m[0] + w)], [(m[1] - 0.2 - w, m[1] - 0.2 + w)], [(m[2] + 0.04, m[2] + 0.34)], [(m[3] - 0.15, m[3] + 0.15)], ())
    for k in range(5):
        patch(c, x[k], x[k] + wide, y0, y1, y, holes[k])
        c.text((x[k] + 0.02, y1 + 0.02), str(k + 1), pos="above right", color="accent", gap=1)
        lines(c, (m[k], y0 - 0.04), words[k], pos="below", gap=1)
    seven(c, m[0], y, step=0.058, wide=0.05, lit=True)
    dot(c, pocket(m[0], y))
    # Panel 2: GDP leaves, GTP comes, alpha slides away under the membrane.
    a = m[1] - 0.2
    seven(c, a, y, step=0.058, wide=0.05, lit=True)
    dot(c, pocket(a, y))
    partner(c, (a - 0.05, y - 0.42), 0.9)
    alpha(c, (m[1] + 0.26, y - 0.42), 0.9)
    c.arrow((a + 0.1, y - 0.42), (m[1] + 0.12, y - 0.42), color=GPROTEIN)
    nucleotide(c, (a - 0.02, y - 0.95), "GDP")
    nucleotide(c, (m[1] + 0.22, y - 0.95), "GTP", on=True)
    c.arrow((a - 0.03, y - 0.58), (a - 0.03, y - 0.84), color=ENERGY)
    c.arrow((m[1] + 0.24, y - 0.84), (m[1] + 0.25, y - 0.56), color=ENERGY)
    # Panel 3: alpha with its GTP docks on the cyclase.
    a = m[2] + 0.19
    cyclase(c, a, y)
    alpha(c, (a - 0.31, y - 0.26), 0.9)
    nucleotide(c, (a - 0.36, y - 0.46), "GTP", on=True)
    # Panel 4: ATP goes in, many rings come out.
    a = m[3]
    cyclase(c, a, y)
    alpha(c, (a - 0.29, y - 0.24), 0.8, name=False)
    c.text((a + 0.41, y - 0.42), "ATP", pos="left", color=ENERGY, size="scriptsize", gap=0)
    c.arrow((a + 0.3, y - 0.36), (a + 0.19, y - 0.27), color=ENERGY)
    c.arrow((a, y - 0.34), (a, y - 0.54), color=MESSENGER)
    rs = shape.rng("many rings")
    for v in range(4):
        for u in range(3 + v):
            ring(c, (a + (u - (2 + v) / 2) * 0.13 + 0.02 * rs.rand(), y - 0.64 - 0.14 * v + 0.03 * rs.rand()))
    # Panel 5: the rings sit on the kinase, which tags its targets.
    a = m[4]
    enzyme(c, (a - 0.1, y - 0.5), 0.17, 0.12)
    for u in (-0.2, -0.06):
        ring(c, (a + u, y - 0.38))
    for u, v in ((-0.22, -1.08), (0.2, -1.0)):
        target(c, (a + u, y + v))
        tag(c, (a + u + 0.06, y + v + 0.1), 0.06)
        c.arrow((a - 0.1 + 0.3 * u, y - 0.64), (a + 0.85 * u, y + v + 0.24), color=ENERGY)
    c.text((0.54, 2.2), "outside", pos="left", color="muted", gap=0)
    c.text((0.54, 1.2), "inside", pos="left", color="muted", gap=0)
