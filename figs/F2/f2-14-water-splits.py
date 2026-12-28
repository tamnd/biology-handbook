"""F2, Chapter 14, fig:water-splits. The self-ionisation of water: one molecule gives a proton to another."""

from _f2_14 import CODE, hop, molecule, proton, w
from bhb.figlib import figure


@figure("f2-14-water-splits", size=(w(0.8), 2.0),
        alt="Two water molecules side by side, each drawn as an oxygen with two hydrogens. A curved arrow carries one"
            " hydrogen, marked as a proton H plus, from the first molecule to the second. The products are drawn to"
            " the right of a double arrow: a hydronium ion, H3O plus, which is the second molecule with three"
            " hydrogens, and a hydroxide ion, OH minus, which is the first molecule with one hydrogen left. A note"
            " reads at any moment only about one water molecule in 560 million is split.")
def water_splits(c):
    giver = molecule(c, 0, 0, "O", (0, 105), 0)
    molecule(c, 0.95, 0, "O", (52, -52))
    hop(c, (giver[0][0], 0.1), (0.95 - 0.12, 0.12), high=0.2)
    proton(c, 0.52, 0.45)
    # the double arrow, much longer to the left
    c.arrow((1.62, 0.05), (1.92, 0.05), width=1.1)
    c.arrow((2.08, -0.05), (1.42, -0.05), width=1.6)
    molecule(c, 2.55, 0, "O", (105,))
    c.text((3.0, 0), "+")
    molecule(c, 3.5, 0, "O", (180, 60, -60), 180)
    for x, word in ((0, r"\mathrm{H_2O}"), (0.95, r"\mathrm{H_2O}"), (2.55, r"\mathrm{OH^-}"), (3.5, r"\mathrm{H_3O^+}")):
        c.label((x, -0.3), word, pos="below")
    for x, word in ((0, "gives"), (0.95, "takes"), (2.55, "hydroxide"), (3.5, "hydronium")):
        c.text((x, -0.48), word, pos="below")
    c.text((1.75, -0.82), "at any moment only about one", pos="below", color="accent")
    c.text((1.75, -0.99), "water molecule in 560 million is split", pos="below", color="accent")
