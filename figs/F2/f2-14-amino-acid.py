"""F2, Chapter 14, fig:amino-acid. One amino acid at three pH values: the charge follows the acidity."""

from _f2_14 import CODE, w  # noqa: F401
from bhb.figlib import figure

FORMS = [
    (1.4, "acidic", r"\mathrm{COOH}", r"\mathrm{NH_3^+}", "+1"),
    (4.2, "cell pH", r"\mathrm{COO^-}", r"\mathrm{NH_3^+}", "0"),
    (7.0, "basic", r"\mathrm{COO^-}", r"\mathrm{NH_2}", "-1"),
]


@figure("f2-14-amino-acid", size=(w(0.8), 2.8), aspect="auto",
        alt="An amino acid drawn three ways across a pH scale. On the acidic left, the molecule has a neutral COOH"
            " group and a positively charged NH3 plus group. In the middle, at the pH of a cell, it is a zwitterion"
            " with a negative COO minus group and a positive NH3 plus group, giving no net charge. On the basic right,"
            " it has a negative COO minus group and a neutral NH2 group. Arrows show that raising the pH removes"
            " protons, moving the molecule from left to right.")
def amino_acid(c):
    y = 1.9
    for x, name, acidg, baseg, net in FORMS:
        # central carbon
        c.circle((x, y), 0.16, color="ink", width=0.8, fill="light")
        c.text((x, y), "C", pos="center", size="scriptsize", color="ink")
        # acid group to the left, base group to the right
        c.path([(x - 0.16, y), (x - 0.5, y)], color="ink", width=0.7)
        c.label((x - 0.55, y), acidg, pos="left", size="scriptsize", color="accent")
        c.path([(x + 0.16, y), (x + 0.5, y)], color="ink", width=0.7)
        c.label((x + 0.55, y), baseg, pos="right", size="scriptsize", color="muted")
        c.text((x, y - 0.5), name, pos="center", size="footnotesize", color="ink")
        c.label((x, y - 0.85), r"\text{net } " + net, pos="center", size="footnotesize", color="mutedtext")
    # the pH arrow across the foot
    c.arrow((0.6, 0.5), (7.6, 0.5), color="ink", width=0.9)
    c.label((7.6, 0.5), r"\mathrm{pH}", pos="right", size="footnotesize", color="ink")
    c.text((4.0, 0.72), "raising the pH removes protons", pos="center", size="footnotesize", color="mutedtext")
