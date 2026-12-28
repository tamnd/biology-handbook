"""E1, Chapter 13, fig:e1-13-three-drawings (02-one-tree-drawn-three-times.md). One tree, drawn three times: two nodes are turned
in the second drawing, and the third lies on its side."""

from _e1_13 import animal, line, ringed, say, time_arrow, w
from bhb.figlib import figure

W, H = w(1), 2.5
KINDS = {"pig": 0.37, "cow": 0.37, "hippo": 0.37, "whale": 0.37}


def upright(c, x0, order, joins):
    """A tree with its tips on top; joins are pairs (left end, right end) of numbers of tips, from the youngest node."""
    xs = [x0 + 0.44 * k for k in range(4)]
    top, slope = 1.70, 1.75
    for k, n in enumerate(order):
        animal(c, n, xs[k], top + 0.34, KINDS[n])
        say(c, xs[k], top + 0.15, n)
    ends = {k: (xs[k], top) for k in range(4)}
    first = None
    for lo, hi, a, b in joins:
        p = ((xs[lo] + xs[hi]) / 2, top - slope * (xs[hi] - xs[lo]) / 2)
        for e in (a, b):
            line(c, ends[e], p, color="ink", width=1.4)
        ends[(lo, hi)] = p
        first = first or p
    line(c, p, (p[0], p[1] - 0.16), color="ink", width=1.4)
    ringed(c, first)


@figure("e1-13-three-drawings", size=(W, H), aspect="equal",
        alt="Three drawings of one tree. In the first, the tips from left to right are pig, cow, hippo, whale. In the "
            "second, the node of hippo and whale and the node of the cow have been turned, and the tips are pig, whale, "
            "hippo, cow. In the third the tree lies on its side with time from left to right and square corners, and the "
            "tips from top to bottom are hippo, whale, cow, pig. In all three a ring marks the node of hippo and whale.")
def three_drawings(c):
    c.view(0, W, 0, H)
    upright(c, 0.42, ("pig", "cow", "hippo", "whale"), [(2, 3, 2, 3), (1, 3, 1, (2, 3)), (0, 3, 0, (1, 3))])
    time_arrow(c, (0.10, 0.40), (0.10, 1.70), "time", "right", at=(0.12, 0.70))
    upright(c, 2.22, ("pig", "whale", "hippo", "cow"), [(1, 2, 1, 2), (1, 3, (1, 2), 3), (0, 3, 0, (1, 3))])
    order = ("hippo", "whale", "cow", "pig")
    ys, right = [2.10, 1.62, 1.14, 0.66], 4.40
    for y, n in zip(ys, order, strict=True):
        animal(c, n, 5.05, y - (0.05 if n == "whale" else 0.11), KINDS[n])
        say(c, right + 0.0, y, n, pos="right")
    n1 = (4.12, (ys[0] + ys[1]) / 2)
    n2 = (3.92, (n1[1] + ys[2]) / 2)
    n3 = (3.72, (n2[1] + ys[3]) / 2)
    for n, a, b, xa, xb in ((n1, ys[0], ys[1], right, right), (n2, n1[1], ys[2], n1[0], right), (n3, n2[1], ys[3], n2[0], right)):
        c.path([(xa, a), (n[0], a), (n[0], b), (xb, b)], color="ink", width=1.4)
    c.segment((3.58, n3[1]), n3, color="ink", width=1.4)
    ringed(c, n1)
    time_arrow(c, (3.62, 0.30), (5.10, 0.30), "time", "center", at=(4.36, 0.15))
