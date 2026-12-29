"""F7, Chapter 10, fig:f7-10-way-round. Two rings of one size and three gels that tell more and more.

The ring is made up: a carrier of 3,000 letters with a gene of 1,200. Enzyme A cuts the carrier 1,000 letters before the gene.
Enzyme B cuts the carrier 300 letters before the gene, and the gene 200 letters after its start."""

from _f7_10 import BLUE, CODE, ORANGE, at, bow, card, gel, gene, head, inch, lines, say  # noqa: F401
from bhb.figlib import figure

CARRIER, GENE, B0, B1, INNER, OUTER = 3000, 1200, 300, 200, 400, 100
FULL = CARRIER + GENE
right = B0 + B1
wrong = B0 + GENE - B1
copy = OUTER + INNER
CUTS = ([CARRIER], [FULL], [FULL])
TWO = ([CARRIER], [FULL - right, right], [FULL - wrong, wrong])
COPY = ([], [copy], [])


@figure(
    "f7-10-way-round",
    size=(5.29, 3.6),
    alt=(
        "Left, two rings of 4,200 letters. In ring R the blue gene points with the clock and its cut B lies near its start, 500 letters from the other cut B. In ring T the gene points against the clock and the cuts B lie 1,300 letters apart. "
        "Right, three gels with a ladder and the lanes E, R and T. Cut A: E at 3,000, R and T both at 4,200. Cut B: E at 3,000, R at 3,700 and 500, T at 2,900 and 1,300. Copy: only R has a band, at 500."
    ))
def way_round(c):
    inch(c, 5.29, 3.6)

    def deg(n):
        return 360 * n / FULL - 51.4

    for name, y, s in (("R", 2.68, 1), ("T", 0.9, -1)):
        x, r = 0.92, 0.56
        bow(c, x, y, r, 0, 360, width=2.2)
        a0, a1 = deg(0), deg(GENE)
        gene(c, x, y, r, *((a0, a1) if s > 0 else (a1, a0)), 0.15, BLUE)
        cuts = [("A", -1000), ("B", -B0), ("B", B1 if s > 0 else GENE - B1)]
        for word, n in cuts:
            u, v = at(x, y, r - 0.13, deg(n)), at(x, y, r + 0.15, deg(n))
            c.segment(u, v, width=1.3)
            say(c, *at(x, y, r + 0.24, deg(n)), word)
        # the two primers of the third gel: one in the carrier, one in the gene
        i = INNER if s > 0 else GENE - INNER
        for u, v in ((-OUTER - 260, -OUTER + 60), (i + s * 60, i - s * 260)):
            c.arrow(at(x, y, r - 0.22, deg(u)), at(x, y, r - 0.22, deg(v)), color=ORANGE, width=1.5)
        head(c, x, y - 0.16, name)
    # gels
    top, h = 3.02, 2.5
    gels = (("cut A", CUTS, True, 2.28), ("cut B", TWO, False, 3.3), ("copy", COPY, False, 4.32))
    for word, lanes, names, x in gels:
        xs = gel(c, x, top - h, 0.9, h, lanes, names)
        say(c, x + 0.45, top + 0.36, word)
        for k, t in zip(xs[1:], ("E", "R", "T"), strict=True):
            say(c, k, top + 0.11, t)
    say(c, 3.75, 0.3, "letters in each piece; short pieces run lower")
