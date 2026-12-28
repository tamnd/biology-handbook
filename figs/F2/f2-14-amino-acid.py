"""F2, Chapter 14, fig:amino-acid. One amino acid at three pH values: the charge follows the acidity."""

from _f2_14 import CODE, acid_colour, w
from _f2_kit import lines
from bhb.figlib import figure

PITCH = 1.44
FORMS = [("acidic", r"\mathrm{H_3N^+}", r"\mathrm{COOH}", "+1"),
         (r"pH of a cell:\\zwitterion", r"\mathrm{H_3N^+}", r"\mathrm{COO^-}", "0"),
         ("basic", r"\mathrm{H_2N}", r"\mathrm{COO^-}", "-1")]


@figure("f2-14-amino-acid", size=(w(0.8), 2.5),
        alt="An amino acid drawn three ways across a pH scale. On the acidic left, the molecule has a neutral COOH"
            " group and a positively charged NH3 plus group. In the middle, at the pH of a cell, it is a zwitterion"
            " with a negative COO minus group and a positive NH3 plus group, giving no net charge. On the basic right,"
            " it has a negative COO minus group and a neutral NH2 group. Arrows show that raising the pH removes"
            " protons, moving the molecule from left to right.")
def amino_acid(c):
    for i, (name, base, acid, net) in enumerate(FORMS):
        x = i * PITCH
        c.rounded_rect(x - 0.67, -0.52, x + 0.67, 0.48, 0.07, fill=acid_colour((5, 7, 9)[i]), color="muted", width=0.8)
        lines(c, (x, 0.52), name, pos="above", gap=0)
        c.segment((x - 0.2, 0), (x - 0.1, 0), width=1.0)
        c.segment((x + 0.1, 0), (x + 0.2, 0), width=1.0)
        c.segment((x, 0.09), (x, 0.19), width=1.0)
        c.segment((x, -0.09), (x, -0.19), width=1.0)
        c.text((x, 0), "C")
        c.text((x, 0.28), "H")
        c.text((x, -0.28), "R")
        c.label((x - 0.2, 0), base, pos="left", color="accent" if "+" in base else "ink")
        c.label((x + 0.2, 0), acid, pos="right", color="accent" if "-" in acid else "ink")
        c.label((x, -0.56), rf"\text{{net charge }}{net.replace("+", "{+}").replace("-", "{-}")}", pos="below")
    for i in (0, 1):
        x = (i + 0.5) * PITCH
        c.path([(x - 0.32, -0.8), (x + 0.32, -0.8)], color="accent", width=1.4, arrow="->")
        c.label((x, -0.83), r"{-}\mathrm{H^+}", pos="below", color="accent")
    c.arrow((-0.67, -1.12), (2 * PITCH + 0.67, -1.12), width=1.2)
    c.text((PITCH, -1.15), "raising the pH removes protons", pos="below")
