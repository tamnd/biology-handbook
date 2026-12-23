"""G1, Chapter 10, fig:yeast-tetrads. The three classes of unordered tetrad from a cross of two genes, A/a and B/b.
The parental ditype has only the two parental kinds of spore, the non-parental ditype has only the two recombinant
kinds, and the tetratype has all four kinds, one of each.
"""

from _g1_10 import CODE, four_spore_cluster, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-10-yeast-tetrads", size=(w(1), 3.1), aspect="equal",
        alt="Three round asci in a row, each holding four spores. In each spore an upper dot stands for gene A, filled"
            " for the A allele and open for the a allele, and a lower small square stands for gene B, filled for B and"
            " open for b. The first ascus, the parental ditype, has two spores that are A with B and two that are a"
            " with b, written two AB and two ab. The second ascus, the non-parental ditype, has two spores that are A"
            " with b and two that are a with B, written two Ab and two aB. The third ascus, the tetratype, has one of"
            " each of the four kinds, written AB, ab, Ab, aB. A small legend shows the dot for gene A and the square"
            " for gene B.")
def yeast_tetrads(c):
    y = 3.7
    four_spore_cluster(c, 2.0, y, "AAaa", "BBbb")
    four_spore_cluster(c, 5.3, y, "AAaa", "bbBB")
    four_spore_cluster(c, 8.6, y, "AaAa", "BbbB")
    labels = [
        (2.0, ["parental ditype (PD)", "2 AB : 2 ab"]),
        (5.3, ["non-parental ditype (NPD)", "2 Ab : 2 aB"]),
        (8.6, ["tetratype (TT)", "AB : ab : Ab : aB"]),
    ]
    for x, (name, geno) in labels:
        c.text((x, y - 1.15), name, pos="center", size="footnotesize")
        c.text((x, y - 1.55), geno, pos="center", size="footnotesize", color="mutedtext")
    # legend
    lx, ly = 1.2, 1.1
    c.circle((lx, ly), 0.08, color="ink", width=0.8, fill="accent")
    c.text((lx + 0.2, ly), "gene A (filled = A, open = a)", pos="right", size="footnotesize", color="mutedtext")
    c.rounded_rect(5.0 - 0.07, ly - 0.08, 5.0 + 0.07, ly + 0.08, 0.03, color="ink", width=0.8, fill="ink")
    c.text((5.0 + 0.2, ly), "gene B (filled = B, open = b)", pos="right", size="footnotesize", color="mutedtext")
