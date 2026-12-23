"""G1, Chapter 6, fig:genes-that-act-together-across-scales. One chain of steps, read at four scales. At the molecule

a gene makes an enzyme that runs one step; those steps join into a pathway; the pathway sets the phenotype, so a
dihybrid cross gives a modified ratio; and a blocked step shows up in a family as an affected child of unaffected
parents. It is the same chain of steps at every scale.
"""

from _g1_06 import CODE, PURPLE, tag, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-06-genes-that-act-together-across-scales", size=(w(1), 3.5), aspect="equal",
        alt="A ladder of four levels, drawn from bottom to top. The lowest level, the molecule, shows a small gene tag"
            " feeding a single enzyme that carries one reaction arrow, labelled one gene, one enzyme, one step. The"
            " next level, the pathway, shows three steps in a row with a gene at each, labelled a chain of steps. The"
            " next level, the organism, shows a four by four square with some cells merged into one colour, labelled"
            " the ratio you count. The top level, the family, shows a small pedigree with a shaded child from two"
            " unshaded parents, labelled a blocked step in a person. A brace on the right says one chain of steps,"
            " read at four scales.")
def genes_that_act_together_across_scales(c):
    def label(x, y, title, detail):
        c.text((x, y + 0.24), title, pos="right", size="footnotesize")
        c.text((x, y - 0.24), detail, pos="right", size="footnotesize", color="mutedtext")

    # level 1: the molecule, one gene makes one enzyme that runs one step
    tag(c, 1.5, 0.9, s=0.2)
    c.arrow((1.75, 0.9), (2.05, 0.9), color="muted", width=0.8)
    c.circle((2.3, 0.9), 0.16, color="ink", width=1.0, fill="accent")
    c.arrow((2.5, 0.9), (2.95, 0.9), color="muted", width=0.9)
    label(3.3, 0.9, "the molecule", "one gene, one enzyme, one step")

    # level 2: the pathway, three steps in a row with a gene at each
    xs = [1.4, 2.1, 2.8, 3.5]
    for x in xs:
        c.circle((x, 2.7), 0.09, color="ink", width=0.9, fill="white")
    for k in range(3):
        c.arrow((xs[k] + 0.12, 2.7), (xs[k + 1] - 0.12, 2.7), color="muted", width=0.8)
        tag(c, (xs[k] + xs[k + 1]) / 2, 3.0, s=0.09)
    label(4.0, 2.7, "the pathway", "a chain of steps")

    # level 3: the organism, a four by four square with some cells merged into one colour
    cell, gx, gy = 0.17, 1.35, 4.9
    merged = {(i, j) for i in range(3) for j in range(3)}  # a block of nine fused cells
    for i in range(4):
        for j in range(4):
            if (i, j) in merged:
                c.polygon([(gx + j * cell, gy - i * cell), (gx + (j + 1) * cell, gy - i * cell),
                           (gx + (j + 1) * cell, gy - (i + 1) * cell), (gx + j * cell, gy - (i + 1) * cell)],
                          fill=PURPLE, color="white", width=0.5)
    for k in range(5):
        c.segment((gx, gy - k * cell), (gx + 4 * cell, gy - k * cell), color="muted", width=0.6)
        c.segment((gx + k * cell, gy), (gx + k * cell, gy - 4 * cell), color="muted", width=0.6)
    label(2.5, 4.5, "the organism", "the ratio you count")

    # level 4: the family, a shaded child of two unshaded parents
    fx, mx, cy = 1.4, 2.1, 6.1
    pty = 6.5
    c.polygon([(fx - 0.14, pty - 0.14), (fx + 0.14, pty - 0.14), (fx + 0.14, pty + 0.14), (fx - 0.14, pty + 0.14)],
              fill="white", color="ink", width=1.0)
    c.circle((mx, pty), 0.14, color="ink", width=1.0, fill="white")
    c.segment((fx + 0.14, pty), (mx - 0.14, pty), color="muted", width=0.9)
    c.segment(((fx + mx) / 2, pty), ((fx + mx) / 2, cy + 0.16), color="muted", width=0.9)
    c.circle(((fx + mx) / 2, cy), 0.14, color="ink", width=1.0, fill="ink")
    label(2.6, 6.3, "the family", "a blocked step in a person")

    c.brace((8.8, 0.4), (8.8, 6.8), "one chain of steps, read at four scales", math=False)
