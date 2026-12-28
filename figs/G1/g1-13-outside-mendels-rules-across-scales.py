"""G1, Chapter 13, fig:outside-mendels-rules-across-scales. The patterns outside Mendel's rules, seen at four scales.

At the molecule, a gene sits on a loop of organelle DNA or carries a parent-of-origin mark. At the cell, the egg
gives the cytoplasm and the sperm does not. At the organism, the phenotype follows the mother. At the population, a
selfish element spreads. Every pattern has a direction that Mendel's rules lack.
"""

import math

from _g1_13 import CODE, MITO, egg, snail, sperm, tag, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import tint

LABEL = 4.2          # the left edge of the words


def mouse(c, x, y, fill):
    """A small mouse seen from the side: a body, an ear, an eye and a tail."""
    c.spline([(x - 0.32, y - 0.06), (x - 0.5, y + 0.02), (x - 0.62, y - 0.1)], color="ink", width=0.8)
    c.spline([(x - 0.34, y - 0.1), (x - 0.22, y + 0.14), (x + 0.08, y + 0.15), (x + 0.4, y - 0.08), (x + 0.1, y - 0.16),
              (x - 0.2, y - 0.17)], color="ink", width=1.0, closed=True, fill=fill)
    c.circle((x + 0.13, y + 0.15), 0.08, color="ink", width=0.8, fill=fill)
    c.circle((x + 0.25, y + 0.01), 0.02, color="ink", width=0.8, fill="ink")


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
    loop = [(1.5 + 0.45 * math.cos(math.radians(t)), 0.9 + 0.27 * math.sin(math.radians(t)))
            for t in range(0, 360, 30)]
    c.spline(loop, color=MITO, width=1.1, closed=True)
    tag(c, 2.9, 0.9, s=0.24)
    label(LABEL, 0.9, "the molecule", "the gene or its mark")

    # level 2: the cell, a large egg and a tiny sperm
    egg(c, 1.5, 2.7, 0.62, MITO, n=9)
    sperm(c, 2.75, 2.7, 0.55, MITO, left=True)
    label(LABEL, 2.7, "the cell", "which cell gives the cytoplasm")

    # level 3: the organism, a snail coiling as its mother sets
    snail(c, 2.1, 4.6, s=0.62, left=False)
    label(LABEL, 4.6, "the organism", "the phenotype that follows the mother")

    # level 4: the population, mice with a driving allele spreading
    for k in range(6):
        mouse(c, 0.75 + 1.3 * (k % 3), 6.68 - 0.62 * (k // 3), tint("accent", 0.4) if k >= 2 else "white")
    label(LABEL, 6.4, "the population", "a selfish element spreading")

    c.brace((9.3, 6.9), (9.3, 0.4), "", math=False)
    for k, line in enumerate(("a direction", "Mendel's rules lack,", "read at each scale")):
        c.text((9.65, 4.05 - 0.4 * k), line, pos="right", size="footnotesize")
