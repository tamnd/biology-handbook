"""F3, Chapter 7, fig:f3-07-bond-made-broken. Hydroxide makes a bond to a carbon while the leaving group takes the pair
of the old bond."""

from _f3_kit import CODE, Mol, attack, go, inch, turned  # noqa: F401
from bhb.figlib import figure


@figure("f3-07-bond-made-broken", size=(5.29, 2.0),
        alt="A single step drawn left to right. On the left, a hydroxide ion O H with a lone pair and a minus"
            " charge sits near a carbon joined to three hydrogens and to a leaving group written X. One curved"
            " arrow runs from the oxygen lone pair to the carbon, making a new bond; a second curved arrow runs"
            " from the carbon-X bond to the X, breaking that bond. On the right, after a reaction arrow, the"
            " products are drawn: the carbon now joined to the O H as methanol, neutral, and the leaving group X"
            " minus carrying the pair and a negative charge. A note reads one bond made to the carbon, one bond"
            " broken from it: the carbon keeps four bonds throughout.")
def bond_made_broken(c):
    inch(c)
    attack(c, (0.2, 0))
    go(c, 2.0, 2.6, 0)
    m = turned(c, (3.05, 0), hi="N N-C")
    c.label((4.45, 0), "+", pos="center")
    m = Mol(c, (4.75, 0), "X:X- 0,0", hi="X")
    m.lone("X", 90, color="accent")
    c.text((3.35, -0.62), "methanol, neutral", pos="center")
    c.text((1.0, -0.62), "one bond made, one bond broken", pos="center", color="accent")
    c.text((2.55, -0.92), "the carbon keeps four bonds throughout", pos="center", color="muted")
