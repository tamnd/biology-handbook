"""C1, Chapter 14, fig:pairing. The two homologues pair band to band and a protein zip holds them as one bivalent.

Our own schematic drawing, not to scale. Pairing matches the two homologues band to band and holds them together as
one object of four chromatids.
"""

from _c1_14 import CODE, FATHER, MOTHER, dyad, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three steps. First, two homologous chromosomes, each already two joined sisters, lie apart in the nucleus."
       " Second, they move together and line up end to end, matching band to band. Third, a protein zip joins them"
       " along their whole length into a bivalent of four chromatids.")

BANDS = (0.28, 0.5, 0.72)
LEN = 4.2


@figure("c1-14-pairing", size=(w(0.8), 2.7), panels=3, alt=ALT)
def pairing(p1, p2, p3):
    # Step 1: apart, among a hint of other chromosomes.
    for x, y in [(0.8, 8.4), (5.2, 2.2), (0.9, 2.0)]:
        p1.segment((x, y - 0.7), (x, y + 0.7), color="light", width=2.4)
    dyad(p1, 1.9, 6.0, LEN, MOTHER, bands=BANDS)
    dyad(p1, 4.3, 4.0, LEN, FATHER, bands=BANDS)
    p1.text((3, 9.6), "1 Apart", pos="above")

    # Step 2: move together and line up end to end, band to band.
    dyad(p2, 2.2, 5.0, LEN, MOTHER, bands=BANDS)
    dyad(p2, 3.8, 5.0, LEN, FATHER, bands=BANDS)
    p2.text((3, 9.6), "2 Line up", pos="above")

    # Step 3: a protein zip joins them along their length into a bivalent.
    dyad(p3, 2.1, 5.0, LEN, MOTHER, bands=BANDS)
    dyad(p3, 3.9, 5.0, LEN, FATHER, bands=BANDS)
    for i in range(9):
        y = 3.0 + i * 0.5
        p3.segment((2.73, y), (3.27, y), color="muted", width=0.9)
    p3.text((3, 9.6), "3 Zip", pos="above")
    p3.text((3, 1.2), "bivalent: 2 chromosomes, 4 chromatids", pos="below")
