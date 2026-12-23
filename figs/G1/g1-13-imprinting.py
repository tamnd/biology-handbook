"""G1, Chapter 13, fig:imprinting. The mouse embryos of McGrath and Solter. An embryo with one set of chromosomes

from the mother and one from the father grows well. An embryo with two maternal sets, or two paternal sets, has the
right number of genes but fails. So the parent a gene comes from changes how it acts [@mcgrath1984].
"""

from _g1_13 import CODE, cross_mark, embryo, tick_mark, w  # noqa: F401
from bhb.figlib import figure

MOTHER = "signal"
FATHER = "water"


@figure("g1-13-imprinting", size=(w(0.95), 2.9), aspect="equal",
        alt="Three mouse embryos in a row, each a circle holding two sets of chromosomes. The left embryo has one set"
            " marked from the mother and one marked from the father; it is drawn whole and healthy with a tick. The"
            " middle embryo has two sets both marked from the mother; it is drawn small and failing with a cross. The"
            " right embryo has two sets both marked from the father; it is also small and failing with a cross. A"
            " label reads: a full double set is not enough; the embryo needs one set from each parent.")
def imprinting(c):
    embryo(c, 2.0, 3.6, 1.0, [(MOTHER, "m"), (FATHER, "f")])
    tick_mark(c, 2.0, 2.0, s=0.26)
    c.text((2.0, 1.45), "one from each parent", pos="below", size="footnotesize", color="mutedtext")
    c.text((2.0, 4.8), "mother + father", pos="above", size="footnotesize", color="mutedtext")

    embryo(c, 5.5, 3.5, 0.6, [(MOTHER, "m"), (MOTHER, "m")])
    cross_mark(c, 5.5, 2.0, s=0.26, color="accent")
    c.text((5.5, 1.45), "two from the mother", pos="below", size="footnotesize", color="mutedtext")
    c.text((5.5, 4.8), "mother + mother", pos="above", size="footnotesize", color="mutedtext")

    embryo(c, 8.6, 3.5, 0.6, [(FATHER, "f"), (FATHER, "f")])
    cross_mark(c, 8.6, 2.0, s=0.26, color="accent")
    c.text((8.6, 1.45), "two from the father", pos="below", size="footnotesize", color="mutedtext")
    c.text((8.6, 4.8), "father + father", pos="above", size="footnotesize", color="mutedtext")

    c.text((5.3, 0.6), "a full double set is not enough;", pos="center", size="footnotesize")
    c.text((5.3, 0.2), "the embryo needs one set from each parent", pos="center", size="footnotesize")
