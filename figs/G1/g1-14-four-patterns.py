"""G1, Chapter 14, fig:four-patterns. One short pedigree for each of the four single-gene patterns, set side by side
so the signatures can be compared: autosomal dominant (the trait in every generation, both sexes), autosomal
recessive (an affected child of two unaffected parents), X-linked recessive (a carrier mother, affected sons), and
X-linked dominant (an affected father, every daughter affected and no son).
"""

from _g1_14 import CODE, descent, female, gen_label, male, mate, w  # noqa: F401
from bhb.figlib import figure

yI, yII = 3.0, 1.1


def couple(c, father, mother, kids):
    """A one-mating pedigree: father and mother in row I, the children in row II. Each of father, mother and a kid
    is (sex, kw)."""
    gen_label(c, 0.15, yI, "I")
    gen_label(c, 0.15, yII, "II")
    fx, mx = 1.3, 2.5
    (male if father[0] == "m" else female)(c, fx, yI, **father[1])
    (male if mother[0] == "m" else female)(c, mx, yI, **mother[1])
    mate(c, fx, mx, yI)
    xs = [0.9, 2.1, 3.3][:len(kids)]
    descent(c, 1.9, yI, xs, yII)
    for x, (sex, kw) in zip(xs, kids):
        (male if sex == "m" else female)(c, x, yII, **kw)


@figure("g1-14-four-patterns", size=(w(1), 3.4), panels=4, cols=2, aspect="equal",
        alt="Four short pedigrees in a two by two grid, one for each single-gene pattern, each over two generations"
            " labelled I and II. Squares are male, circles are female; a filled symbol is affected and a dotted"
            " symbol is a carrier. Panel (a), autosomal dominant: an affected father and an unaffected mother, with"
            " three children of whom two are affected, the trait in both generations and in both sexes. Panel (b),"
            " autosomal recessive: two unaffected parents with three children of whom one, a son, is affected, so"
            " the trait skips from the parents. Panel (c), X-linked recessive: a carrier mother and an unaffected"
            " father, with an affected son, a carrier daughter and an unaffected son. Panel (d), X-linked dominant:"
            " an affected father and an unaffected mother, with two daughters both affected and a son unaffected, so"
            " every daughter of the affected father is affected and no son is.")
def four_patterns(a, b, c, d):
    couple(a, ("m", {"affected": True}), ("f", {}),
           [("f", {"affected": True}), ("m", {}), ("m", {"affected": True})])
    a.caption = "autosomal dominant"
    couple(b, ("m", {}), ("f", {}),
           [("f", {}), ("m", {"affected": True}), ("f", {})])
    b.caption = "autosomal recessive"
    couple(c, ("f", {"carrier": True}), ("m", {}),
           [("m", {"affected": True}), ("f", {"carrier": True}), ("m", {})])
    c.caption = "X-linked recessive"
    couple(d, ("m", {"affected": True}), ("f", {}),
           [("f", {"affected": True}), ("m", {}), ("f", {"affected": True})])
    d.caption = "X-linked dominant"
