"""G1, Chapter 5, fig:abo. The four ABO blood groups, each as a red blood cell carrying its antigens, with the

genotypes that give it. The I-A allele adds the A antigen, I-B adds the B antigen, and i adds none. A and B are
codominant: in group AB both antigens sit on the cell together [@landsteiner1901; @bernstein1924].
"""

from _g1_05 import CODE, blood_cell, w  # noqa: F401
from bhb.figlib import figure

GROUPS = [
    ("A", dict(a=True), [r"I^{A}I^{A}", r"I^{A}i"]),
    ("B", dict(b=True), [r"I^{B}I^{B}", r"I^{B}i"]),
    ("AB", dict(a=True, b=True), [r"I^{A}I^{B}"]),
    ("O", dict(), [r"ii"]),
]


@figure("g1-05-abo", size=(w(1), 2.7), aspect="equal",
        alt="Four columns, one for each ABO blood group. Each column shows a red blood cell at the top and its"
            " genotypes below. Group A has A antigens drawn as small squares on the cell, from genotype I-A I-A or"
            " I-A i. Group B has B antigens drawn as small triangles, from I-B I-B or I-B i. Group AB carries both"
            " squares and triangles together, from I-A I-B. Group O carries no antigen, from i i. A line reads: in"
            " AB both antigens show, so the alleles are codominant.")
def abo(c):
    xs = [1.9, 4.4, 6.9, 9.4]
    for x, (name, anti, genos) in zip(xs, GROUPS):
        c.text((x, 6.0), f"group {name}", pos="center", size="footnotesize")
        blood_cell(c, x, 4.7, r=0.5, **anti)
        for k, g in enumerate(genos):
            c.text((x, 3.2 - 0.55 * k), g, pos="center", size="footnotesize", math=True, color="mutedtext")
    c.text((5.65, 1.75), "In AB both antigens show: the alleles are codominant.",
           pos="center", size="footnotesize", color="ink")
