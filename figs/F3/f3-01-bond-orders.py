"""F3, Chapter 1, fig:bond-orders. The single, double and triple carbon-carbon bond, with length and strength.

Lengths and bond energies from the open text of McMurry (mcmurry2023): single 154 pm and 346 kJ/mol, double 134 pm
and 611 kJ/mol, triple 120 pm and 837 kJ/mol. As the order rises the bond grows shorter and stronger.
"""

from _f3_01 import CODE, double_bond, triple_bond, w  # noqa: F401
from bhb.figlib import figure

COLS = [
    ("single", 1, "154", "346"),
    ("double", 2, "134", "611"),
    ("triple", 3, "120", "837"),
]


@figure("f3-01-bond-orders", size=(w(1), 2.5),
        alt="Three columns, each a pair of carbon atoms joined by a bond. On the left a single bond, one line, with"
            " length 154 picometres and strength 346 kilojoules per mole. In the middle a double bond, two lines,"
            " 134 picometres and 611 kilojoules per mole. On the right a triple bond, three lines, 120 picometres"
            " and 837 kilojoules per mole. A note says that as the bond order rises it grows shorter and stronger.")
def bond_orders(c):
    xs = [-2.7, 0.0, 2.7]
    half = 0.55
    for x, (name, order, length, energy) in zip(xs, COLS, strict=True):
        p, q = (x - half, 0.9), (x + half, 0.9)
        if order == 1:
            c.segment(p, q, width=1.3)
        elif order == 2:
            double_bond(c, p, q, gap=0.13, shrink=0.0, width=1.3)
        else:
            triple_bond(c, p, q, gap=0.15, shrink=0.0, width=1.3)
        c.text(p, "C", pos="left", size="footnotesize")
        c.text(q, "C", pos="right", size="footnotesize")
        c.text((x, 0.15), name, pos="center", size="footnotesize")
        c.text((x, -0.3), f"{length} pm", pos="center", size="footnotesize")
        c.text((x, -0.75), f"{energy} kJ/mol", pos="center", size="footnotesize")
    c.text((0.0, 1.75), "shorter and stronger as the order rises", pos="center", size="footnotesize")
    c.arrow((-2.2, 1.5), (2.2, 1.5), width=0.9)
