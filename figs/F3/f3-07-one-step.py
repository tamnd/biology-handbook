"""F3, Chapter 7, fig:f3-07-one-step. The new bond forms as the old bond breaks, in one pass."""

from _f3_kit import CODE, Mol, attack, halfway, inch, lines, turned  # noqa: F401
from bhb.figlib import figure


@figure("f3-07-one-step", size=(5.29, 2.2),
        alt="A one-step mechanism drawn in three frames. On the left, a nucleophile, a hydroxide O H minus with a"
            " lone pair, approaches a carbon joined to three hydrogens and to a leaving group X, from the side"
            " opposite the group. Two curved arrows are drawn at once: one from the oxygen lone pair to the"
            " carbon, one from the carbon-X bond to X. In the middle frame, a bracket shows the carbon part-bonded"
            " to both the incoming oxygen and the leaving X at the same time, marked with part bonds, labelled one"
            " pass, nothing stops here. On the right, the product: the carbon joined to the O H, with X minus"
            " gone. A note reads the two bonds change together in a single step.")
def one_step(c):
    inch(c)
    b = 0.36
    attack(c, (0.2, 0), b=b, far=2.2)
    c.arrow((1.62, 0), (1.94, 0), width=1.0)
    halfway(c, (2.8, 0), b=b)
    c.arrow((3.6, 0), (3.92, 0), width=1.0)
    turned(c, (4.25, 0), b=b)
    m = Mol(c, (5.0, 0), "X:X- 0,0")
    m.lone("X", 90)
    lines(c, (2.8, -0.55), "one pass,|nothing stops here", pos="below", gap=0, color="accent")
    c.text((2.6, -1.05), "the two bonds change together in a single step", pos="center", color="muted")
