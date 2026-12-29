"""M2, Chapter 4, fig:m2-04-summary. The chapter in four pictures, and the account of ATP below them."""

import numpy as np
from _m2_04 import bond, card, chain, coin, down, inch, oxygen, phos, square, swap
from bhb.figlib import figure

W, S, S2 = 1.27, 0.168, np.array([0.175, 0.0])


def ends(c, ps, names):
    for n in names:
        bond(c, ps[n], ps[n] - (0, 0.17))
        phos(c, ps[n] - (0, 0.17))


def halves(c, x, y, left, right, p=(), o=()):
    """Two chains of three side by side."""
    ps = chain(c, (x - 2.5 * S - 0.03, y), left, S) | chain(c, (x + 0.5 * S + 0.03, y), right, S)
    ends(c, ps, p)
    for n in o:
        oxygen(c, ps[n], ps[n] + (0, 0.2))


@figure("m2-04-summary", size=(5.29, 2.85), alt="Four cards, Pay, Cut, Earn and Hand over, and below them a line for"
        " the account of ATP: minus two, minus two, minus two, plus two.")
def draw(c):
    inch(c)
    for k, name in enumerate(("Pay", "Cut", "Earn", "Hand over")):
        x = k * W
        card(c, x - W / 2 + 0.03, -1.48, x + W / 2 - 0.03, 0.33)
        c.text((x, 0.21), name, pos="center", size="small")
        y0, y1, up, low = -0.50, -0.84, -0.16, -1.14
        down(c, x, y0, y1, full=k in (0, 3))
        if k == 0:
            chain(c, (x - 2.5 * S, up), (1, 2, 3, 4, 5, 6), S)
            ends(c, chain(c, (x - 2.5 * S, low), (1, 2, 3, 4, 5, 6), S), (1, 6))
            swap(c, x, y0, y1, lambda c, p: (coin(c, p, 3, word=None), coin(c, p + S2, 3, word=None)),
                 lambda c, p: (coin(c, p, 2, word=None), coin(c, p + S2, 2, word=None)))
        elif k == 1:
            ends(c, chain(c, (x - 2.5 * S, up), (1, 2, 3, 4, 5, 6), S), (1, 6))
            halves(c, x, low, (3, 2, 1), (4, 5, 6), (1, 6), (3, 4))
        elif k == 2:
            halves(c, x, up, (3, 2, 1), (4, 5, 6), (1, 6))
            halves(c, x, low, (3, 2, 1), (4, 5, 6), (3, 1, 4, 6))
            swap(c, x, y0, y1, lambda c, p: (square(c, p, False, word=None), square(c, p + S2, False, word=None)),
                 lambda c, p: (square(c, p, True, word=None), square(c, p + S2, True, word=None)))
            for u in (0.24, 0.42):
                phos(c, (x - u, y0 - 0.10))
            c.spline([(x - 0.16, y0 - 0.11), (x - 0.08, y0 - 0.15), (x - 0.06, y1 + 0.09)], color="muted", width=0.8)
        else:
            halves(c, x, up, (3, 2, 1), (4, 5, 6), (3, 1, 4, 6))
            halves(c, x, low, (3, 2, 1), (4, 5, 6), (), (3, 2, 4, 5))
            for side in (1, -1):
                swap(c, x, y0, y1, lambda c, p, d=side * S2: (coin(c, p, 2, word=None), coin(c, p + d, 2, word=None)),
                     lambda c, p, d=side * S2: (coin(c, p, 3, word=None), coin(c, p + d, 3, word=None)), side=side)
    zero, unit = -1.88, 0.11
    c.path([(-W / 2, zero), (3.5 * W, zero)], color="muted", width=0.7, dash="dashed")
    c.label((-W / 2 - 0.03, zero), "0", pos="left", gap=0)
    y = [zero + unit * v for v in (0, -2, -2, -2, 2)]
    pts = [(-W / 2, zero), (-0.05, zero)]
    for k in range(4):
        pts += [(k * W - 0.05, y[k + 1]), ((k + 1) * W - 0.05 if k < 3 else 3.5 * W, y[k + 1])]
    c.path(pts, color="energy", width=1.7)
    for k, word in enumerate(("-2", "-2", "-2", "+2")):
        c.label((k * W + 0.28, y[k + 1] + 0.02), word, pos="above", gap=0.01)
