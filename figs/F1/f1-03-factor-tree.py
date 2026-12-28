"""F1, Chapter 3, fig:factor-tree. The unknown at the root branches into the factors that multiply to give it, for the
leaves on a tree and, smaller, for the piano tuners.
"""

from _f1_03 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-03-factor-tree", size=(w(0.85), 2.8), aspect="equal",
        alt="A diagram shaped like a tree lying on its side. At the left root is the unknown, the leaves on a tree. It"
            " branches to the right into four factors written as ratios: leaves per twig, twigs per branch, branches"
            " per limb, and limbs per tree. A line under the four shows them multiplied together to give the root."
            " Beside it, smaller, the piano example branches the same way: people, into households, into pianos, into"
            " tuners.")
def factor_tree(c):
    # the unit of the canvas is one inch
    c.rounded_rect(0.0, 1.2, 1.45, 1.55, r=0.05, color="accent", width=1.0)
    c.text((0.725, 1.375), "leaves on a tree", size="footnotesize", color="accent")
    factors = ["leaves per twig", "twigs per branch", "branches per limb", "limbs per tree"]
    for i, words in enumerate(factors):
        y = 2.1 - i * 0.48
        c.segment((1.45, 1.375), (2.3, y), color="muted", width=0.7)
        c.rounded_rect(2.3, y - 0.16, 4.1, y + 0.16, r=0.05, width=1.0)
        c.text((3.2, y), words, size="footnotesize")
    c.segment((2.3, 0.4), (4.1, 0.4), color="muted", width=0.7)
    c.text((3.2, 0.26), "\\strut multiply the four factors", size="footnotesize", color="mutedtext")
    # the piano example, in one line, below
    c.text((0.0, -0.12), "\\strut the same way for the piano tuners:", pos="right", size="footnotesize",
           color="mutedtext", gap=0)
    c.text((0.0, -0.32), "\\strut people $\\to$ homes $\\to$ pianos $\\to$ tuners", pos="right",
           size="footnotesize", gap=0)
