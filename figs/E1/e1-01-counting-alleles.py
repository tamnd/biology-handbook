"""E1, Chapter 1, fig:e1-01-counting-alleles. Ten moths and their twenty alleles, an example with made-up numbers: seven
CC, two Cc and one cc, so four of twenty alleles are c. Our own drawing."""

from _e1_01 import CODE, moth, w  # noqa: F401
from bhb.figlib import figure, tint

GROUPS = [(7, (0, 0), 3), (2, (0, 1), 2), (1, (1, 1), 0)]          # moths, the two alleles (1 is c), spots on a wing


@figure("e1-01-counting-alleles", size=(w(0.95), 2.45),
        alt="Ten moths in two rows of five, each with two dots under it. Seven moths have three pale spots on each fore"
            " wing and two open dots. Two moths have two spots on each fore wing, one open dot and one filled dot. One"
            " moth has no spots and two filled dots. On the right a key says that an open dot is allele C, 16 of 20,"
            " and a filled dot is allele c, 4 of 20.")
def counting_alleles(c):
    flat = [(al, sp) for n, al, sp in GROUPS for _ in range(n)]
    for k, (alleles, spots) in enumerate(flat):
        x, y = 1.55 * (k % 5), -2.05 * (k // 5)
        moth(c, x, y, s=0.62, fill=tint("ink", 0.62), spots=spots)
        for d, a in zip((-0.2, 0.2), alleles):
            c.circle((x + d, y - 0.75), 0.13, color="accent" if a else "ink", width=0.9,
                     fill="accent" if a else "white")
    for y, a, t in ((-0.55, 0, ["allele C", "16 of 20"]), (-2.0, 1, ["allele c", "4 of 20"])):
        c.circle((7.75, y), 0.16, color="accent" if a else "ink", width=0.9, fill="accent" if a else "white")
        c.text((8.05, y + 0.22), t[0], pos="right")
        c.text((8.05, y - 0.28), t[1], pos="right")
