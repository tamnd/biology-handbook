"""C1, Chapter 16, fig:cutting-setup. How to root a cutting from a houseplant, and the control that tells you the node
is what matters. Schematic, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape

from _c1_16 import STEM, lead, w

CODE = "C1"


def leaf(c, base, angle, long, **kw):
    """A leaf with its stalk at `base`."""
    out = shape.spline(np.array([(0.12, 0), (0.3, 0.16), (0.62, 0.17), (1, 0), (0.62, -0.17), (0.3, -0.16)]), 8, closed=True)
    line = shape.place(np.array([(0, 0), (0.88, 0)]), base, angle, long)
    c.polygon(shape.place(out, base, angle, long), color=STEM, width=0.8, **{"fill": tint(STEM, 0.7), **kw})
    c.segment(tuple(line[0]), tuple(line[1]), color=STEM, width=0.7)


@figure("c1-16-cutting-setup", size=(w(0.9), 2.75),
        alt="Left: a stem of a houseplant with leaves, and a cut made just below a node where a leaf joins. The"
            " lower leaves, drawn with dashed lines, are taken off. Right: the cutting standing in a clear glass"
            " of water, with the node under the water and the leaves above it. A second glass holds a cutting with"
            " no node for comparison.")
def cutting_setup(c):
    inches(c, w(0.9), 2.75)

    def stem(x, low, top, nodes):
        c.segment((x, low), (x, top), color=STEM, width=2.6)
        for k, y in enumerate(nodes):
            c.point((x, y), color=STEM, r=2.6)

    def glass(x):
        wet = 0.92
        c.polygon([(x - 0.33, 0.3), (x + 0.33, 0.3), (x + 0.37, wet), (x - 0.37, wet)], color=None, fill=tint("water", 0.75))
        c.segment((x - 0.37, wet), (x + 0.37, wet), color="water", width=0.9)
        c.polyline([(x - 0.42, 1.3), (x - 0.33, 0.3), (x + 0.33, 0.3), (x + 0.42, 1.3)], color="ink", width=1.1)
    # the cut
    x = 0.82
    stem(x, 0.42, 2.3, (0.98, 1.5, 2.02))
    leaf(c, (x, 2.02), 28, 0.55)
    leaf(c, (x, 2.02), 152, 0.55)
    leaf(c, (x, 2.3), 80, 0.33)
    leaf(c, (x, 1.5), 160, 0.55, fill="white", dash="dashed")
    leaf(c, (x, 0.98), 20, 0.55, fill="white", dash="dashed")
    c.segment((x - 0.3, 0.76), (x + 0.3, 0.88), color="accent", width=1.4)
    c.text((x + 0.33, 0.84), "cut here", pos="right", color="accent", gap=1)
    lines(c, (x + 0.24, 1.52), r"lower leaves\\taken off", pos="right", align="left")
    c.text((x - 0.24, 1.06), "node", pos="left", gap=1)
    lead(c, (x - 0.23, 1.05), (x - 0.06, 0.99))
    # the two glasses
    for x, nodes, words in ((2.72, (0.7, 1.45), r"node\\under water"), (4.02, (), r"control:\\no node")):
        glass(x)
        stem(x, 0.52, 2.05 if nodes else 1.62, nodes)
        for a, y, long in ((35, 1.98, 0.5), (145, 1.98, 0.5), (90, 2.05, 0.4)) if nodes else ():
            leaf(c, (x, y), a, long)
        lines(c, (x, 0.24), words, pos="below", color="accent" if nodes else "ink", gap=0)
    c.segment((2.15, 0.29), (4.6, 0.29), color="ink", width=1.4)
