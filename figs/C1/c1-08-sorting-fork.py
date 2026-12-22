"""C1, Chapter 8, fig:sorting-fork. At the trans Golgi apparatus two roads part. The default road, with no tag,
carries a protein on to the membrane and out. The tagged road: a lysosomal enzyme carries a mannose-6-phosphate tag,
a receptor in the membrane grips the tag, and a vesicle carries the pair toward the lysosome. Out is the default; a
tag is what diverts a protein to the lysosome.

A side arrow shows the missorting case (ev:sorting, kasper1996): cells lacking both receptors lose 85 percent or
more of the enzyme to the outside. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import WIDE, figure, tint

from _c1_08 import CARGO, GOLGI, GRAIN, MEMBRANE, TAG, cargo_dot, crooked_arrow, flow_arrow, golgi_patch, tag_flag

CODE = "C1"

LEAK_PCT = 85       # cells with neither receptor lose 85 percent or more of the enzyme (kasper1996)


def lysosome(c, at, r):
    """The lysosome: a round bag of digestive enzymes, drawn with a few dots inside."""
    c.circle(at, r, fill=tint(GRAIN, 0.35), color="mutedtext", width=0.9)
    rs = np.random.default_rng(4)
    for _ in range(6):
        p = np.asarray(at, float) + rs.uniform(-0.6 * r, 0.6 * r, 2)
        c.circle(p, 0.07 * r + 0.06, fill="mutedtext", color=None)


@figure("c1-08-sorting-fork", size=(WIDE, 2.9),
        alt="The trans side of the Golgi apparatus with two roads leaving. On the main road a cargo with no tag goes "
            "straight out to the cell membrane. On the side road a cargo carrying a small flag, marked "
            "mannose-6-phosphate, is caught by a receptor in the membrane and packed into a vesicle heading towards "
            "a lysosome.")
def sorting_fork(c):
    assert LEAK_PCT == 85

    # the cell membrane along the top; outside is above it
    c.polygon([(-6, 3.2), (6, 3.2), (6, 2.8), (-6, 2.8)], fill=tint(MEMBRANE, 0.4), color=MEMBRANE, width=0.6)
    c.label((5.6, 3.6), "out of the cell", pos="above", color=MEMBRANE, math=False)

    golgi_patch(c, (-4.6, 0.3), 1.8, 1.6, sacs=5)
    c.label((-4.6, -0.9), "trans Golgi", pos="below", color=GOLGI, math=False)

    # the default road: no tag, up to the membrane and out
    cargo_dot(c, (-1.9, 1.6), 0.3)
    flow_arrow(c, [(-3.4, 0.9), (-2.2, 1.6), (-1.0, 2.7), (-0.6, 3.6)])
    c.label((-2.3, 2.3), "no tag: the default", pos="left", math=False)

    # the tagged road: a lysosomal enzyme with a mannose-6-phosphate tag
    cargo_dot(c, (-3.3, -0.6), 0.3)
    tag_flag(c, (-3.1, -0.5), (-2.6, 0.1))
    c.label((-2.5, 0.2), "mannose-6-phosphate tag", pos="right", color=TAG, math=False)

    # a receptor in a vesicle membrane grips the tag
    c.circle((0.8, -1.0), 0.9, fill=tint(GRAIN, 0.6), color=GRAIN, width=0.9)
    cargo_dot(c, (0.6, -1.1), 0.26)
    c.segment((0.9, -0.2), (0.9, -0.55), color=MEMBRANE, width=2.2)          # the receptor in the rim
    c.polyline([(0.75, -0.55), (0.9, -0.75), (1.05, -0.55)], color=MEMBRANE, width=1.4)
    c.label((1.9, -0.3), "receptor", pos="right", color=MEMBRANE, math=False)
    flow_arrow(c, [(-2.9, -0.7), (-1.2, -1.1), (-0.1, -1.0)])

    lysosome(c, (4.4, -1.6), 1.0)
    c.label((4.4, -2.7), "lysosome", pos="below", math=False)
    flow_arrow(c, [(1.7, -1.1), (2.8, -1.4), (3.4, -1.5)])

    # the missorting case: without the receptor, 85 percent or more leaks out
    crooked_arrow(c, (-2.9, -0.2), (2.4, 3.3), wiggles=4, amp=0.3)
    c.label((2.5, 3.0), "85 percent or more leaks out", pos="right", color="accent", math=False)
    c.label((2.5, 2.4), "without the receptor", pos="right", math=False)
