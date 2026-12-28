"""F3, Chapter 2, fig:f3-02-count-atoms. The five carbons of 2-methylbutane and the hydrogen atoms that each one
hides."""

import math

import numpy as np
from _f3_kit import CODE, Mol, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-02-count-atoms",
    size=(4.49, 2.0),
    alt="A skeletal formula of 2-methylbutane: a central carbon with three branches, numbered. The branches"
    " run to a carbon on the lower left, a carbon straight up, and a carbon on the lower right that leads"
    " to a fourth carbon. The five carbons are numbered 1 to 5. Beside each carbon is its count of hidden"
    " hydrogens: 3 H, 1 H, 3 H, 2 H, 3 H. Below: 5 C, and 3 plus 1 plus 3 plus 2 plus 3 equals 12 H, then"
    " the molecular formula C5 H12.")
def count_atoms(c):
    inch(c)
    m = Mol(c, (0, 0), "C2 0,0; C1 C2 -150; C3 C2 90; C4 C2 -30; C5 C4 30", b=0.62, width=1.4)
    for k, n, a, b in ((1, 3, 90, -90), (2, 1, 150, 30), (3, 3, 180, 0), (4, 2, -90, 90), (5, 3, 0, 90)):
        p = m[f"C{k}"]
        c.point(p, r=2.2)
        m.number(f"C{k}", str(k), a, r=0.15)
        d = np.array([math.cos(math.radians(b)), math.sin(math.radians(b))])
        c.label(
            p + (0.2 if b % 180 else 0.09) * d,
            rf"\mathrm{{{n}\,H}}",
            pos="center" if b % 180 else "right",
            color="accent",
        )
    lines(c, (0.25, -0.62), r"5 C  and  $3 + 1 + 3 + 2 + 3 = 12$ H|$\mathrm{C_5H_{12}}$", pos="below", gap=0)
