"""C1, Chapter 8, fig:sorting-fork. At the trans Golgi apparatus two roads part. The default road, with no tag,
carries a protein on to the membrane and out. The tagged road: a lysosomal enzyme carries a mannose-6-phosphate tag,
a receptor in the membrane grips the tag, and a vesicle carries the pair toward the lysosome. Out is the default; a
tag is what diverts a protein to the lysosome.

A side arrow shows the missorting case (ev:sorting, kasper1996): cells lacking both receptors lose 85 percent or
more of the enzyme to the outside. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_08 import CYTO, FLOW, GOLGI, GRAIN, MEMBRANE, TAG, cargo_dot, golgi, lead, tag_flag, vesicle


CODE = "C1"

LEAK_PCT = 85       # cells with neither receptor lose 85 percent or more of the enzyme (kasper1996)


def lysosome(c, at, r):
    """The lysosome: a round bag of digestive enzymes, drawn with a few dots inside."""
    c.circle(at, r, fill=tint(GRAIN, 0.35), color="mutedtext", width=0.9)
    rs = np.random.default_rng(4)
    for _ in range(6):
        p = np.asarray(at, float) + rs.uniform(-0.6 * r, 0.6 * r, 2)
        c.circle(p, 0.07 * r + 0.06, fill="mutedtext", color=None)


@figure("c1-08-sorting-fork", size=(4.75, 2.6),
        alt="The trans side of the Golgi apparatus with two roads leaving. On the main road a cargo with no tag goes "
            "straight out to the cell membrane. On the side road a cargo carrying a small flag, marked "
            "mannose-6-phosphate, is caught by a receptor in the membrane and packed into a vesicle heading towards "
            "a lysosome.")
def sorting_fork(c):
    inches(c, 4.75, 2.6)
    # Outside is at the right of the cell membrane.
    c.polygon([(0, 0), (3.95, 0), (3.95, 2.48), (0, 2.48)], fill=CYTO, color=None)
    for a, b in ((0, 1.72), (2.04, 2.48)):
        c.segment((3.95, a), (3.95, b), color=MEMBRANE, width=1.8)
    golgi(c, (0.52, 1.25), 1.5, 0.55, n=5, angle=-90, bow=0.1)
    lines(c, (0.5, 0.24), r"trans side of\\the Golgi", color=GOLGI)
    # The main road: no tag, straight out.
    y = 1.88
    c.arrow((0.92, y - 0.15), (1.2, y - 0.03), color=FLOW, width=1.4)
    c.circle((1.42, y), 0.17, fill=tint(GRAIN, 0.7), color=GRAIN, width=0.9)
    cargo_dot(c, (1.42, y), 0.07)
    c.arrow((1.68, y), (3.6, y), color=FLOW, width=1.4)
    a = np.radians(np.linspace(48, 312, 40))
    bag = np.vstack([[(3.95, 2.04)], np.stack([3.82 + 0.15 * np.cos(a), y + 0.15 * np.sin(a)], axis=1), [(3.95, 1.72)]])
    c.polygon(bag, fill="white", color=None)
    c.polyline(bag, color=MEMBRANE, width=1.8)
    cargo_dot(c, (3.84, y), 0.06)
    cargo_dot(c, (4.2, y), 0.06)
    c.text((2.55, y + 0.05), "no tag: straight out", pos="above")
    c.text((4.32, 2.3), "outside", pos="center", color="muted")
    # The side road: a receptor in the wall of the bag holds the tag.
    c.arrow((0.92, 1.0), (1.2, 0.88), color=FLOW, width=1.4)
    p, r = np.array([1.55, 0.78]), 0.29
    c.circle(p, r, fill=tint(GRAIN, 0.7), color=GRAIN, width=0.9)
    for t in (125, 55):
        u = np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
        q = p + r * u
        cup = shape.place(np.array([(0.03, 0.05), (0.0, 0.0), (0.03, -0.05)]), q - 0.07 * u, t + 180)
        c.segment(q + 0.05 * u, q - 0.07 * u, color=MEMBRANE, width=2.0)
        c.polyline(cup, color=MEMBRANE, width=1.6)
    for x in (-0.1, 0.1):
        cargo_dot(c, p + [x, -0.12], 0.055)
        tag_flag(c, p + [x, -0.06], p + [x * 0.95, 0.09])
    c.arrow((1.92, 0.74), (2.86, 0.6), color=FLOW, width=1.4)
    at = np.array([3.25, 0.62])
    c.circle(at, 0.33, fill=tint(GRAIN, 0.35), color=GRAIN, width=1.1)
    for u in ((-0.15, 0.1), (0.1, 0.16), (0.16, -0.08), (-0.06, -0.15), (0.01, 0.01), (-0.2, -0.05)):
        cargo_dot(c, at + u, 0.045)
    c.text((3.25, 0.24), "lysosome", pos="below", gap=1.0)
    lead(c, (1.98, 1.24), (1.74, 1.04))
    c.text((1.98, 1.24), "receptor", pos="right", color=MEMBRANE, gap=1.5)
    lead(c, (1.55, 0.36), (1.47, 0.8))
    c.text((1.62, 0.36), "mannose-6-phosphate", pos="below", color=TAG, gap=1.0)
