"""C1, Chapter 4, fig:across-scales. The same mixture, water and a crowd of big molecules, from a molecule to a world."""

import numpy as np

from _c1_04 import PROTEIN, WATER

from bhb.figlib import FULL, figure, tint
from bhb.figlib.bio import not_to_scale, shape

CODE = "C1"

R = 3.0        # the radius of the pale water disc at each stop
STEP = 9.0     # the gap between stops
WATER_PCT = 60     # a human body is about 60 percent water


def disc(c, x, y):
    """The pale water medium that stands behind every stop."""
    c.circle((x, y), R, fill=tint(WATER, 0.5), color=WATER, width=0.5)


def blobs(c, at, n, seed, r=0.5, spread=1.8):
    rs = shape.rng(seed)
    for i in range(n):
        p = np.asarray(at, float) + rs.uniform(-spread, spread, 2)
        pts = shape.place(shape.blob(r, rough=0.2, rs=shape.rng(seed, i), n=16), at=p)
        c.polygon(pts, fill=tint(PROTEIN, 0.6), color="ink", width=0.35)


@figure("c1-04-across-scales", size=(FULL, 2.6), aspect="auto",
        alt="Five stops on a line of sizes, left to right, not to scale. A single folded protein with its water "
            "coat. The crowded cytoplasm of a bacterium. A human cell with the same crowd inside one of its rooms. A "
            "whole human body marked about sixty percent water. A landscape of living things marked mostly water. "
            "Water is a pale fill at every stop and the big molecules are darker shapes.")
def across_scales(c):
    assert WATER_PCT == 60
    y = 0.0
    xs = [i * STEP for i in range(5)]
    c.segment((xs[0] - R, y), (xs[-1] + R, y), color="muted", width=0.5)

    disc(c, xs[0], y)
    pts = shape.place(shape.blob(1.1, rough=0.18, rs=shape.rng("prot"), n=22), at=(xs[0], y))
    c.polygon(pts, fill=tint(PROTEIN, 0.55), color="ink", width=0.5)
    rs = shape.rng("coat")
    for _ in range(26):
        a, rad = rs.uniform(0, 6.28), rs.uniform(1.4, 2.5)
        c.circle((xs[0] + rad * np.cos(a), y + rad * np.sin(a)), 0.12, fill=tint(WATER, 0.3), color=WATER, width=0.25)
    c.text((xs[0], y - R - 0.6), r"\text{one protein}", pos="below", color="ink")

    disc(c, xs[1], y)
    cap = shape.place(shape.capsule(5.2, 3.0), at=(xs[1], y))
    c.polygon(cap, fill=tint(WATER, 0.35), color="ink", width=0.5)
    blobs(c, (xs[1], y), 12, "bact", r=0.4, spread=1.9)
    c.text((xs[1], y - R - 0.6), r"\text{a bacterium}", pos="below", color="ink")

    disc(c, xs[2], y)
    c.circle((xs[2], y), 2.6, fill=tint(WATER, 0.35), color="ink", width=0.5)
    room = shape.place(shape.blob(1.0, rough=0.12, rs=shape.rng("room"), n=16), at=(xs[2] + 0.6, y + 0.4))
    c.polygon(room, fill=tint(WATER, 0.2), color="ink", width=0.4)
    blobs(c, (xs[2] + 0.6, y + 0.4), 7, "hroom", r=0.28, spread=0.8)
    c.text((xs[2], y - R - 0.6), r"\text{a human cell}", pos="below", color="ink")

    disc(c, xs[3], y)
    _person(c, xs[3], y)
    c.text((xs[3], y - R - 0.6), r"\text{a human body}", pos="below", color="ink")
    c.text((xs[3], y + R - 0.2), r"\text{about } 60\%\ \text{water}", pos="center", color=WATER)

    disc(c, xs[4], y)
    _land(c, xs[4], y)
    c.text((xs[4], y - R - 0.6), r"\text{living things}", pos="below", color="ink")
    c.text((xs[4], y + R - 0.2), r"\text{mostly water}", pos="center", color=WATER)

    not_to_scale(c, (xs[-1] + R, y - R - 1.6), pos="left")


def _person(c, x, y):
    c.circle((x, y + 1.5), 0.55, fill=tint(WATER, 0.4), color="ink", width=0.5)
    c.polygon([(x - 0.7, y + 0.8), (x + 0.7, y + 0.8), (x + 0.5, y - 1.6), (x - 0.5, y - 1.6)],
              fill=tint(WATER, 0.4), color="ink", width=0.5)


def _land(c, x, y):
    c.segment((x - 2.4, y - 0.6), (x + 2.4, y - 0.6), color="ink", width=0.6)
    c.polygon([(x - 1.4, y - 0.6), (x - 1.0, y - 0.6), (x - 1.2, y - 2.0)], fill=tint(WATER, 0.4), color="ink",
              width=0.4)      # a trunk
    c.circle((x - 1.2, y + 0.3), 0.8, fill=tint("plastid", 0.5), color="ink", width=0.5)
    c.circle((x + 1.1, y - 1.1), 0.7, fill=tint(WATER, 0.3), color=WATER, width=0.4)      # a pond
