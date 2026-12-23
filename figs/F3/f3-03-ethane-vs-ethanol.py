"""F3, Chapter 3, fig:ethane-vs-ethanol. The opening observation of the chapter: a chain of carbon and hydrogen does
almost nothing in the body, but attach one hydroxyl group and you have ethanol, which mixes with water and acts in
cells. One small group changes everything about the molecule.
"""

from _f3_03 import GROUPS, w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM


@figure("f3-03-ethane-vs-ethanol", size=(w(0.85), 2.1),
        alt="Two line structures side by side. On the left, ethane, two carbons joined by a single line, with no"
            " coloured group, labelled a gas that the body hardly touches. An arrow points right, marked add one"
            " hydroxyl group. On the right, ethanol, the same two carbons with an oxygen and hydrogen added, the"
            " hydroxyl group lit on a blue patch, labelled mixes with water and acts in cells.")
def ethane_vs_ethanol(c):
    mol.structure(c, "CC", at=(0, 0))
    c.text((0.25 * NM, -0.75 * NM), "ethane", pos="below")
    c.text((0.25 * NM, -1.08 * NM), "an unreactive gas", pos="below", size="footnotesize", color="mutedtext")
    c.arrow((1.0 * NM, 0.15 * NM), (1.7 * NM, 0.15 * NM))
    c.text((1.35 * NM, 0.3 * NM), "add a hydroxyl", pos="above", size="footnotesize")
    mol.structure(c, "ethanol", at=(2.3 * NM, 0), mark={"hydroxyl group": GROUPS["hydroxyl group"]})
    c.text((2.55 * NM, -0.75 * NM), "ethanol", pos="below")
    c.text((2.55 * NM, -1.08 * NM), "mixes with water", pos="below", size="footnotesize", color="mutedtext")
