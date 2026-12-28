"""F1, Chapter 3, fig:leaves-strip. Six panels building the estimate of the leaves on a tree, from one twig up to the
whole tree, then the product and the answer with its range.
"""

from _f1_03 import CODE, w  # noqa: F401
from _f1_shapes import leaf, turn  # noqa: F401
from bhb.figlib import figure


def stem(c, x, y, ang, length, n, side, tips=None, width=1.0, first=0.2):
    """A stem from (x, y) along ang, with n side shoots of the length side; tips draws something on each shoot."""
    (x1, y1), = turn(x, y, ang, [(length, 0)])
    c.segment((x, y), (x1, y1), width=width)
    for i in range(n):
        t = first + (1 - first) * i / (n - 1)
        (u, v), = turn(x, y, ang, [(length * t, 0)])
        a = ang + (0 if i == n - 1 else 48 * (-1) ** i)
        if tips:
            tips(u, v, a, side * (1.15 - 0.4 * t))
        else:
            (u1, v1), = turn(u, v, a, [(side * (1.15 - 0.4 * t), 0)])
            c.segment((u, v), (u1, v1), color="muted", width=0.7)


def twig(c, x, y):
    stem(c, x - 0.5, y - 0.12, 12, 0.85, 13, 0.2, tips=lambda u, v, a, s: leaf(c, u, v, a, s), width=1.0)


def branch(c, x, y):
    stem(c, x - 0.55, y - 0.15, 14, 0.9, 13, 0.24, width=1.4)


def limb(c, x, y):
    stem(c, x - 0.55, y - 0.2, 18, 0.9, 7, 0.36, width=2.0,
         tips=lambda u, v, a, s: stem(c, u, v, a, s, 5, 0.1, width=0.8))


def whole(c, x, y):
    c.segment((x, y - 0.5), (x, y - 0.14), width=2.6)
    for a in (24, 52, 78, 102, 128, 156):
        stem(c, x, y - 0.18 + 0.08 * (a in (78, 102)), a, 0.46, 6, 0.13, width=1.3)


@figure("f1-03-leaves-strip", size=(w(1.0), 3.1), aspect="equal",
        alt="Six panels in two rows, each row read from left to right, building the estimate of the leaves on a"
            " tree. Panel one: a single twig carrying about 40 leaves. Panel two: a small branch carrying about"
            " 20 twigs. Panel three: a limb carrying about 20 branches. Panel four: the whole tree carrying"
            " about 6 limbs. Panel five: the four numbers multiplied, 40 times 20 times 20 times 6. Panel six:"
            " the answer, about 100000 leaves, with a range from about 6000 to about 1500000.")
def leaves_strip(c):
    # the unit of the canvas is one inch
    xs, ys = (0.85, 2.6, 4.35), (1.6, 0.0)
    names = ["(a)~one twig", "(b)~one branch", "(c)~one limb", "(d)~the tree", "(e)~multiply", "(f)~the leaves"]
    counts = ["$40$ leaves", "$20$ twigs", "$20$ branches", "$6$ limbs"]
    places = [(x, y) for y in ys for x in xs]
    for draw, words, (x, y) in zip((twig, branch, limb, whole), counts, places):
        draw(c, x, y)
        c.text((x, y + 0.6), "\\strut " + words, size="footnotesize", color="accent")
    for words, (x, y) in zip(names, places):
        c.text((x, y - 0.65), "\\strut " + words, size="footnotesize")
    x, y = places[4]
    c.text((x, y + 0.02), "$40\\times20\\times20\\times6$", size="small")
    x, y = places[5]
    c.text((x, y + 0.15), "$\\approx 10^{5}$", size="large", color="accent")
    c.text((x, y - 0.17), "$6\\times10^{3}$ to $1.5\\times10^{6}$", size="footnotesize", color="mutedtext")
