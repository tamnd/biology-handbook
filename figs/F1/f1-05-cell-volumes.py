"""F1, Chapter 5, fig:cell-volumes. Three cell volumes to carry, drawn to scale against a logarithmic volume axis in
femtolitres: Escherichia coli near one femtolitre, budding yeast near forty, a human cell near two thousand. Volumes
from Cell Biology by the Numbers [milo2015].
"""

import math

from _f1_05 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

X0, X1 = 1.0, 11.0
LO, HI = 1.0, 1e4


def ax(value):
    f = (math.log10(value) - math.log10(LO)) / (math.log10(HI) - math.log10(LO))
    return X0 + f * (X1 - X0)


@figure("f1-05-cell-volumes", size=(w(0.85), 3.0), aspect="auto",
        alt="Three cells drawn to scale against a volume axis marked in femtolitres by powers of ten, from one to ten"
            " thousand. A small rod on the left is Escherichia coli at one femtolitre, the same as one cubic"
            " micrometre. A middle round cell is budding yeast at about forty femtolitres. A large round cell on the"
            " right is a human cell at about two thousand femtolitres, which is two picolitres. A note reads one"
            " femtolitre is one cubic micrometre. The cells grow from left to right by thousands, so a human cell"
            " holds a few thousand times the volume of a bacterium.")
def cell_volumes(c):
    ybase = 0.75
    # axis
    c.segment((X0 - 0.4, ybase), (X1 + 0.4, ybase), color="muted", width=1.0, arrow="->")
    for p in range(5):
        v = 10.0 ** p
        x = ax(v)
        c.segment((x, ybase - 0.08), (x, ybase + 0.08), color="muted", width=0.8)
        c.label((x, ybase - 0.14), rf"10^{{{p}}}", pos="below", size="footnotesize", color="mutedtext")
    c.text((X1 + 0.4, ybase - 0.5), "volume / fL", pos="left", size="footnotesize", color="mutedtext")

    cy = 2.1

    # E. coli, a small rod at 1 fL
    xe = ax(1.0)
    c.rounded_rect(xe - 0.18, cy - 0.07, xe + 0.18, cy + 0.07, 0.07, color="ink", width=1.0, fill=tint("accent", 0.9))
    c.segment((xe, cy - 0.16), (xe, ybase + 0.1), color="muted", width=0.5, dash="dotted")
    c.text((xe, cy + 0.3), "E. coli", pos="center", size="footnotesize")
    c.label((xe, cy + 0.62), r"1\ \mathrm{fL}", pos="center", size="footnotesize", color="ink")

    # yeast, a round cell at 40 fL
    xy = ax(40.0)
    c.circle((xy, cy), 0.34, color="ink", width=1.0, fill=tint("accent", 0.9))
    c.segment((xy, cy - 0.34), (xy, ybase + 0.1), color="muted", width=0.5, dash="dotted")
    c.text((xy, cy + 0.6), "yeast", pos="center", size="footnotesize")
    c.label((xy, cy + 0.92), r"40\ \mathrm{fL}", pos="center", size="footnotesize", color="ink")

    # human cell, a large round cell at 2000 fL
    xh = ax(2000.0)
    c.circle((xh, cy + 0.35), 0.95, color="ink", width=1.1, fill=tint("accent", 0.9))
    c.segment((xh, cy - 0.6), (xh, ybase + 0.1), color="muted", width=0.5, dash="dotted")
    c.text((xh, cy + 1.5), "human cell", pos="center", size="footnotesize")
    c.label((xh, cy + 1.82), r"2000\ \mathrm{fL} = 2\ \mathrm{pL}", pos="center", size="footnotesize", color="ink")

    c.text((X0 + 0.2, 0.15), r"1 fL = 1 cubic micrometre", pos="right", size="footnotesize", color="mutedtext")
