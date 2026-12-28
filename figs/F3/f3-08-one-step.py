"""F3, Chapter 8, fig:f3-08-one-step. One step: the nucleophile comes in from the side opposite the leaving group."""

from _f3_kit import CODE, Mol, attack, both, halfway, inch, lines, turned  # noqa: F401
from bhb.figlib import figure


@figure("f3-08-one-step", size=(5.29, 2.2),
        alt="A one-step substitution in three frames. In the first frame a nucleophile, Nu with a lone pair,"
            " approaches a carbon from the left, on the side opposite a leaving group L on the right; the carbon"
            " carries three hydrogens. Two curved arrows are drawn together: one from the nucleophile to the"
            " carbon, one from the carbon-to-L bond onto L. In the middle frame a bracket holds the carbon with"
            " the three hydrogens in a flat plane, part bonded to the Nu on the left and to the L on the right by"
            " dashed lines, labelled one transition state, part bonds to both. In the third frame the product: the"
            " carbon joined to the Nu on the left, with the three hydrogens now leaning the other way, and L gone"
            " as an anion. A note reads the two bonds change together, in one pass.")
def one_step(c):
    inch(c)
    b = 0.36
    attack(c, (0.2, 0), b=b, nu="Nu-", lg="L", far=2.2)
    c.arrow((1.62, 0), (1.94, 0), width=1.0)
    halfway(c, (2.8, 0), b=b, nu="Nu", lg="L")
    c.arrow((3.6, 0), (3.92, 0), width=1.0)
    turned(c, (4.25, 0), b=b, nu="Nu", hi="N N-C")
    m = Mol(c, (5.0, 0), "X:L- 0,0")
    m.lone("X", 90)
    lines(c, (2.8, -0.55), "one transition state,|part bonds to both", pos="below", gap=0, color="accent")
    c.text((2.6, -1.05), "the two bonds change together, in one pass", pos="center", color="muted")
