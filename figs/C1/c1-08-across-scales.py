"""C1, Chapter 8, fig:across-scales. Four stops, left to right, each a step coarser: a molecule, a cell, an organ and
a body. The same idea, an address and a carrier, holds at every stop, and one smooth arrow carries that theme across
them. Each stop names its scale in metres. A drawing of our own, not to scale within a stop."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import bio, figure, tint
from bhb.figlib.bio import shape
from _c1_08 import (BLOOD, CARGO, CYTO, FLOW, GRAIN, MEMBRANE, NUCLEUS, TAG, cargo_dot, flow_arrow, folds, lead, sac, tag_flag)


CODE = "C1"

STEP = 9.0


@figure("c1-08-across-scales", size=(5.3, 2.35), alt="Four stops from left to right, each larger than the last. A single protein with a short tag. A cell"
            " with vesicles carrying tagged cargo from an inner network to the membrane. An organ, the pancreas,"
            " with hormone passing from islet cells into a blood vessel. A whole body with a hormone travelling in"
            " the blood from the pancreas to a muscle. The tag and the carriers, a bag and the blood, are named.")
def across_scales(c):
    inches(c, 5.3, 2.35)
    xs = (0.55, 1.85, 3.25, 4.6)
    y = 1.3
    # A protein with its tag.
    c.polygon(shape.place(shape.blob(0.26, 0.21, rough=0.12, rs=shape.rng("protein")), (xs[0] - 0.05, y - 0.05)), fill=tint(CARGO, 0.25),
              color=CARGO, width=1.0)
    tag_flag(c, (xs[0] + 0.07, y + 0.13), (xs[0] + 0.2, y + 0.4))
    # A cell: bags carry tagged cargo from the network to the membrane.
    at = np.array([xs[1], y])
    c.polygon(shape.place(shape.blob(0.56, 0.52, rough=0.03, rs=shape.rng("cell")), at), fill=CYTO, color=MEMBRANE, width=1.4)
    core = at + [-0.2, 0.12]
    c.circle(tuple(core), 0.17, fill=tint(NUCLEUS, 0.75), color=NUCLEUS, width=0.8)
    sac(c, folds(core, 0.23, 0.08, 2, -130, 25), 0.04, width=0.7)
    flow_arrow(c, [at + [0.13, 0.0], at + [0.27, -0.08], at + [0.39, -0.17]], width=1.0)
    for q in ((0.2, 0.12), (0.4, 0.02), (0.18, -0.24), (0.33, -0.31)):
        p = at + q
        c.circle(tuple(p), 0.058, fill=tint(GRAIN, 0.7), color=GRAIN, width=0.7)
        cargo_dot(c, tuple(p + [-0.012, -0.014]), 0.022)
        tag_flag(c, p + [0.0, 0.0], p + [0.022, 0.035])
    # An organ: the pancreas with islets, and a vessel that takes the hormone.
    x = xs[2]
    organ = shape.tube(shape.spline(np.array([(x - 0.52, y + 0.02), (x - 0.2, y + 0.22), (x + 0.15, y + 0.2), (x + 0.52, y + 0.3)])),
                       np.interp(np.linspace(0, 1, 25), [0, 0.08, 0.25, 0.6, 0.92, 1], [0.12, 0.34, 0.4, 0.3, 0.2, 0.08]),)
    c.polygon(shape.soften(organ, 3), fill=tint("plastid", 0.7), color="plastid", width=1.0)
    for q in ((-0.28, 0.12), (0.02, 0.22), (0.3, 0.22)):
        c.circle((x + q[0], y + q[1]), 0.055, fill=tint(CARGO, 0.4), color=CARGO, width=0.7)
    band = shape.spline(np.array([(x - 0.55, y - 0.36), (x, y - 0.22), (x + 0.55, y - 0.3)]))
    c.polyline(band, color=BLOOD, width=6.5)
    c.polyline(band, color=tint(BLOOD, 0.75), width=4.6)
    c.arrow((x + 0.02, y + 0.14), (x + 0.02, y - 0.13), color=FLOW, width=1.0)
    for q in ((-0.05, -0.23), (0.14, -0.235), (0.34, -0.265)):
        cargo_dot(c, (x + q[0], y + q[1]), 0.022)
    # A body: the blood takes the hormone from the pancreas to a muscle.
    bio.person(c, (xs[3], 0.68), long=1.5, level=1)
    p, q = np.array([xs[3] + 0.01, 1.62]), np.array([xs[3] + 0.09, 1.2])
    flow_arrow(c, [p, (xs[3] + 0.03, 1.42), q], color=BLOOD, width=1.4)
    cargo_dot(c, tuple(p), 0.034)
    for k, (name, size) in enumerate((("molecule", "a few nm"), ("cell", r"about 10 \textmu m"), ("organ", "about 15 cm"), ("body", "about 1.7 m"))):
        c.text((xs[k], 0.45), name, pos="center")
        c.text((xs[k], 0.24), size, pos="center", color="muted")
        if k:
            c.arrow(((xs[k - 1] + xs[k]) / 2 - 0.12, 0.45), ((xs[k - 1] + xs[k]) / 2 + 0.12, 0.45), color="muted", width=0.8)
    c.text((xs[0] + 0.28, y + 0.42), "tag", pos="right", color=TAG, gap=0.5)
    lead(c, (xs[1] + 0.3, y + 0.68), (xs[1] + 0.21, y + 0.19))
    c.text((xs[1] + 0.3, y + 0.68), "carrier: a bag", pos="above", gap=1.0)
    lead(c, (xs[2], y - 0.5), (xs[2] - 0.1, y - 0.26))
    c.text((xs[2], y - 0.48), "carrier: the blood", pos="below", gap=0.5)
    c.text((xs[2] + 0.05, y + 0.45), "islets", pos="above", gap=1.0)
    lead(c, (xs[2] + 0.05, y + 0.46), (xs[2] + 0.02, y + 0.28))
