"""F3, Chapter 5, fig:f3-05-two-centres. Two stereocentres give four settings; for a symmetric molecule there are three
stereoisomers."""

from _f3_05 import centre
from _f3_kit import CODE, Mol, card, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-05-two-centres", size=(5.29, 2.9),
        alt="At the top a short chain with two carbons each marked by a red dot, the two stereocentres, with the"
            " note two stereocentres, two to the power two is four. Below are four boxes labelled R R, S S, R S"
            " and S R. A line joins R R and S S, labelled a pair of enantiomers. A brace under R S and S R labels"
            " them one molecule, the meso form. A note reads so three stereoisomers in all.")
def two_centres(c):
    inch(c)
    m = Mol(c, (0.85, 1.05), "C1 0,0; C2 C1 -30; C3 C2 30; C4 C3 -30; O2:OH C2 -90; O3:OH C3 90", b=0.38, width=1.2)
    centre(m, "C2", "C3", r=3.0)
    lines(c, (2.6, 1.0), "two stereocentres:|two to the power two is four", pos="right", align="left", gap=0)
    for x, words in ((0.5, "R,R"), (1.9, "S,S"), (3.3, "R,S"), (4.5, "S,R")):
        card(c, x - 0.36, -0.2, x + 0.36, 0.2)
        c.label((x, 0), words, pos="center")
    c.segment((0.86, 0), (1.54, 0), width=1.0)
    lines(c, (1.2, -0.32), "a pair of|enantiomers", pos="below", gap=0)
    c.path([(2.94, -0.27), (2.94, -0.34), (4.86, -0.34), (4.86, -0.27)], width=1.0, color="accent")
    lines(c, (3.9, -0.4), "one molecule,|the meso form", pos="below", gap=0, color="accent")
    c.text((2.5, -1.0), "so three stereoisomers in all", pos="center", color="muted")
