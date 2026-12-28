"""F2, Chapter 1, fig:four-atoms. Three small molecules that show the bonding number of carbon, nitrogen and oxygen.

Carbon makes four bonds in methane, nitrogen three in ammonia, oxygen two in water. Hydrogen, with one bond each,
caps the rest. Drawn at true relative size with bhb.figlib.mol.
"""

from _f2_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, mol

STEP = 0.00060                          # spacing between the molecules, in canvas units (each spans about 0.0004)
ITEMS = [
    ("methane", r"\mathrm{CH_4}", "carbon: 4 bonds"),
    ("ammonia", r"\mathrm{NH_3}", "nitrogen: 3 bonds"),
    ("water", r"\mathrm{H_2O}", "oxygen: 2 bonds"),
]


@figure("f2-01-four-atoms", size=(w(1), 1.9),
        alt="Three small molecules drawn as balls joined by sticks. On the left, methane: one black carbon atom in"
            " the middle joined to four white hydrogen atoms, so carbon shows four bonds. In the middle, ammonia: one"
            " blue nitrogen atom joined to three white hydrogen atoms, so nitrogen shows three bonds. On the right,"
            " water: one red oxygen atom joined to two white hydrogen atoms, so oxygen shows two bonds. Under each"
            " molecule its formula is printed: CH4, NH3 and H2O, with the number of bonds the central atom makes.")
def four_atoms(c):
    for i, (name, formula, note) in enumerate(ITEMS):
        x = i * STEP
        mol.balls(c, name, at=(x, 0.0), sticks=True, letters=True,
                  turn=70 if name == "methane" else 0)
        c.label((x, -0.00024), formula, pos="center", size="footnotesize")
        c.text((x, -0.00031), note, pos="center", size="footnotesize")
