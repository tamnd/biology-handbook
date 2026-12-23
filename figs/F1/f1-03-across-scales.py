"""F1, Chapter 3, fig:across-scales. One method carries from a jar of rice to the whole Earth, but the honest range
grows as the thing grows and the count grows more indirect.
"""

from _f1_03 import CODE, w  # noqa: F401
from bhb.figlib import figure


def _jar(c, x, y, s):
    c.rounded_rect(x - 0.3 * s, y - 0.4 * s, x + 0.3 * s, y + 0.4 * s, r=0.05 * s, color="ink")
    for dy in (-0.2, 0.0, 0.2):
        c.segment((x - 0.25 * s, y + dy * s), (x + 0.25 * s, y + dy * s), color="muted", width=0.4)


def _tree(c, x, y, s):
    c.segment((x, y - 0.4 * s), (x, y), color="ink", width=1.0)
    c.circle((x, y + 0.25 * s), 0.35 * s, color="ink", fill="light")


def _forest(c, x, y, s):
    for dx in (-0.4, 0.0, 0.4):
        c.segment((x + dx * s, y - 0.4 * s), (x + dx * s, y), color="ink", width=0.8)
        c.circle((x + dx * s, y + 0.2 * s), 0.25 * s, color="ink", fill="light")


def _earth(c, x, y, s):
    c.circle((x, y), 0.6 * s, color="ink", fill="light")
    c.arc((x, y), 0.6 * s, 20, 160, color="muted", width=0.5)


@figure("f1-03-across-scales", size=(w(0.95), 2.9), aspect="auto",
        alt="Four things in a row, growing left to right: a jar of rice, a single tree, a forest, and the whole Earth."
            " Under each is written how an estimate of its count can be checked: the jar by counting it all, the tree"
            " by a second estimate, the forest by one estimate and a survey, and the Earth only by estimate, good to a"
            " factor of two. A wedge below the row widens from left to right to show the honest range growing as the"
            " thing grows.")
def across_scales(c):
    xs = [0.0, 3.3, 6.6, 9.9]
    icons = [_jar, _tree, _forest, _earth]
    scales = [0.8, 1.0, 1.1, 1.3]
    names = ["a jar of rice", "one tree", "a forest", "the Earth"]
    checks = ["count it all", "a second estimate", "estimate and survey", "estimate, a factor of two"]
    for x, icon, s, name, chk in zip(xs, icons, scales, names, checks):
        icon(c, x, 1.7, s)
        c.text((x, 0.6), name, pos="center", size="footnotesize")
        c.text((x, 0.25), chk, pos="center", size="footnotesize", color="muted")
    # the wedge of the widening range, thin on the left and tall on the right
    c.region([(-0.4, -0.3), (10.3, -0.1), (10.3, -1.1), (-0.4, -0.5)], color="accent")
    c.text((-0.4, -0.7), "range widens", pos="left", size="footnotesize", color="accent")
    c.arrow((0.3, -0.5), (9.9, -0.8), color="muted", width=0.6)
