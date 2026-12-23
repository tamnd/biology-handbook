"""F3, Chapter 2, fig:ethanol-ladder. Ethanol drawn three ways: every atom, the condensed line, and the skeletal
frame. Each step to the right drops marks that a chemist can fill in from the rules. The skeletal frame is drawn at
true size with bhb.figlib.mol.
"""

from _f3_02 import w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM


def full_ethanol(c, cx, cy, s=0.8 * NM):
    """Ethanol with every atom and every bond drawn: the carbons, the oxygen and all the hydrogens."""
    c1 = (cx - s, cy)
    c2 = (cx, cy)
    o = (cx + s, cy)
    h = {"c1": [(c1[0] - 0.85 * s, cy), (c1[0], cy + 0.85 * s), (c1[0], cy - 0.85 * s)],
         "c2": [(c2[0], cy + 0.85 * s), (c2[0], cy - 0.85 * s)],
         "o": [(o[0] + 0.85 * s, cy)]}
    for a, b in [(c1, c2), (c2, o)]:
        c.segment(a, b, color="ink", width=1.2)
    for key, atom in (("c1", c1), ("c2", c2), ("o", o)):
        for hpos in h[key]:
            c.segment(atom, hpos, color="ink", width=1.0)
    for pos, letter in [(c1, "C"), (c2, "C"), (o, "O")]:
        c.label(pos, rf"\mathrm{{{letter}}}", pos="center")
    for key in h:
        for hpos in h[key]:
            c.label(hpos, r"\mathrm{H}", pos="center", size="footnotesize")


@figure("f3-02-ethanol-ladder", size=(w(1), 2.3),
        alt="Ethanol drawn three ways, left to right, joined by two arrows. On the left, every atom: two carbon"
            " letters C and one oxygen letter O in a row, with lines to all six hydrogen letters H, three on the"
            " first carbon, two on the second, one on the oxygen. An arrow labelled hide the hydrogens on carbon"
            " points to the middle, the condensed line CH3CH2OH. A second arrow labelled hide the carbon letters"
            " points to the right, the skeletal frame: a short bent line with an OH at one end and no letters on the"
            " carbons.")
def ethanol_ladder(c):
    xs = [0.0, 3.8 * NM, 6.2 * NM]
    full_ethanol(c, xs[0], 0.0)
    c.label((xs[1], 0.0), r"\mathrm{CH_3CH_2OH}", pos="center")
    mol.structure(c, "ethanol", at=(xs[2] - 0.13 * NM, 0.0))
    a1 = (xs[0] + 1.7 * NM, 0.0)
    a2 = (xs[1] - 1.15 * NM, 0.0)
    a3 = (xs[1] + 1.15 * NM, 0.0)
    a4 = (xs[2] - 0.55 * NM, 0.0)
    c.arrow(a1, a2, color="ink", width=1.0)
    c.arrow(a3, a4, color="ink", width=1.0)
    c.text(((a1[0] + a2[0]) / 2, 0.22 * NM), "hide the H on carbon", pos="above",
           size="footnotesize")
    c.text(((a3[0] + a4[0]) / 2, 0.22 * NM), "hide the carbon letters", pos="above",
           size="footnotesize")
    for x, lab in zip(xs, ["every atom", "condensed", "skeletal"], strict=True):
        c.text((x, -1.0 * NM), lab, pos="below", size="footnotesize")
