"""F3, Chapter 3, fig:f3-03-ethane-vs-ethanol. Ethane and ethanol: the same two carbons, without and with a hydroxyl
group."""

from _f3_03 import OH
from _f3_kit import CODE, Mol, go, inch, lines, patch  # noqa: F401
from bhb.figlib import figure


@figure("f3-03-ethane-vs-ethanol", size=(4.49, 1.4),
        alt="Two line structures side by side. On the left, ethane, two carbons joined by a single line, with no"
            " coloured group, labelled a gas that the body hardly touches. An arrow points right, marked add one"
            " hydroxyl group. On the right, ethanol, the same two carbons with an oxygen and hydrogen added, the"
            " hydroxyl group lit on a blue patch, labelled mixes with water and acts in cells.")
def ethane_vs_ethanol(c):
    inch(c)
    c.segment((0.2, -0.08), (0.52, 0.1), width=1.2)
    lines(c, (0.36, -0.36), "ethane|a gas that the body|hardly touches", pos="below", gap=0)
    go(c, 1.3, 2.55, 0, over="add one|hydroxyl group")
    m = Mol(c, (3.2, -0.08), "C1 0,0; C2 C1 30; O:OH C2 -30", b=0.36, width=1.2)
    m.patch("O", OH)
    lines(c, (3.6, -0.36), "ethanol|mixes with water,|acts in cells", pos="below", gap=0)
