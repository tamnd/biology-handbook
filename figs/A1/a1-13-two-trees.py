"""A1, Chapter 13, fig:a1-13-two-trees (section 6). The old and the new tree of the chordates."""

from _a1_13 import baglet, fishlet, gain, head, loss, old, say, slip, tree, w
from bhb.figlib import figure

W, H = w(1), 2.95
Y = (2.45, 1.80, 1.15)


def one(c, x0, title, order, nodes):
    head(c, x0, H - 0.14, title, pos="right")
    tip = x0 + 1.18
    at = tree(c, [(tip, y) for y in Y], [(x0 + a, p, q) for a, p, q in nodes], stem=0.33)
    for y, k in zip(Y, order, strict=True):
        icon, s = {"vertebrates": (fishlet, 0.36), "lancelets": (slip, 0.38), "tunicates": (baglet, 0.34)}[k]
        icon(c, tip + 0.24, y, s)
        say(c, tip + 0.48, y, k, pos="right")
    return at


@figure("a1-13-two-trees", size=(W, H), aspect="equal",
        alt="Two trees on their sides, each with three tips: vertebrates, lancelets and tunicates. Left, the old answer: tunicates branch off first, "
            "and lancelets and vertebrates share the last fork. Right, the answer of many genes: lancelets branch off first, and tunicates and "
            "vertebrates share the last fork. In both trees a mark at the root shows that rod, cord, slits and tail were there in the shared ancestor. "
            "In the right tree a filled mark for muscle blocks stands at the root and an open mark on the branch of the tunicates shows their loss. In "
            "the left tree the filled mark stands on the branch that lancelets and vertebrates share.")
def trees(c):
    c.view(0, W, 0, H)
    x = 0.04
    at = one(c, x, "the old answer", ("vertebrates", "lancelets", "tunicates"), [(0.80, ("t", 0), ("t", 1)), (0.34, ("n", 0), ("t", 2))])
    old(c, at[-1][0] - 0.24, at[-1][1])
    gain(c, x + 0.57, at[0][1])
    x = 2.78
    at = one(c, x, "the answer of many genes", ("vertebrates", "tunicates", "lancelets"), [(0.80, ("t", 0), ("t", 1)), (0.34, ("n", 0), ("t", 2))])
    old(c, at[-1][0] - 0.24, at[-1][1])
    gain(c, at[-1][0] - 0.09, at[-1][1])
    loss(c, x + 1.0, Y[1])
    y = 0.62
    old(c, 0.12, y)
    say(c, 0.26, y, "rod, hollow cord, slits and tail", pos="right")
    gain(c, 0.12, 0.38)
    say(c, 0.26, 0.38, "blocks of muscle: gain", pos="right")
    loss(c, 2.86, 0.38)
    say(c, 3.00, 0.38, "blocks of muscle: loss", pos="right")
