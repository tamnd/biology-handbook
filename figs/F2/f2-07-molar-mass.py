"""F2, Chapter 7, fig:molar-mass. Molar mass as the sum of the atomic masses, for water and for glucose.

Relative atomic masses to the nearest whole number: H 1, C 12, O 16 (flowers2019). Water H2O is 2 + 16 = 18 g/mol.
Glucose C6H12O6 is 72 + 12 + 96 = 180 g/mol. Each bar is scaled to its own total, so the two totals are not to a
common scale; the printed value on the right of each bar is the molar mass.
"""

from _f2_07 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

BARLEN = 5.6
HT = 0.9

WATER = [("2 H", 2, "water"), ("1 O", 16, "plastid")]
GLUCOSE = [("6 C", 72, "energy"), ("12 H", 12, "water"), ("6 O", 96, "plastid")]


def _bar(c, parts, total, title):
    x = 0.0
    for label, mass, col in parts:
        seg = mass / total * BARLEN
        c.polygon([(x, 0), (x + seg, 0), (x + seg, HT), (x, HT)], fill=tint(col, 0.55), color="ink", width=0.9)
        c.text((x + seg / 2, HT / 2), label, pos="center", size="footnotesize")
        c.text((x + seg / 2, -0.32), f"{mass}", pos="center", size="footnotesize")
        x += seg
    c.text((BARLEN / 2, HT + 0.55), title, pos="center", size="footnotesize")
    c.text((BARLEN + 0.3, HT / 2), f"$= {total}$ g/mol", pos="right", size="footnotesize")


@figure("f2-07-molar-mass", size=(w(0.95), 2.2), panels=2, cols=1,
        alt="Two horizontal bars, one above the other. The top bar is water, split into a short part for 2 hydrogen"
            " atoms, mass 2, and a longer part for 1 oxygen atom, mass 16; the bar is marked equals 18 grams per"
            " mole. The bottom bar is glucose, split into a part for 6 carbon atoms, mass 72, a part for 12 hydrogen"
            " atoms, mass 12, and a part for 6 oxygen atoms, mass 96; the bar is marked equals 180 grams per mole."
            " Each part shows the mass it adds, so the molar mass is the sum of the atomic masses.")
def molar_mass(a, b):
    _bar(a, WATER, 18, "water, $\\mathrm{H_2O}$")
    _bar(b, GLUCOSE, 180, "glucose, $\\mathrm{C_6H_{12}O_6}$")
