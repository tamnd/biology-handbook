"""G2, Chapter 12, fig:g2-12-plant-recovers. A plant that a virus infects low down, and that grows healthy leaves later."""

from _g2_12 import LEAF, duplex, inch, leaf, lines, tint
from bhb.figlib import figure

STEM = tint("plastid", 0.25)
SICK = tint("wall", 0.6)
PANELS = 3
NAMES = ["the virus gets in", "the next leaves are ill", "later leaves are healthy"]


def spots(c, m, seed):
    for i, (u, v) in enumerate(((-0.1, 0.03), (0.02, -0.05), (0.09, 0.05), (0.17, -0.01), (-0.19, -0.02))):
        c.circle((m[0] + (u if seed > 0 else -u), m[1] + v), 0.026, fill="ink", color=None)


@figure("g2-12-plant-recovers", size=(5.29, 3.2), panels=PANELS, cols=3, share=False,
        alt="Three panels with one plant that grows. Panel a: a small plant with two pairs of leaves; one lower leaf has dark spots. "
            "Panel b: the plant is taller, and four more leaves have spots. Panel c: the plant is tallest; its two newest pairs of leaves at the top have no spots, "
            "and beside them short double pieces of RNA are drawn.")
def plant_recovers(*panels):
    for k, c in enumerate(panels):
        inch(c)
        c.path([(0, 0), (1.66, 2.5)], color=None, width=0)
        c.caption = NAMES[k]
        x, top = 0.83, (1.0, 1.55, 2.2)[k]
        c.path([(x, 0.1), (x, top)], color=STEM, width=2.6)
        c.segment((0.3, 0.1), (1.36, 0.1), color="muted", width=1.2)
        pairs = [(0.42, 0.62), (0.85, 0.62), (1.28, 0.56), (1.68, 0.52), (2.02, 0.4)][: (2, 3, 5)[k]]
        for n, (y, long) in enumerate(pairs):
            for s in (1, -1):
                ill = (k == 0 and n == 0 and s == 1) or (k == 1 and (n in (1, 2) or (n == 0 and s == 1))) or (k == 2 and (n in (1, 2) or (n == 0 and s == 1)))
                m = leaf(c, (x, y), 90 - 68 * s, long, 0.46, fill=SICK if ill else LEAF)
                if ill:
                    spots(c, m, s)
        leaf(c, (x, top - 0.02), 90, 0.24, 0.5)
        if k == 2:
            for a, b in ((0.02, 2.3), (0.2, 2.45), (1.36, 2.42), (1.2, 2.27)):
                duplex(c, a, a + 0.26, b, gap=0.08, step=0.055, width=1.4)
