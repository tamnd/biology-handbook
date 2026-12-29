"""M2, Chapter 12, fig:m2-12-cycle-strip. The four changes of one round, at the third carbon of the chain."""

from _m2_12 import Mol, chem, inch
from _m2_map import square
from bhb.figlib import figure

PANELS = 4
B = 0.2


def chain(c, middle, hi=""):
    """The end of the chain: R, the third carbon, the second carbon, the first carbon with its oxygen and sulfur."""
    return Mol(c, (0.14, 0.62), "R:R 0,0; C3 R 30; C2 C3 -30%s; C1 C2 30; O1 C1 90 =; S1:S C1 -30%s" % middle, b=B, hi=hi, width=1.1)


@figure(
    "m2-12-cycle-strip",
    size=(5.2, 1.6),
    panels=PANELS,
    share=True,
    alt=(
        "Four panels with the end of a chain that hangs on sulfur. One: the third carbon has a double bond to oxygen, and carbon"
        " dioxide leaves. Two: NADPH has come and the oxygen is now an OH group. Three: water has left, and there is a double"
        " bond between the second and the third carbon. Four: a second NADPH has come and the bond is single. What has changed is"
        " in colour."
    ))
def strip(*panels):
    for c in panels:
        inch(c)
        c.path([(0, 0.0), (1.2, 1.25)], color=None)
    a, b, d, e = panels
    chain(a, ("; O3 C3 90 =", ""), "O3 C3=O3")
    chem(a, (0.72, 0.18), "CO2", color="muted")
    a.arrow((0.52, 0.42), (0.62, 0.28), color="muted", width=1.0)
    a.caption = "join"
    chain(b, ("; O3:OH C3 90", ""), "O3 C3-O3")
    square(b, (0.3, 0.2), full=True, cut=True, word="right")
    b.caption = "electrons, first pair"
    chain(d, (" =", ""), "C3=C2")
    chem(d, (0.72, 0.2), "H2O", color="muted")
    d.arrow((0.48, 0.45), (0.6, 0.3), color="muted", width=1.0)
    d.caption = "water out"
    chain(e, ("", ""), "C3-C2")
    square(e, (0.3, 0.2), full=True, cut=True, word="right")
    e.caption = "electrons, second pair"
