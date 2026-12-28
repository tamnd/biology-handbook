"""F3, Chapter 16, fig:f3-16-nmr-splitting. The n plus one rule on ethanol: each group of hydrogens is split by its
neighbours."""

from _f3_16 import PASCAL, scale
from _f3_kit import CODE, Mol, card, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-16-nmr-splitting", size=(4.75, 2.2),
        alt="A picture of the n plus 1 rule on the ethanol skeleton. On the left, the structure CH3-CH2-OH with"
            " an arrow from the CH2 group to the CH3 group and back. On the right, two outcomes. The CH3 looks at"
            " its neighbour the CH2, which has 2 hydrogens, so it is split into 2 plus 1 equals 3 lines, drawn as"
            " a triplet. The CH2 looks at its neighbour the CH3, which has 3 hydrogens, so it is split into 3 plus"
            " 1 equals 4 lines, drawn as a quartet. A caption reads a set of hydrogens is split into one more line"
            " than the hydrogens on the next carbon.")
def nmr_splitting(c):
    inch(c)
    Mol(c, (0.3, 0), "C1:CH3 0,0; C2:CH2 C1 0 - 1.5; O1:OH C2 0 - 1.4", b=0.4, width=1.3)
    c.spline([(0.33, 0.13), (0.6, 0.32), (0.86, 0.14)], color="accent", width=1.2, arrow="->")
    c.spline([(0.86, -0.15), (0.6, -0.34), (0.33, -0.14)], color="dna", width=1.2, arrow="->")
    lines(c, (0.7, -0.45), "each looks at|its neighbour", pos="below", gap=0, color="muted")
    for y, n, name, near, color, words in ((0.5, 3, "CH3", 2, "accent", "2 + 1 = 3 lines: a triplet"), (-0.5, 4, "CH2", 3, "dna", "3 + 1 = 4 lines: a quartet")):
        card(c, 1.65, y - 0.46, 4.75, y + 0.46)
        c.label((1.9, y), f(name), pos="center", color=color)
        scale(2.15, 2.85, 0, 1)
        c.segment((2.15, y - 0.3), (2.9, y - 0.3), width=0.9)
        k = PASCAL[n]
        for i, a in enumerate(k):
            xx = 2.525 + 0.13 * (i - (n - 1) / 2)
            c.segment((xx, y - 0.3), (xx, y - 0.3 + 0.62 * a / max(k)), width=2.0, color=color)
        c.text((3.03, y + 0.12), {2: "2 neighbours", 3: "3 neighbours"}[near], pos="right", gap=0)
        c.text((3.03, y - 0.12), words, pos="right", gap=0, color=color)
    c.text((2.4, -1.12), "one line more than the hydrogens on the next carbon", pos="center", color="muted")
