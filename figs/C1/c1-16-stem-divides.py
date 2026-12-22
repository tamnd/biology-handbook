"""C1, Chapter 16, fig:stem-divides. One division of a stem cell, two fates: self-renewal and differentiation.
Schematic, not to scale."""

from bhb.figlib import figure

import _c1_16 as k

CODE = "C1"


@figure("c1-16-stem-divides", size=(4.4, 2.4), aspect="auto",
        alt="A stem cell in the middle divides into two. One daughter is drawn the same as the parent, labelled stays "
            "a stem cell, with a loop arrow for self-renewal. The other daughter starts to change, with a "
            "differentiation arrow to a short chain of cells that grow more specialised and end as one mature working "
            "cell.")
def stem_divides(c):
    parent = (-3.2, 0.0)
    k.cell(c, parent, 0.7, kind=k.STEM, seed=1)
    stem_d = (-0.9, 1.4)
    comm_d = (-0.9, -1.4)
    c.arrow((parent[0] + 0.6, 0.3), (stem_d[0] - 0.7, stem_d[1] - 0.2), color="ink", width=1.0)
    c.arrow((parent[0] + 0.6, -0.3), (comm_d[0] - 0.7, comm_d[1] + 0.2), color="ink", width=1.0)
    # the stem daughter renews
    k.cell(c, stem_d, 0.7, kind=k.STEM, seed=2)
    k.loop_arrow(c, (stem_d[0], stem_d[1] + 0.85), 0.5)
    c.text((stem_d[0] + 0.6, stem_d[1] + 1.05), "self-renewal", pos="right", color=k.STEM)
    c.text((stem_d[0] + 0.9, stem_d[1]), "stays a stem cell", pos="right")
    # the committed daughter differentiates down a chain to a mature cell
    chain = [(comm_d, k.COMMIT, 0.6), ((1.3, -1.4), k.COMMIT, 0.5), ((3.4, -1.4), k.MATURE, 0.45)]
    for i, (p, col, r) in enumerate(chain):
        k.cell(c, p, r, kind=col, seed=5 + i)
        if i:
            prev = chain[i - 1][0]
            c.arrow((prev[0] + chain[i - 1][2] + 0.1, prev[1]), (p[0] - r - 0.1, p[1]), color="ink", width=0.9)
    c.text((comm_d[0], comm_d[1] + 0.8), "differentiation", pos="above")
    c.text((3.4, -1.4 + 0.65), "mature cell", pos="above")
    c.text((0.0, -2.6), "it may also make two stem cells, or two that both differentiate;", pos="below",
           color="muted")
    c.text((0.0, -3.1), "what matters is that the reserve holds over time", pos="below", color="muted")
