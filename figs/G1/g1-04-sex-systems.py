"""G1, Chapter 4, fig:sex-systems. Three ways a body ends up male or female. In the XY system (people, fruit flies) the
male carries two unlike sex chromosomes. In the ZW system (birds, butterflies) the female is the one with two unlike
sex chromosomes. In the haplodiploid system (bees, ants) sex follows the number of whole chromosome sets: a fertilised
egg is a diploid female, an unfertilised egg a haploid male.
"""

from _g1_04 import CODE, chromo, female, male, w  # noqa: F401
from bhb.figlib import figure


def pair(c, x, y, left, right, lshort=False, rshort=False):
    """Two sex chromosomes side by side. `left`/`right` give the colour and the letter is read from the length."""
    chromo(c, x - 0.16, y, length=0.28 if lshort else 0.5, half_width=0.06, colour=left,
           label="Y" if lshort else "X")
    chromo(c, x + 0.16, y, length=0.28 if rshort else 0.5, half_width=0.06, colour=right,
           label="Y" if rshort else "X")


def one_x(c, x, y):
    chromo(c, x, y, length=0.5, half_width=0.06, colour="ink", label="X")


def two_x(c, x, y):
    chromo(c, x - 0.12, y, length=0.5, half_width=0.06, colour="ink", label="X")
    chromo(c, x + 0.12, y, length=0.5, half_width=0.06, colour="ink", label="X")


def zw(c, x, y, two_unlike):
    if two_unlike:
        chromo(c, x - 0.16, y, length=0.5, half_width=0.06, colour="ink", label="Z")
        chromo(c, x + 0.16, y, length=0.28, half_width=0.06, colour="ink", label="W")
    else:
        chromo(c, x - 0.12, y, length=0.5, half_width=0.06, colour="ink", label="Z")
        chromo(c, x + 0.12, y, length=0.5, half_width=0.06, colour="ink", label="Z")


@figure("g1-04-sex-systems", size=(w(1), 3.6), aspect="equal",
        alt="Three labelled panels side by side. Panel XY, people and fruit flies: a female glyph above two long X"
            " chromosomes, and a male glyph above one long X and one short Y. Panel ZW, birds and butterflies: a male"
            " glyph above two long Z chromosomes, and a female glyph above one long Z and one short W. Panel"
            " haplodiploid, bees and ants: a female glyph above two full sets of chromosomes, labelled diploid, from"
            " a fertilised egg, and a male glyph above one set, labelled haploid, from an unfertilised egg. In the XY"
            " panel the male carries the two unlike chromosomes; in the ZW panel the female does; in the haplodiploid"
            " panel sex follows the number of chromosome sets.")
def sex_systems(c):
    ytop, ysex, ymid = 6.8, 5.5, 4.4
    # ---- XY ----
    c.text((2.0, ytop), "XY", pos="center", size="footnotesize")
    c.text((2.0, ytop - 0.5), "people, fruit flies", pos="center", size="footnotesize", color="mutedtext")
    female(c, 1.2, ysex, s=0.7)
    two_x(c, 1.2, ymid)
    male(c, 2.8, ysex, s=0.7)
    pair(c, 2.8, ymid, "ink", "ink", rshort=True)
    # ---- ZW ----
    c.text((5.5, ytop), "ZW", pos="center", size="footnotesize")
    c.text((5.5, ytop - 0.5), "birds, butterflies", pos="center", size="footnotesize", color="mutedtext")
    male(c, 4.7, ysex, s=0.7)
    zw(c, 4.7, ymid, two_unlike=False)
    female(c, 6.3, ysex, s=0.7)
    zw(c, 6.3, ymid, two_unlike=True)
    # ---- haplodiploid ----
    c.text((9.2, ytop), "haplodiploid", pos="center", size="footnotesize")
    c.text((9.2, ytop - 0.5), "bees, ants", pos="center", size="footnotesize", color="mutedtext")
    female(c, 8.4, ysex, s=0.7)
    for dx in (-0.18, 0.18):
        chromo(c, 8.4 + dx, ymid + 0.12, length=0.42, half_width=0.05, colour="ink")
        chromo(c, 8.4 + dx, ymid - 0.3, length=0.28, half_width=0.05, colour="ink")
    c.text((8.4, ymid - 0.75), "diploid", pos="below", size="footnotesize", color="mutedtext")
    male(c, 10.2, ysex, s=0.7)
    chromo(c, 10.2 - 0.06, ymid + 0.12, length=0.42, half_width=0.05, colour="ink")
    chromo(c, 10.2 + 0.06, ymid - 0.3, length=0.28, half_width=0.05, colour="ink")
    c.text((10.2, ymid - 0.75), "haploid", pos="below", size="footnotesize", color="mutedtext")
