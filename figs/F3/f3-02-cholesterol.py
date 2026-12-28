"""F3, Chapter 2, fig:f3-02-cholesterol. Cholesterol at true scale: four joined rings, a branched tail and one OH.

The places of the atoms are those of the library (PubChem 5997); a bond of 0.154 nm gives the scale of the bar.
"""

from _f3_kit import CODE, chem, inch, known, patch  # noqa: F401
from bhb.figlib import figure


@figure("f3-02-cholesterol", size=(4.75, 2.8),
        alt="A skeletal formula of cholesterol: four fused rings, three six-membered and one five-membered,"
            " joined in a block. A short branched chain hangs from the top right ring. At the lower left, an O H"
            " group is attached to the first ring and shaded. There is one double bond in the ring next to the O"
            " H. Below the molecule is the formula C27 H46 O, and under that a scale bar marked 0.5 nanometres.")
def draw_cholesterol(c):
    inch(c)
    m = known(c, (0, 0), "cholesterol", b=0.31, hi="hydroxyl group", width=1.1)
    m.patch(m.groups["hydroxyl group"][0], r=0.13)
    low = min(p[1] for p in m.xy.values()) - 0.28
    bar = 0.31 / 0.154 * 0.5
    chem(c, (0, low), "C27H46O")
    c.segment((-bar / 2, low - 0.22), (bar / 2, low - 0.22), width=1.6)
    for x in (-bar / 2, bar / 2):
        c.segment((x, low - 0.255), (x, low - 0.185), width=1.0)
    c.label((0, low - 0.25), r"0.5\,\mathrm{nm}", pos="below")
