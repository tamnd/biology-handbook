"""G1, Chapter 9, fig:opening-plate. A trihybrid carries three genes on one pair of homologous chromosomes. In

meiosis a crossover can fall in the first interval, the second, or both. The eight kinds of gamete that result are the
eight phenotypic classes of a three-point test cross: the two parental kinds are the most common and the two
double-crossover kinds the rarest.
"""

from _g1_09 import CODE, MUT, WILD, chrom, scissors, w  # noqa: F401
from bhb.figlib import figure


GAMETES = [
    ((True, True, True), "most"),
    ((False, False, False), "most"),
    ((True, False, False), None),
    ((False, True, True), None),
    ((True, True, False), None),
    ((False, False, True), None),
    ((True, False, True), "rarest"),
    ((False, True, False), "rarest"),
]


@figure("g1-09-opening-plate", size=(w(1), 3.2), aspect="auto",
        alt="At the top, one pair of homologous chromosomes drawn as two long bars, close together. The upper bar"
            " carries three filled dots, the three mutant alleles; the lower bar carries three open dots, the three"
            " wild-type alleles. Two small crosses mark where a crossover can fall: one in the interval between the"
            " first and second genes, one between the second and third. An arrow points down to a row of eight short"
            " chromosomes, the eight kinds of gamete. The first two, with all dots filled or all open, are labelled"
            " most common. The next four each have one or two dots swapped. The last two, where only the middle dot"
            " differs from a parental chromosome, are labelled rarest. A line reads eight kinds of gamete from one"
            " pair of chromosomes.")
def opening_plate(c):
    # the bivalent: two homologues with three loci, and two crossover marks
    xs_top = chrom(c, 3.2, 8.8, 6.3, (True, True, True))
    xs_bot = chrom(c, 3.2, 8.8, 5.7, (False, False, False))
    mid1 = (xs_top[0] + xs_top[1]) / 2
    mid2 = (xs_top[1] + xs_top[2]) / 2
    scissors(c, mid1, 6.0)
    scissors(c, mid2, 6.0)
    c.text((3.0, 6.3), "mutant", pos="left", size="footnotesize", color="mutedtext")
    c.text((3.0, 5.7), "wild", pos="left", size="footnotesize", color="mutedtext")
    c.text((xs_top[2] + 0.9, 6.0), "two homologues", pos="right", size="footnotesize", color="mutedtext")

    # arrow down
    c.segment((6.0, 5.3), (6.0, 4.5), color="muted", width=1.1, arrow="->")

    # the eight gametes
    xs = [0.9 + 1.42 * k for k in range(8)]
    y = 3.2
    for x, (states, tagword) in zip(xs, GAMETES):
        chrom(c, x - 0.55, x + 0.55, y, states, r=0.09, width=1.4)
        if tagword == "most":
            c.text((x, y + 0.42), "most", pos="above", size="footnotesize", color="mutedtext")
        elif tagword == "rarest":
            c.text((x, y - 0.4), "rarest", pos="below", size="footnotesize", color="accent")
    c.text((6.0, 1.9), "eight kinds of gamete from one pair of chromosomes", pos="center", size="footnotesize")
