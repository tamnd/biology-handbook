"""F2, Chapter 3, fig:bond-spectrum. Bonds lie on a line, from even sharing through polar to fully ionic."""

from _f2_03 import even_bond, ion_ball, polar_bond, w
from bhb.figlib import figure


@figure("f2-03-bond-spectrum", size=(w(1), 2.0),
        alt="A horizontal line with three marked points. At the left end, pure covalent, with a picture of H to H and"
            " the shared pair dead centre. In the middle, polar covalent, with a picture of O to H and the pair pulled"
            " towards the oxygen, marked delta-minus and delta-plus. At the right end, ionic, with a picture of a"
            " sodium plus ion and a separate chlorine minus ion, the pair fully taken. An arrow along the line is"
            " labelled the difference in pull between the two atoms grows.")
def bond_spectrum(c):
    spots = [(0.5, "pure covalent"), (2.55, "polar covalent"), (4.6, "ionic")]
    c.segment((0.0, 0.0), (5.1, 0.0), color="muted", width=0.8)
    even_bond(c, 0.5, 0.5)
    polar_bond(c, 2.55, 0.5)
    ion_ball(c, (4.33, 0.5), 0.17, r"\mathrm{Na}^{+}")
    ion_ball(c, (4.87, 0.5), 0.27, r"\mathrm{Cl}^{-}")
    for x, words in spots:
        c.tick((x, 0.0), (0, 1), length=4.0)
        c.text((x, -0.06), words, pos="below")
    c.arrow((0.0, -0.45), (5.1, -0.45), color="accent", width=1.0)
    c.text((2.55, -0.49), "the difference in pull between the two atoms grows", pos="below", color="accent")
