"""F3, Chapter 16, fig:biology-tools. The same tools at the scale of biology: a protein and a cell of metabolites."""

from _f3_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels. The left panel, labelled name a protein, shows a long chain cut by scissors into several short"
       " peptides, each peptide carried to a mass spectrometer that reads a row of lines, one line for each peptide"
       " mass, labelled a peptide mass fingerprint matched to a database. The right panel, labelled name a"
       " metabolite, shows a cell releasing many small molecules into a column that separates them into a row of"
       " peaks over time, each peak then weighed by a mass spectrometer, labelled separate then weigh thousands of"
       " small molecules. A caption reads the same tools scale up: cut and weigh a protein, separate and weigh a"
       " cell full of metabolites.")


@figure("f3-16-biology-tools", size=(w(0.95), 3.3), aspect="auto", alt=ALT)
def biology_tools(c):
    # a divider between the two panels
    c.segment((6.0, 0.3), (6.0, 3.0), color="light", width=0.8)
    c.text((3.0, 3.0), "name a protein", pos="center", size="footnotesize", color="protein")
    c.text((9.0, 3.0), "name a metabolite", pos="center", size="footnotesize", color="signal")

    # left: a long chain cut into peptides, then weighed
    chain = [(0.5, 2.2), (0.9, 2.45), (1.3, 2.2), (1.7, 2.45), (2.1, 2.2), (2.5, 2.45), (2.9, 2.2)]
    c.path(chain, color="protein", width=1.2)
    for cx in (1.1, 1.9, 2.7):
        c.segment((cx, 2.55), (cx, 2.1), color="accent", width=0.7, dash="dashed")
    c.text((1.7, 1.85), "cut into peptides", pos="center", size="scriptsize", color="mutedtext")
    c.arrow((1.7, 1.6), (1.7, 1.25), color="ink", width=0.8)
    # the row of peptide-mass lines
    y = 0.7
    c.path([(0.6, y), (2.9, y)], color="ink", width=0.6, arrow="->")
    for dx, h in ((0.2, 0.4), (0.6, 0.5), (1.0, 0.35), (1.4, 0.45), (1.8, 0.3), (2.1, 0.4)):
        c.segment((0.6 + dx, y), (0.6 + dx, y + h), color="ink", width=0.9)
    c.text((1.7, 0.35), "a peptide mass fingerprint, matched to a database", pos="center",
           size="scriptsize", color="ink")

    # right: a cell releasing small molecules into a column, then weighed
    c.circle((7.0, 2.3), 0.4, color="water", width=1.0)
    for px, py in ((7.4, 2.5), (7.5, 2.3), (7.45, 2.1), (7.6, 2.4)):
        c.circle((px, py), 0.05, color="signal", width=0.6, fill="signal")
    c.arrow((7.7, 2.3), (8.2, 2.3), color="ink", width=0.8)
    # a column producing a row of peaks over time
    c.path([(8.4, 2.55), (8.4, 2.05), (8.7, 2.05), (8.7, 2.55)], color="muted", width=0.9)
    c.arrow((8.9, 2.3), (9.3, 2.3), color="ink", width=0.8)
    yy = 1.0
    c.path([(9.5, yy), (11.9, yy)], color="ink", width=0.6, arrow="->")
    c.label((11.9, yy), r"\text{time}", pos="below", size="scriptsize", gap=2)
    for px, h in ((0.2, 0.6), (0.8, 0.8), (1.4, 0.5), (2.0, 0.7)):
        c.spline([(9.6 + px - 0.12, yy), (9.6 + px, yy + h), (9.6 + px + 0.12, yy)], color="ink", width=0.9)
    c.text((9.0, 0.35), "separate then weigh thousands of small molecules", pos="center",
           size="scriptsize", color="ink")

    c.text((6.0, 0.05),
           "the same tools scale up: cut and weigh a protein, separate and weigh a cell full of metabolites",
           pos="center", size="scriptsize", color="ink")
