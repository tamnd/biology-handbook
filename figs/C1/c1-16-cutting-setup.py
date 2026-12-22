"""C1, Chapter 16, fig:cutting-setup. How to root a cutting from a houseplant, and the control that tells you the node
is what matters. Schematic, not to scale."""

from bhb.figlib import figure, tint

import _c1_16 as k

CODE = "C1"

WATER = "water"
LEAF = "plastid"


def glass(c, cx, water_top=1.1):
    c.polyline([(cx - 0.95, 2.1), (cx - 0.75, 0.0), (cx + 0.75, 0.0), (cx + 0.95, 2.1)], color=k.INK, width=1.1)
    c.path([(cx - 0.86, water_top), (cx - 0.75, 0.05), (cx + 0.75, 0.05), (cx + 0.86, water_top)],
           color=None, closed=True, fill=tint(WATER, 0.75))
    c.segment((cx - 0.86, water_top), (cx + 0.86, water_top), color=WATER, width=0.8)


def leaf(c, at, sign=1):
    x, y = at
    c.path([(x, y), (x + sign * 0.5, y + 0.28), (x + sign * 0.85, y + 0.05), (x + sign * 0.45, y - 0.12), (x, y)],
           color=LEAF, width=0.9, closed=True, fill=tint(LEAF, 0.7))


@figure("c1-16-cutting-setup", size=(4.4, 3.0),
        alt="Two glasses of water on a windowsill. In the left glass a stem cutting stands with a node below the water "
            "line; its lower leaves have been removed and a pair of leaves is kept at the top. In the right glass, the "
            "control, a plain length of stem with no node sits in the water. A note says this is not to scale.")
def cutting_setup(c):
    c.segment((-0.3, 0.0), (8.3, 0.0), color=k.INK, width=1.2)         # the windowsill
    c.segment((-0.3, 0.0), (-0.3, -0.25), color=k.INK, width=1.0)
    c.segment((8.3, 0.0), (8.3, -0.25), color=k.INK, width=1.0)

    # Left: the cutting, a node held under the water.
    glass(c, 2.0)
    c.segment((2.0, 0.4), (2.0, 3.4), color=LEAF, width=1.6)
    node = (2.0, 0.8)
    c.circle(node, 0.1, color="accent", width=1.2, fill=tint("accent", 0.5))
    for s in (-1, 1):
        c.segment((2.0, 2.0), (2.0 + s * 0.08, 2.0), color=LEAF, width=1.2)   # scars where leaves were removed
    leaf(c, (2.0, 3.1), sign=1)
    leaf(c, (2.0, 3.0), sign=-1)
    c.arrow((3.5, 0.8), (2.2, 0.8), color="accent", width=0.9)
    c.text((3.6, 0.8), "node under water", pos="right", color="accent")
    c.text((2.0, -0.35), "cutting with a node", pos="below")

    # Right: the control, a length of stem with no node.
    glass(c, 6.5)
    c.segment((6.5, 0.4), (6.5, 3.0), color=LEAF, width=1.6)
    leaf(c, (6.5, 2.8), sign=1)
    leaf(c, (6.5, 2.7), sign=-1)
    c.text((6.5, -0.35), "control: no node", pos="below")

    k.note(c, (8.3, 3.6), "not to scale", pos="left")
