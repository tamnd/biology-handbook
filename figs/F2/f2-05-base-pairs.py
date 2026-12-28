"""F2, Chapter 5, fig:base-pairs. The two base pairs of DNA drawn flat: adenine with thymine across two hydrogen
bonds, guanine with cytosine across three. The ends of each dotted bond are marked N or O."""

from _f2_05 import CODE, DNA, w
from bhb.figlib import figure, tint


def pair(c, x, left, right, bonds, title):
    """A pair with its middle at x, in inches. The bases with two rings (A and G) are the larger plates."""
    for s, letter, long in ((-1, left, 0.85), (1, right, 0.68)):
        a, b = sorted((x + s * 0.27, x + s * (0.27 + long)))
        c.rounded_rect(a, -0.48, b, 0.48, 0.09, color=DNA, width=1.0, fill=tint(DNA, 0.82))
        c.text((x + s * (0.27 + 0.62 * long), 0), letter)
    n = len(bonds)
    for k, (a, b) in enumerate(bonds):
        y = ((n - 1) / 2 - k) * 0.3
        c.segment((x - 0.27, y), (x + 0.27, y), color="accent", width=1.6, dash="dotted")
        c.text((x - 0.37, y), a)
        c.text((x + 0.37, y), b)
    c.text((x, -0.55), title, pos="below")


@figure("f2-05-base-pairs", size=(w(0.95), 1.5),
        alt="Two base pairs drawn as flat shapes. On the left, adenine faces thymine, joined across the middle by two"
            " dotted lines, each a hydrogen bond. On the right, guanine faces cytosine, joined by three dotted lines."
            " The donor and acceptor atoms at the ends of each dotted line are marked as nitrogen or oxygen. A label"
            " notes two bonds for A to T and three bonds for G to C.")
def base_pairs(c):
    pair(c, 0, "A", "T", [("N", "O"), ("N", "N")], "A\u2013T: 2 hydrogen bonds")
    pair(c, 2.75, "G", "C", [("O", "N"), ("N", "N"), ("N", "O")], "G\u2013C: 3 hydrogen bonds")
