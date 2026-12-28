"""F1, Chapter 3, fig:across-scales. One method carries from a jar of rice to the whole Earth, but the honest range
grows as the thing grows and the count grows more indirect.
"""

from _f1_03 import CODE, w  # noqa: F401
from _f1_shapes import earth, tree  # noqa: F401
from bhb.figlib import figure


def jar(c, x, y):
    """A glass jar of rice that stands at (x, y)."""
    c.rounded_rect(x - 0.13, y, x + 0.13, y + 0.32, 0.04, fill="white", width=1.0)
    c.segment((x - 0.14, y + 0.35), (x + 0.14, y + 0.35), width=1.8)
    for i in range(5):
        for j in range(4):
            u = x - 0.085 + 0.055 * j + 0.012 * (i % 2)
            v = y + 0.035 + 0.045 * i
            c.segment((u, v), (u + 0.022, v + 0.012 * (-1) ** (i + j)), color="ink", width=0.7)


def forest(c, x, y):
    for dx, h in ((-0.36, 0.55), (-0.12, 0.68), (0.13, 0.6), (0.37, 0.66)):
        tree(c, x + dx, y, h)


@figure("f1-03-across-scales", size=(w(0.95), 2.5), aspect="equal",
        alt="Four things in a row, growing left to right: a jar of rice, a single tree, a forest, and the whole Earth."
            " Under each is written how an estimate of its count can be checked: the jar by counting it all, the tree"
            " by a second estimate, the forest by one estimate and a survey, and the Earth only by estimate, good to a"
            " factor of two. A wedge below the row widens from left to right to show the honest range growing as the"
            " thing grows.")
def across_scales(c):
    # the unit of the canvas is one inch
    xs = [0.55, 1.8, 3.1, 4.45]
    names = ["a jar of rice", "one tree", "a forest", "the Earth"]
    checks = [("count it all", ""), ("a second", "estimate"), ("one estimate", "and a survey"),
              ("estimate only, to", "a factor of two")]
    jar(c, xs[0], 0.0)
    tree(c, xs[1], 0.0, 0.62)
    forest(c, xs[2], 0.0)
    earth(c, xs[3], 0.47)
    for x, name, (one, two) in zip(xs, names, checks):
        c.text((x, -0.17), "\\strut " + name, size="footnotesize")
        c.text((x, -0.35), "\\strut " + one, size="footnotesize", color="mutedtext")
        if two:
            c.text((x, -0.52), "\\strut " + two, size="footnotesize", color="mutedtext")
    # the wedge of the honest range, thin on the left and tall on the right
    c.region([(0.0, -0.78), (4.95, -0.78), (4.95, -1.16), (0.0, -0.84)], color="accent")
    c.text((0.0, -1.02), "\\strut the honest range widens", pos="right", size="footnotesize", color="accent", gap=0)
