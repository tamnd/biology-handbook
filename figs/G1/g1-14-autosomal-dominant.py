"""G1, Chapter 14, fig:autosomal-dominant. A pedigree of an autosomal dominant trait. The trait shows in every
generation, falls on both sexes, and every affected child has an affected parent. About half the children of an
affected parent are affected.
"""

from _g1_14 import (CODE, descent, female, gen_label, male, mate, proband, w)  # noqa: F401
from bhb.figlib import figure


@figure("g1-14-autosomal-dominant", size=(w(1), 3.1), aspect="equal",
        alt="A pedigree over three generations, rows labelled I, II and III. Filled symbols are affected, open"
            " symbols are unaffected; squares are male and circles are female. Row I: an affected male joined to an"
            " unaffected female. Row II, their children with partners married in: an unaffected daughter, an"
            " affected son with an unaffected partner, and an affected daughter with an unaffected partner. Row III:"
            " under the affected son, an affected son and an unaffected daughter; under the affected daughter, an"
            " unaffected son and an affected daughter, which is marked as the proband by an arrow labelled P. The"
            " trait appears in all three generations and in both sexes, and every affected person has an affected"
            " parent.")
def autosomal_dominant(c):
    yI, yII, yIII = 5.4, 3.2, 1.0
    for y, r in ((yI, "I"), (yII, "II"), (yIII, "III")):
        gen_label(c, 0.2, y, r)

    # I
    male(c, 3.0, yI, affected=True)
    female(c, 4.3, yI)
    mate(c, 3.0, 4.3, yI)
    descent(c, 3.65, yI, [1.4, 3.0, 6.0], yII)

    # II
    female(c, 1.4, yII)
    male(c, 3.0, yII, affected=True)
    female(c, 4.3, yII)
    mate(c, 3.0, 4.3, yII)
    female(c, 6.0, yII, affected=True)
    male(c, 7.3, yII)
    mate(c, 6.0, 7.3, yII)

    # III
    descent(c, 3.65, yII, [3.0, 4.3], yIII)
    male(c, 3.0, yIII, affected=True)
    female(c, 4.3, yIII)
    descent(c, 6.65, yII, [6.0, 7.3], yIII)
    male(c, 6.0, yIII)
    female(c, 7.3, yIII, affected=True)
    proband(c, 7.3, yIII)
