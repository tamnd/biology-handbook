"""F3, Chapter 5, fig:two-centres. A molecule with two stereocentres has at most 2 to the power 2, that is four,
stereoisomers. For tartaric acid two of the four are the same molecule, the meso form, so there are three in all: a
pair of enantiomers and one achiral meso form."""

from _f3_05 import w  # noqa: F401
from bhb.figlib import figure

BOXES = [
    (-2.0, "(R,R)"),
    (-0.67, "(S,S)"),
    (0.67, "(R,S)"),
    (2.0, "(S,R)"),
]


@figure("f3-05-two-centres", size=(w(1), 2.6),
        alt="At the top a short chain with two carbons each marked by a red dot, the two stereocentres, with the note"
            " two stereocentres, two to the power two is four. Below are four boxes labelled R R, S S, R S and S R."
            " A line joins R R and S S, labelled a pair of enantiomers. A brace under R S and S R labels them one"
            " molecule, the meso form. A note reads so three stereoisomers in all.")
def two_centres(c):
    # the two stereocentres on a short chain
    a, b = (-0.7, 1.75), (0.7, 1.75)
    c.segment((-1.4, 1.75), a, color="ink", width=1.3)
    c.segment(a, b, color="ink", width=1.3)
    c.segment(b, (1.4, 1.75), color="ink", width=1.3)
    for p in (a, b):
        c.circle(p, 0.08, fill="accent", color="accent", width=0.8)
    c.text((0.0, 2.35), "two stereocentres, up to four forms", pos="above", size="footnotesize")

    for x, lab in BOXES:
        c.rounded_rect(x - 0.52, 0.1, x + 0.52, 0.75, 0.1, fill="light", color="ink", width=1.0)
        c.text((x, 0.42), lab, pos="center", size="footnotesize")
    # the enantiomer pair
    c.segment((-2.0, 0.1), (-0.67, 0.1), color="muted", width=1.0)
    c.segment((-2.0, 0.1), (-2.0, -0.05), color="muted", width=1.0)
    c.segment((-0.67, 0.1), (-0.67, -0.05), color="muted", width=1.0)
    c.text((-1.33, -0.15), "a pair of enantiomers", pos="below", size="footnotesize")
    # the meso pair is one molecule
    c.brace((2.0, -0.1), (0.67, -0.1), label="", color="ink")
    c.text((1.33, -0.55), "one molecule: meso", pos="below", size="footnotesize")
    c.text((0.0, -1.1), "so three stereoisomers in all", pos="below")
