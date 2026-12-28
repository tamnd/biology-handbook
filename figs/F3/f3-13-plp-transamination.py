"""F3, Chapter 13, fig:f3-13-plp-transamination. Vitamin B6 takes an amino group from one acid and hands it to
another."""

import numpy as np
from _f3_13 import pyridoxal
from _f3_kit import CODE, Mol, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-13-plp-transamination",
    size=(5.29, 3.6),
    alt="A cycle in two halves. In the middle, at the top, the flat ring of pyridoxal phosphate, marked PLP,"
    " with its nitrogen and its aldehyde; under it the same ring with the amino group, marked PMP. A black"
    " arrow runs down at the left from PLP to PMP, and one runs up at the right from PMP to PLP. On the"
    " left, an amino acid, drawn as a carbon carrying an N H 3 plus group and a carboxylate, comes in, and"
    " it leaves as a keto acid carrying a carbonyl in place of the amino group; a note reads an imine"
    " forms, the ring pulls electrons. On the right, a second keto acid comes in and leaves as a second"
    " amino acid; a note reads the group goes on, the ring returns. A caption reads P M P is vitamin B6"
    " while it holds the group: the amino group rides on the ring from one acid to the other.")
def plp_transamination(c):
    inch(c)
    top, low = 0.85, -0.85
    pyridoxal(c, (2.6, top), b=0.25)
    c.text((3.2, top - 0.2), "PLP", pos="center", color="accent")
    pyridoxal(c, (2.6, low - 0.05), b=0.25, amine=True)
    c.text((3.2, low - 0.25), "PMP", pos="center", color="accent")
    b = 0.32

    def acid(x, y, r, keto=False):
        if keto:
            return Mol(c, (x, y), f"C1:C 0,0; O1:O C1 90 =; R1:{r} C1 210; C2:COO- C1 330", b=b, width=1.2)
        return Mol(
            c,
            (x, y),
            f"C1:CH 0,0; N1:NH3+ C1 90; R1:{r} C1 210; C2:COO- C1 330",
            b=b,
            width=1.2,
            hi="N1 C1-N1",
            side={"C1": "below"},
        )

    acid(0.42, top, "R")
    c.text((0.45, top - 0.42), "amino acid", pos="center")
    acid(0.42, low, "R", keto=True)
    c.text((0.45, low - 0.42), "keto acid", pos="center")
    acid(4.62, low, "R'", keto=True)
    c.text((4.65, low - 0.42), "second keto acid", pos="center")
    acid(4.62, top, "R'")
    c.text((4.65, top - 0.42), "second amino acid", pos="center")
    for s in (-1, 1):
        x = 2.6 + 1.15 * s
        y0, y1 = (0.6, -0.62) if s < 0 else (-0.62, 0.6)
        c.spline([(x - 0.12 * s, y0), (x, y0 * 0.55), (x, y1 * 0.55), (x - 0.12 * s, y1)], width=1.4, arrow="->")
        far = 2.6 + 1.62 * s
        c.spline(
            [(far, y0 * 0.95), (x + 0.12 * s, y0 * 0.55), (x + 0.03 * s, 0.05 * np.sign(y0))], color="accent", width=1.2
        )
        c.spline(
            [(x + 0.03 * s, 0.05 * np.sign(y0)), (x + 0.12 * s, y1 * 0.55), (far, y1 * 0.95)],
            color="accent",
            width=1.2,
            arrow="->",
        )
    lines(c, (0.68, 0.0), "an imine forms,|the ring pulls electrons", pos="center", color="muted")
    lines(c, (4.6, 0.0), "the group goes on,|the ring returns", pos="center", color="muted")
    lines(
        c,
        (2.6, -1.72),
        "PMP is vitamin B6 while it holds the group: the amino group rides|on the ring from one acid to the other",
        pos="below",
        gap=0,
        color="muted",
    )
