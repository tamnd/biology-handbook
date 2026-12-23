"""F1, Chapter 3, fig:factor-tree. The unknown at the root branches into the factors that multiply to give it, for the
leaves on a tree and, smaller, for the piano tuners.
"""

from _f1_03 import CODE, w  # noqa: F401
from bhb.figlib import figure


def _tree(c, x0, y0, root, factors, color):
    c.rounded_rect(x0 - 0.1, y0 - 0.45, x0 + 2.2, y0 + 0.45, r=0.08, color=color)
    c.text((x0 + 1.05, y0), root, pos="center", size="small", color=color)
    n = len(factors)
    ys = [y0 + 1.6 - i * (3.2 / (n - 1)) for i in range(n)]
    for y, fac in zip(ys, factors):
        c.segment((x0 + 2.2, y0), (x0 + 3.4, y), color="muted", width=0.6)
        c.rounded_rect(x0 + 3.4, y - 0.32, x0 + 6.6, y + 0.32, r=0.06, color="ink")
        c.text((x0 + 5.0, y), fac, pos="center", size="footnotesize", color="ink")


@figure("f1-03-factor-tree", size=(w(0.85), 3.4), aspect="auto",
        alt="A diagram shaped like a tree lying on its side. At the left root is the unknown, the leaves on a tree. It"
            " branches to the right into four factors written as ratios: leaves per twig, twigs per branch, branches"
            " per limb, and limbs per tree. A line under the four shows them multiplied together to give the root."
            " Beside it, smaller, the piano example branches the same way: people, into households, into pianos, into"
            " tuners.")
def factor_tree(c):
    _tree(c, 0.0, 5.0, "leaves on a tree",
          ["leaves per twig", "twigs per branch", "branches per limb", "limbs per tree"], "accent")
    c.text((3.3, 2.9), "multiply the four factors", pos="center", size="footnotesize", color="muted")
    # the piano example, smaller, below
    c.text((0.0, 2.1), "the same shape for the piano tuners:", pos="right", size="footnotesize", color="muted")
    c.text((0.3, 1.3), "people $\\to$ homes $\\to$ pianos $\\to$ tuners", pos="right", size="small", color="ink")
