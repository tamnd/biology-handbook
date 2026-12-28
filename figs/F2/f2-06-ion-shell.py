"""F2, Chapter 6, fig:ion-shell. The shell of water around each kind of ion: oxygen ends inward around a positive
sodium ion (left), hydrogen ends inward around a negative chloride ion (right)."""

from _f2_06 import CODE, ion_ball, shell, w
from _f2_kit import lines
from bhb.figlib import figure


@figure("f2-06-ion-shell", size=(w(0.85), 2.4),
        alt="Two ions side by side, each ringed by water molecules. On the left, a small positive sodium ion with"
            " about six water molecules around it, each turned so its negative oxygen end points in toward the ion and"
            " its hydrogen atoms point out. On the right, a larger negative chloride ion with water molecules around"
            " it, each turned so its positive hydrogen atoms point in toward the ion and its oxygen points out. Labels"
            " mark oxygen in toward the positive ion and hydrogen in toward the negative ion.")
def ion_shell(c):
    # in inches; the radii of the two ions are 0.10 and 0.18 nm
    for x, name, sign, r, n, far, words in (
            (0, r"\mathrm{Na}^{+}", "+", 0.135, 6, 0.4, r"oxygen in, toward\\the positive ion"),
            (2.4, r"\mathrm{Cl}^{-}", "-", 0.24, 7, 0.58, r"hydrogen in, toward\\the negative ion")):
        ion_ball(c, (x, 0), r, sign)
        shell(c, (x, 0), sign, n=n, far=far, r=0.095, start=30 if n == 6 else 90)
        c.label((x, 0.74), name, pos="above")
        lines(c, (x, -0.74), words, pos="below")
