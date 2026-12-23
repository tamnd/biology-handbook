"""F2, Chapter 3, fig:bond-spectrum. Bonds lie on a line, from even sharing through polar to fully ionic."""

from _f2_03 import CODE, ion_ball, w  # noqa: F401
from bhb.figlib import figure, tint


def mini_even(c, x, y):
    c.text((x - 0.42, y), "H", pos="center", size="footnotesize")
    c.text((x + 0.42, y), "H", pos="center", size="footnotesize")
    c.point((x - 0.05, y), r=1.3)
    c.point((x + 0.05, y), r=1.3)


def mini_polar(c, x, y):
    c.circle((x - 0.18, y), 0.22, color="muted", width=0.4, fill=tint("ink", 0.82))
    c.text((x - 0.42, y), "O", pos="center", size="footnotesize")
    c.text((x + 0.5, y), "H", pos="center", size="footnotesize")
    c.point((x - 0.2, y), r=1.3)
    c.point((x - 0.1, y), r=1.3)
    c.label((x - 0.42, y + 0.32), r"\delta^{-}", pos="above", size="footnotesize")
    c.label((x + 0.5, y + 0.32), r"\delta^{+}", pos="above", size="footnotesize")


def mini_ionic(c, x, y):
    ion_ball(c, (x - 0.32, y), 0.16, r"\mathrm{Na}^{+}", color="ink")
    ion_ball(c, (x + 0.38, y), 0.22, r"\mathrm{Cl}^{-}", color="ink")


@figure("f2-03-bond-spectrum", size=(w(1), 2.5), aspect="auto",
        alt="A horizontal line with three marked points. At the left end, pure covalent, with a picture of H to H and"
            " the shared pair dead centre. In the middle, polar covalent, with a picture of O to H and the pair pulled"
            " towards the oxygen, marked delta-minus and delta-plus. At the right end, ionic, with a picture of a"
            " sodium plus ion and a separate chlorine minus ion, the pair fully taken. An arrow along the line is"
            " labelled the difference in pull between the two atoms grows.")
def bond_spectrum(c):
    y = 0.75
    c.path([(0.0, y), (7.4, y)], color="muted", width=0.8)
    for x in (0.9, 3.7, 6.6):
        c.tick((x, y), (0, 1), length=4.0)
    mini_even(c, 0.9, y + 0.6)
    mini_polar(c, 3.7, y + 0.6)
    mini_ionic(c, 6.6, y + 0.6)
    c.text((0.9, y - 0.3), "pure covalent", pos="center", size="footnotesize", color="mutedtext")
    c.text((3.7, y - 0.3), "polar covalent", pos="center", size="footnotesize", color="mutedtext")
    c.text((6.6, y - 0.3), "ionic", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((0.4, y - 0.75), (7.0, y - 0.75), color="accent", width=0.9)
    c.text((3.7, y - 1.05), "the difference in pull between the two atoms grows", pos="center",
           size="footnotesize", color="accent")
