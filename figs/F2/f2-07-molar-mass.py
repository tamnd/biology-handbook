"""F2, Chapter 7, fig:molar-mass. Molar mass as the sum of the atomic masses, for water and for glucose.

Relative atomic masses to the nearest whole number: H 1, C 12, O 16 (flowers2019). Water H2O is 2 + 16 = 18 g/mol.
Glucose C6H12O6 is 72 + 12 + 96 = 180 g/mol. Each bar is scaled to its own total, so the two totals are not to a
common scale; the printed value on the right of each bar is the molar mass.
"""

from _f2_07 import CODE, w
from bhb.figlib import figure, tint

LONG = 3.9      # inches, the length of a bar
# the title, the total in g/mol, and the parts: atoms, mass, colour
BARS = [
    ("water, $\\mathrm{H_2O}$", 18, [("2 H", 2, "water"), ("1 O", 16, "plastid")]),
    ("glucose, $\\mathrm{C_6H_{12}O_6}$", 180, [("6 C", 72, "energy"), ("12 H", 12, "water"), ("6 O", 96, "plastid")]),
]


@figure("f2-07-molar-mass", size=(w(0.95), 2.0),
        alt="Two horizontal bars, one above the other. The top bar is water, split into a short part for 2 hydrogen"
            " atoms, mass 2, and a longer part for 1 oxygen atom, mass 16; the bar is marked equals 18 grams per"
            " mole. The bottom bar is glucose, split into a part for 6 carbon atoms, mass 72, a part for 12 hydrogen"
            " atoms, mass 12, and a part for 6 oxygen atoms, mass 96; the bar is marked equals 180 grams per mole."
            " Each part shows the mass it adds, so the molar mass is the sum of the atomic masses.")
def molar_mass(c):
    for i, (title, total, parts) in enumerate(BARS):
        x, y = 0.0, -1.05 * i
        c.text((LONG / 2, y + 0.55), title, pos="above", gap=1)
        for atoms, mass, col in parts:
            long = mass / total * LONG
            c.polygon([(x, y), (x + long, y), (x + long, y + 0.34), (x, y + 0.34)], fill=tint(col, 0.55), width=0.9)
            c.text((x + long / 2, y + 0.17), str(mass))
            c.text((x + long / 2, y + 0.36), atoms, pos="above", gap=1)
            x += long
        c.text((LONG + 0.05, y + 0.17), f"$= {total}$ g/mol", pos="right")
