"""G1, Chapter 2, fig:two-factors. The three genotypes for seed shape: the homozygotes RR and rr, and the

heterozygote Rr. Because R is dominant, both RR and Rr bear round seeds, and only rr bears wrinkled.
"""

from _g1_02 import CODE, allele_pair, seed_plant, w  # noqa: F401
from bhb.figlib import figure, tint

DOM = tint("accent", 0.5)

PLANTS = [
    (2.0, "R", "R", "round", "RR", "homozygous", DOM),
    (6.0, "R", "r", "round", "Rr", "heterozygous", DOM),
    (10.0, "r", "r", "wrinkled", "rr", "homozygous", "white"),
]


@figure("g1-02-two-factors", size=(w(0.92), 3.0), aspect="equal",
        alt="Three pea plants in a row, each with a pair of allele tags above it. The left plant has the tags R"
            " R and bears round seeds; it is marked homozygous. The middle plant has the tags R r and also bears"
            " round seeds; it is marked heterozygous. The right plant has the tags r r and bears wrinkled seeds;"
            " it is marked homozygous. A line at the top reads: one allele from each parent.")
def two_factors(c):
    for x, left, right, kind, geno, zyg, fill in PLANTS:
        allele_pair(c, x, 3.9, left, right, s=0.24)
        seed_plant(c, x, 1.4, kind=kind, fill=fill, h=0.95)
        c.text((x, 1.2), kind, pos="below", size="footnotesize", color="mutedtext")
        c.text((x, 0.5), zyg, pos="below", size="footnotesize")
    c.text((6.0, 4.7), "one allele from each parent", pos="above", size="footnotesize", color="mutedtext")
