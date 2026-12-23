"""F3, Chapter 3, fig:across-scales. One functional group reaches across every scale of the body. The phosphate group
is a fraction of a nanometre across, but it sets what ATP does, which sets what a cell can spend, which sets what the
whole body can do. Sizes are rough and span many orders of magnitude.
"""

from _f3_03 import GROUPS, w  # noqa: F401
from bhb.figlib import figure

ORANGE = GROUPS["phosphate group"]

STOPS = [
    (1.0, 0.18, "the group", "a phosphate", "a tenth of a nanometre"),
    (4.0, 0.34, "the molecule", "ATP", "about a nanometre"),
    (7.0, 0.70, "the cell", "spends ATP", "about ten micrometres"),
    (10.0, 1.05, "the body", "runs on ATP", "about a metre"),
]


@figure("f3-03-across-scales", size=(w(0.95), 2.7), aspect="auto",
        alt="A path with four stops, left to right, each a growing orange circle, showing one functional group"
            " reaching across scales. The group, a phosphate, about a tenth of a nanometre. The molecule, ATP, about"
            " a nanometre. The cell, which spends ATP, about ten micrometres. The body, which runs on ATP, about a"
            " metre. The circles grow from left to right to show the change in size.")
def across_scales(c):
    c.path([(0.3, 0), (10.9, 0)], color="muted", width=1.2, arrow="->")
    for x, r, name, detail, size in STOPS:
        c.circle((x, 0), r, fill=None, color=ORANGE, width=1.3)
        c.text((x, 1.4), name, pos="above", size="footnotesize", color=ORANGE)
        c.text((x, 1.08), detail, pos="above", size="footnotesize")
        c.text((x, -0.5), size, pos="below", size="footnotesize", color="mutedtext")
