"""C1, Chapter 8, fig:across-scales. Four stops, left to right, each a step coarser: a molecule, a cell, an organ and
a body. The same idea, an address and a carrier, holds at every stop, and one smooth arrow carries that theme across
them. Each stop names its scale in metres. A drawing of our own, not to scale within a stop."""

import numpy as np

from bhb.figlib import FULL, figure, tint

from _c1_08 import BLOOD, CARGO, CYTO, ER, FLOW, GOLGI, MEMBRANE, NUCLEUS, TAG, cargo_dot, tag_flag

CODE = "C1"

STEP = 9.0


@figure("c1-08-across-scales", size=(FULL, 2.7), aspect="auto",
        alt="Four stops from left to right, each larger than the last. A single protein with a short tag. A cell "
            "with vesicles carrying tagged cargo from an inner network to the membrane. An organ, the pancreas, with "
            "hormone passing from islet cells into a blood vessel. A whole body with a hormone travelling in the "
            "blood from the pancreas to a muscle. At each stop a tag and a carrier are marked.")
def across_scales(c):
    xs = [i * STEP for i in range(4)]
    scales = ["about 1 nm", "about 10 \u00b5m", "a few cm", "about 1 m"]
    names = ["molecule", "cell", "organ", "body"]

    molecule(c, xs[0])
    cell(c, xs[1])
    organ(c, xs[2])
    body(c, xs[3])

    for x, name, scale in zip(xs, names, scales):
        c.text((x, -2.7), name, pos="below")
        c.text((x, -3.3), scale, pos="below", color="mutedtext")

    c.spline([(xs[0] - 2.4, -4.4), (xs[1], -4.1), (xs[2], -4.4), (xs[3] + 1.6, -4.1)], color=FLOW, width=1.6,
             cap="round")
    c.arrow((xs[3] + 1.6, -4.1), (xs[3] + 2.4, -4.05), color=FLOW, width=1.6)
    c.text(((xs[0] + xs[3]) / 2, -5.0), "cargo with an address rides in a carrier", pos="below", color=FLOW)


def molecule(c, x):
    """One insulin molecule with its address: a cargo blob and a small tag flag."""
    c.circle((x, 0.3), 1.0, fill=tint(CARGO, 0.25), color=CARGO, width=1.0)
    tag_flag(c, (x + 0.7, 0.9), (x + 1.6, 1.6))
    c.text((x, 0.3), "insulin", pos="center", color="white")


def cell(c, x):
    """A beta cell with its one-way road from the inner network out to the membrane."""
    c.circle((x, 0.3), 2.1, fill=CYTO, color=MEMBRANE, width=1.2)
    c.circle((x - 1.0, 0.8), 0.6, fill=tint(NUCLEUS, 0.55), color=NUCLEUS, width=0.7)
    s = np.linspace(0, 1, 16)
    c.polyline(np.stack([x - 0.2 + 0.9 * s, 1.1 + 0.25 * np.sin(5 * np.pi * s)], axis=1), color=ER, width=0.8)
    for k in range(3):
        c.segment((x + 0.3, -0.2 + k * 0.22), (x + 1.1, -0.2 + k * 0.22), color=GOLGI, width=0.8)
    c.spline([(x - 0.2, 1.0), (x + 0.7, 0.1), (x + 1.4, -1.1)], color=FLOW, width=1.3, cap="round")
    c.arrow((x + 1.4, -1.1), (x + 1.7, -1.6), color=FLOW, width=1.3)
    cargo_dot(c, (x + 1.5, -1.3), 0.22)


def organ(c, x):
    """The pancreas with one islet marked, passing hormone into a blood vessel."""
    pts = [(x - 2.2, 0.2), (x - 1.0, 1.1), (x + 0.6, 1.0), (x + 2.0, 0.3), (x + 1.2, -0.6), (x - 0.6, -0.8),
           (x - 1.8, -0.5)]
    c.spline(pts, color="mutedtext", width=1.0, closed=True, fill=tint("plastid", 0.5))
    c.circle((x - 0.2, 0.4), 0.45, fill=tint("plastid", 0.2), color="ink", width=0.6)
    c.segment((x - 2.4, -0.9), (x + 2.3, -1.2), color=BLOOD, width=2.0)
    cargo_dot(c, (x + 0.1, -0.9), 0.18)
    c.text((x - 0.2, 0.9), "islet", pos="above")


def body(c, x):
    """A person with insulin in the blood reaching the muscle and the liver."""
    c.circle((x, 1.7), 0.5, fill=CYTO, color=MEMBRANE, width=0.8)
    c.polygon([(x - 0.7, 1.1), (x + 0.7, 1.1), (x + 0.5, -1.4), (x - 0.5, -1.4)], fill=CYTO, color=MEMBRANE, width=0.8)
    c.circle((x + 0.15, 0.3), 0.22, fill=tint("plastid", 0.4), color="ink", width=0.5)      # the pancreas
    c.spline([(x + 0.15, 0.3), (x - 0.3, -0.2), (x - 0.35, -1.0)], color=BLOOD, width=1.2)   # to a muscle
    c.spline([(x + 0.15, 0.3), (x + 0.3, 0.6)], color=BLOOD, width=1.2)                       # to the liver
    for p in ((x - 0.35, -0.6), (x + 0.28, 0.55)):
        cargo_dot(c, p, 0.12)
