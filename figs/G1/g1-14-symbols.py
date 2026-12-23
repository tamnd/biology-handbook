"""G1, Chapter 14, fig:symbols. The key of the standard pedigree symbols: a square for a male and a circle for a
female, a filled symbol for an affected person, a dot for a carrier, a slash for one who has died, the mating line,
the double line of a mating between relatives, the line of descent to the children, and the arrow of the proband.
"""

from _g1_14 import CODE, descent, female, male, mate, proband, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-14-symbols", size=(w(1), 3.5), aspect="equal",
        alt="A key of the symbols used to draw a family tree. On the left, a column of single symbols with their"
            " names: a square is a male; a circle is a female; a filled square is an affected person; a circle with"
            " a small central dot is a carrier, who has one copy of the allele but does not show the trait; a square"
            " with a diagonal slash is a person who has died. On the right, the lines: two symbols joined by a short"
            " horizontal line are partners in a mating; two symbols joined by a double horizontal line are partners"
            " who are relatives, a consanguineous mating; a couple with a line dropping to a horizontal bar and down"
            " to two symbols below are parents and their two children; an arrow labelled P points to one symbol to"
            " mark the proband, the person through whom the family was found.")
def symbols(c):
    xs, xt = 0.7, 1.35          # left column: symbol, then its text
    rows = [(6.6, "male"), (5.4, "female"), (4.2, "affected"), (3.0, "carrier"), (1.8, "has died")]
    male(c, xs, rows[0][0])
    female(c, xs, rows[1][0])
    male(c, xs, rows[2][0], affected=True)
    female(c, xs, rows[3][0], carrier=True)
    male(c, xs, rows[4][0], dead=True)
    for y, name in rows:
        c.text((xt, y), name, pos="right", size="footnotesize")

    # right column: the lines of a pedigree
    xa, xb = 6.3, 7.5
    mate(c, xa, xb, 6.6)
    male(c, xa, 6.6)
    female(c, xb, 6.6)
    c.text((8.2, 6.6), "a mating", pos="right", size="footnotesize")

    mate(c, xa, xb, 5.0, consang=True)
    male(c, xa, 5.0)
    female(c, xb, 5.0)
    c.text((8.2, 5.0), "a mating between", pos="right", size="footnotesize")
    c.text((8.2, 4.68), "relatives", pos="right", size="footnotesize")

    # a couple and two children
    px = (xa + xb) / 2
    male(c, xa, 3.2)
    female(c, xb, 3.2)
    mate(c, xa, xb, 3.2)
    descent(c, px, 3.2, [xa, xb], 1.9)
    male(c, xa, 1.9)
    female(c, xb, 1.9)
    c.text((8.2, 2.55), "parents and", pos="right", size="footnotesize")
    c.text((8.2, 2.23), "their children", pos="right", size="footnotesize")

    # the proband
    female(c, 10.3, 6.4)
    proband(c, 10.3, 6.4)
    c.text((10.9, 6.4), "the proband", pos="right", size="footnotesize")
