"""F1, Chapter 5, fig:cell-volumes. Three cell volumes to carry, drawn to scale against a logarithmic volume axis in
femtolitres: Escherichia coli near one femtolitre, budding yeast near forty, a human cell near two thousand. Volumes
from Cell Biology by the Numbers [milo2015].
"""

import math

from _f1_05 import CODE, w  # noqa: F401
from math import log10, pi

from _f1_shapes import rod
from bhb.figlib import figure, tint


INCH = 14.0          # micrometres to the inch: the three cells have one scale


def ax(value):
    """The place of a volume in femtolitres on the axis: one inch for a factor of ten."""
    return log10(value)


def across(volume):
    """The diameter in inches of a ball of this volume in femtolitres."""
    return (6 * volume / pi) ** (1 / 3) / INCH


@figure("f1-05-cell-volumes", size=(w(0.85), 2.5), aspect="equal",
        alt="Three cells drawn to scale above a volume axis marked in femtolitres by powers of ten, from one to"
            " ten thousand. A small rod on the left is Escherichia coli at one femtolitre, the same as one cubic"
            " micrometre. A middle round cell is budding yeast at about forty femtolitres. A large round cell on"
            " the right is a human cell at about two thousand femtolitres, which is two picolitres. A note on"
            " the axis reads one femtolitre is one cubic micrometre. The cells grow from left to right by"
            " thousands, so a human cell holds a few thousand times the volume of a bacterium.")
def cell_volumes(c):
    # the unit of the canvas is one inch
    c.segment((-0.2, 0), (4.2, 0), color="muted", width=1.0, arrow="->")
    for p in range(5):
        c.segment((p, -0.04), (p, 0.04), color="muted", width=0.8)
        c.label((p, -0.05), rf"10^{{{p}}}", pos="below", size="footnotesize", color="mutedtext")
    c.text((4.2, -0.4), "\\strut volume / fL", pos="left", size="footnotesize", color="mutedtext", gap=0)
    c.text((-0.2, -0.4), "\\strut 1 fL = 1 cubic micrometre", pos="right", size="footnotesize", color="mutedtext", gap=0)
    # a rod of 2.1 by 0.85 micrometres holds about 1 fL
    cells = [(1.0, "E. coli", r"1\ \mathrm{fL}", 0.85 / INCH), (40.0, "yeast", r"40\ \mathrm{fL}", across(40)),
             (2000.0, "human cell", r"2000\ \mathrm{fL} = 2\ \mathrm{pL}", across(2000))]
    for volume, name, words, high in cells:
        x, y = ax(volume), 0.22 + high / 2
        if volume == 1.0:
            rod(c, x, y, 2.1 / INCH, high, fill=tint("accent", 0.9))
        else:
            c.circle((x, y), high / 2, color="ink", width=1.0, fill=tint("accent", 0.9))
        c.segment((x, 0.2), (x, 0.05), color="muted", width=0.6, dash="dotted")
        c.text((x, 0.22 + high + 0.13), "\\strut " + name, size="footnotesize")
        c.label((x, 0.22 + high + 0.31), "\\strut " + words, pos="center", size="footnotesize", color="ink")
