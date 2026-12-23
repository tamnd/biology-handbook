"""G1, Chapter 14, fig:autosomal-recessive. A pedigree of an autosomal recessive trait, with a consanguineous
mating. The trait skips generations and appears in a child of two unaffected carriers. A mating between relatives,
drawn as a double line, makes it more likely that both parents carry the same rare allele from a shared ancestor.
"""

from _g1_14 import (CODE, descent, droponly, female, gen_label, male, mate, proband, w)  # noqa: F401
from bhb.figlib import figure


@figure("g1-14-autosomal-recessive", size=(w(1), 3.5), aspect="equal",
        alt="A pedigree over four generations, rows labelled I to IV. Squares are male, circles are female; a filled"
            " symbol is affected and a circle or square with a small central dot is an unaffected carrier. Row I: a"
            " couple, the shared great-grandparents, both open. Row II: two of their children, a son and a daughter,"
            " each a carrier and each married to an unrelated partner who married into the family. Row III: a"
            " daughter from the son's family and a son from the daughter's family, both carriers; these two are"
            " first cousins and they are joined by a double line, a mating between relatives. Row IV: their one"
            " child, a filled square, affected, marked as the proband by an arrow labelled P. The affected child's"
            " two recessive alleles can be traced back to the one shared couple in row I.")
def autosomal_recessive(c):
    yI, yII, yIII, yIV = 6.2, 4.2, 2.3, 0.5
    for y, r in ((yI, "I"), (yII, "II"), (yIII, "III"), (yIV, "IV")):
        gen_label(c, 0.2, y, r)

    # I: the shared great-grandparents
    male(c, 3.5, yI)
    female(c, 5.0, yI)
    mate(c, 3.5, 5.0, yI)
    descent(c, 4.25, yI, [2.0, 6.5], yII)

    # II: two carrier children, each married out
    female(c, 0.8, yII)
    male(c, 2.0, yII, carrier=True)
    mate(c, 0.8, 2.0, yII)
    female(c, 6.5, yII, carrier=True)
    male(c, 7.7, yII)
    mate(c, 6.5, 7.7, yII)

    # III: two first cousins, both carriers, who marry
    descent(c, 1.4, yII, [3.2], yIII)
    female(c, 3.2, yIII, carrier=True)
    descent(c, 7.1, yII, [5.4], yIII)
    male(c, 5.4, yIII, carrier=True)
    mate(c, 3.2, 5.4, yIII, consang=True)

    # IV: the affected child
    droponly(c, 4.3, yIII, 4.3, yIV)
    male(c, 4.3, yIV, affected=True)
    proband(c, 4.3, yIV)
