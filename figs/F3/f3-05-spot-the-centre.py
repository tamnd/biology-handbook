"""F3, Chapter 5, fig:f3-05-spot-the-centre. A carbon with four different groups is a stereocentre; one with two equal
groups is not."""

from _f3_05 import centre
from _f3_kit import CODE, Mol, f, inch, patch  # noqa: F401
from bhb.figlib import figure


@figure("f3-05-spot-the-centre", size=(5.02, 2.0),
        alt="Two carbons, each with four bonds. The left carbon joins to four different groups, bromine,"
            " chlorine, fluorine and hydrogen, and a red dot marks it as a stereocentre. The right carbon joins to"
            " chlorine, chlorine, bromine and hydrogen; its two chlorines are marked with a grey patch, so it is"
            " not a stereocentre and has no dot. Labels read a stereocentre and not a stereocentre.")
def spot_the_centre(c):
    inch(c)
    for x, words, last, col in ((1.1, "a stereocentre", "F", "accent"), (3.8, "not a stereocentre", "Cl", "ink")):
        m = Mol(c, (x, 0), f"C 0,0; Br C 145; Cl C 35; X:{last} C -125 >; H C -55 /", b=0.6, width=1.3)
        if last == "F":
            centre(m, "C", r=3.2)
        else:
            m.patch("Cl", "muted", 0.75)
            m.patch("X", "muted", 0.75)
        c.text((x, -0.78), words, pos="center", color=col)
