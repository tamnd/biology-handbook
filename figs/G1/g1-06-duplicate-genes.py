"""G1, Chapter 6, fig:duplicate-genes. Shepherd's purse. Two genes, A and B, each carry an enzyme for the same step,

the one that shapes a triangular seed capsule. One working copy at either gene runs the step, so only the double
recessive a a b b gives the oval capsule. The dihybrid cross A a B b by A a B b splits fifteen triangular to one oval.
"""

from _g1_06 import CODE, GREEN, PALE, blob, combine, square, tag, w  # noqa: F401
from bhb.figlib import figure

_GAMETES = ["AB", "Ab", "aB", "ab"]


@figure("g1-06-duplicate-genes", size=(w(1), 3.4), aspect="equal",
        alt="On the left, a pathway with one step that builds a triangular capsule; two genes, A and B, both point at"
            " the same step, each labelled with an enzyme that does the same work. A note says one working copy at"
            " either gene is enough. On the right, a four by four Punnett square for A a B b crossed with A a B b, the"
            " sixteen cells labelled with their genotypes. The nine A B cells, the three A with b b cells and the three"
            " a a with B cells are all filled green and marked triangular, fifteen in all; the single a a b b cell is"
            " left pale and marked oval. Below, the counts read fifteen triangular to one oval.")
def duplicate_genes(c):
    # left: one step, two genes pointing at it
    x0, x1, y = 0.5, 2.3, 1.7
    blob(c, x0, y, r=0.24, fill="white", label=["start"])
    c.arrow((x0 + 0.3, y), (x1 - 0.34, y), color="muted", width=1.0)
    # the triangular capsule, the product of the step
    c.polygon([(x1, y + 0.3), (x1 - 0.26, y - 0.22), (x1 + 0.26, y - 0.22)], fill=GREEN, color="ink", width=1.0)
    c.text((x1, y - 0.5), "triangular", pos="below", size="footnotesize")
    # gene A above, gene B below, both feeding the one step
    xm = (x0 + x1) / 2
    c.text((xm, y + 1.2), "gene A: enzyme", pos="center", size="footnotesize", color="mutedtext")
    c.text((xm, y - 1.0), "gene B: same enzyme", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((xm, y + 1.0), (xm, y + 0.14), color="muted", width=0.9)
    c.arrow((xm, y - 0.8), (xm, y - 0.14), color="muted", width=0.9)
    c.text((xm, 0.2), "one copy at either gene is enough", pos="center", size="footnotesize", color="mutedtext")

    # right: the square
    contents, fills = [], {}
    for i, side in enumerate(_GAMETES):
        row = []
        for j, top in enumerate(_GAMETES):
            g = combine(top, side)
            row.append(g)
            if "A" in g[:2] or "B" in g[2:]:
                fills[(i, j)] = GREEN
            else:
                fills[(i, j)] = PALE
        contents.append(row)
    labels = [" ".join(gm) for gm in _GAMETES]
    square(c, x0=3.9, ytop=3.3, cell=0.58, top=labels, side=labels, contents=contents, fills=fills)
    c.text((5.1, 0.4), "15 triangular : 1 oval", pos="center", size="footnotesize", color="mutedtext")
