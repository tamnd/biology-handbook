"""G1, Chapter 13, fig:outside-mendels-rules-across-scales. The patterns outside Mendel's rules, seen at four scales.

At the molecule, a gene sits on a loop of organelle DNA or carries a parent-of-origin mark. At the cell, the egg
gives the cytoplasm and the sperm does not. At the organism, the phenotype follows the mother. At the population, a
selfish element spreads. Every pattern has a direction that Mendel's rules lack.
"""

import math

from _g1_13 import CODE, MITO, snail, tag, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import tint


@figure("g1-13-outside-mendels-rules-across-scales", size=(w(1), 3.6), aspect="equal",
        alt="A ladder of four levels, drawn from bottom to top. The lowest level, the molecule, shows a small loop of"
            " organelle DNA and a gene with a small tag on it, labelled the gene or its mark. The next level, the"
            " cell, shows a large egg full of cytoplasm beside a tiny sperm, labelled which cell gives the cytoplasm."
            " The next level, the organism, shows a snail whose shell coils the way its mother's genotype sets,"
            " labelled the phenotype that follows the mother. The top level, the population, shows many mice with a"
            " driving allele spreading through them, labelled a selfish element spreading. A brace on the right reads:"
            " a direction Mendel's rules lack, read at each scale.")
def across_scales(c):
    def label(x, y, title, detail):
        c.text((x, y + 0.22), title, pos="right", size="footnotesize")
        c.text((x, y - 0.22), detail, pos="right", size="footnotesize", color="mutedtext")

    # level 1: the molecule, a loop of organelle DNA and a tagged gene
    loop = [(1.5 + 0.28 * math.cos(math.radians(t)), 0.9 + 0.17 * math.sin(math.radians(t)))
            for t in range(0, 360, 30)]
    c.spline(loop, color=MITO, width=1.1, closed=True)
    tag(c, 2.4, 0.9, s=0.17)
    label(3.1, 0.9, "the molecule", "the gene or its mark")

    # level 2: the cell, a large egg and a tiny sperm
    c.circle((1.6, 2.7), 0.42, color="ink", width=1.1, fill="white")
    for k in range(6):
        a = k * 2.399963
        rad = 0.3 * math.sqrt((k + 0.5) / 6)
        c.circle((1.6 + rad * math.cos(a), 2.7 + rad * math.sin(a)), 0.05, color="ink", width=0.6, fill=MITO)
    c.circle((2.3, 2.7), 0.09, color="ink", width=0.9, fill="white")
    c.spline([(2.4, 2.7), (2.8, 2.82), (3.0, 2.6)], color="ink", width=0.7)
    label(3.3, 2.7, "the cell", "which cell gives the cytoplasm")

    # level 3: the organism, a snail coiling as its mother sets
    snail(c, 1.8, 4.6, s=0.3, left=False, fill="white")
    label(3.1, 4.6, "the organism", "the phenotype that follows the mother")

    # level 4: the population, mice with a driving allele spreading
    for k in range(6):
        cx = 1.0 + 0.7 * k
        driven = k >= 2
        c.circle((cx, 6.4), 0.2, color="ink", width=1.0, fill=tint("accent", 0.4) if driven else "white")
    label(5.4, 6.4, "the population", "a selfish element spreading")

    c.brace((8.9, 0.4), (8.9, 6.9), "a direction Mendel's rules lack, read at each scale", math=False)
