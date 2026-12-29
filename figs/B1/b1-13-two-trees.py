"""B1, Chapter 13, fig:b1-13-two-trees (section 5). The tree of four made-up hosts beside the tree of their bacteria."""

from _b1_13 import head, w
from bhb.figlib import figure

W, H = w(1), 2.2
VX, VY = 2.55, 1.72
YS = (1.38, 1.00, 0.62, 0.24)


def ladder(c, side, ys, color, form):
    """A tree with its tips at the heights ys. form is a nested pair of indices; side is -1 for a tree that opens to the right."""
    tip = 0.88 if side < 0 else VX - 0.88
    depth = 0.24

    def draw(f):
        if isinstance(f, int):
            return ys[f], 0
        (y1, d1), (y2, d2) = draw(f[0]), draw(f[1])
        d = max(d1, d2) + 1
        x = tip + side * depth * d
        for y, e in ((y1, d1), (y2, d2)):
            c.path([(tip + side * depth * e, y), (x, y)], color=color, width=1.8)
        c.path([(x, y1), (x, y2)], color=color, width=1.8)
        return (y1 + y2) / 2, d

    y, d = draw(form)
    c.path([(tip + side * depth * d, y), (tip + side * (depth * d + 0.10), y)], color=color, width=1.8)


def pair(c, order, form):
    c.view(0, VX, 0, VY)
    head(c, 0.50, VY - 0.10, "hosts")
    head(c, VX - 0.50, VY - 0.10, "bacteria")
    ladder(c, -1, YS, "ink", (((0, 1), 2), 3))
    ladder(c, 1, YS, "accent", form)
    for k, n in enumerate("ABCD"):
        c.text((0.98, YS[k]), n)
        j = order.index(n.lower())
        c.segment((1.09, YS[k]), (VX - 1.09, YS[j]), color="ink", width=1.0, dash="dotted")
    for j, n in enumerate(order):
        c.text((VX - 0.98, YS[j]), n)


@figure("b1-13-two-trees", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two pairs of family trees that face each other. Left pair: hosts A, B, C, D and bacteria a, b, c, d have the same form, and four straight lines join "
            "them. Right pair: the bacteria stand in the order c, a, d, b, their tree has another form, and the lines cross.")
def trees(a, b):
    pair(a, "abcd", (((0, 1), 2), 3))
    a.caption = "from mother to young"
    pair(b, "cadb", ((0, 1), (2, 3)))
    b.caption = "taken from outside"
