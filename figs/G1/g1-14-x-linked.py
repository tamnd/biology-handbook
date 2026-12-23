"""G1, Chapter 14, fig:x-linked. Two pedigrees for genes on the X chromosome. Panel (a), X-linked recessive: a
carrier mother passes the trait to half her sons, while her daughters are unaffected carriers; the father passes his
X to his daughters only. Panel (b), X-linked dominant: an affected father passes the trait to every daughter and to
no son, the signature that tells it apart.
"""

from _g1_14 import CODE, descent, female, gen_label, male, mate, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-14-x-linked", size=(w(1), 2.8), panels=2, aspect="equal",
        alt="Two pedigrees side by side, each over two generations labelled I and II. Squares are male, circles are"
            " female; a filled symbol is affected and a dotted circle is a carrier. Panel (a), X-linked recessive:"
            " row I is a carrier mother, a dotted circle, joined to an unaffected father, an open square; row II has"
            " four children, an affected son drawn as a filled square, an unaffected son, a carrier daughter drawn"
            " as a dotted circle, and an unaffected daughter. Only the son is affected. Panel (b), X-linked"
            " dominant: row I is an affected father, a filled square, joined to an unaffected mother, an open"
            " circle; row II has two daughters, both filled and affected, and two sons, both open and unaffected."
            " Every daughter of the affected father is affected and no son is.")
def x_linked(a, b):
    yI, yII = 4.4, 2.2

    # panel (a): X-linked recessive, carrier mother
    for y, r in ((yI, "I"), (yII, "II")):
        gen_label(a, 0.1, y, r)
    female(a, 1.3, yI, carrier=True)
    male(a, 2.6, yI)
    mate(a, 1.3, 2.6, yI)
    descent(a, 1.95, yI, [0.7, 1.9, 3.1, 4.3], yII)
    male(a, 0.7, yII, affected=True)
    male(a, 1.9, yII)
    female(a, 3.1, yII, carrier=True)
    female(a, 4.3, yII)
    a.caption = "X-linked recessive"

    # panel (b): X-linked dominant, affected father
    for y, r in ((yI, "I"), (yII, "II")):
        gen_label(b, 0.1, y, r)
    male(b, 1.3, yI, affected=True)
    female(b, 2.6, yI)
    mate(b, 1.3, 2.6, yI)
    descent(b, 1.95, yI, [0.7, 1.9, 3.1, 4.3], yII)
    female(b, 0.7, yII, affected=True)
    male(b, 1.9, yII)
    female(b, 3.1, yII, affected=True)
    male(b, 4.3, yII)
    b.caption = "X-linked dominant"
