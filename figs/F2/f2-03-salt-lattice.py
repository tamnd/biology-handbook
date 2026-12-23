"""F2, Chapter 3, fig:salt-lattice. A small block of the salt lattice: each ion gripped by six of the opposite sign."""

from _f2_03 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

A = 0.8                     # spacing of the grid
DX, DY = 0.34, 0.30         # offset of the back layer, to suggest depth
RPLUS, RMINUS = 0.14, 0.2


def node(i, j, layer):
    return (i * A + layer * DX, j * A + layer * DY)


@figure("f2-03-salt-lattice", size=(w(0.8), 2.6), aspect="auto",
        alt="A cube built of small balls in a checkerboard of two kinds. Smaller balls marked with a plus sign and"
            " larger balls marked with a minus sign sit at the corners of a repeating grid, so that every plus ball"
            " has minus balls as its nearest neighbours above, below and to each side, and the other way round. Light"
            " lines join the nearest neighbours to show the regular packing.")
def salt_lattice(c):
    n = 3
    # the lines that join nearest neighbours
    for layer in (1, 0):
        for i in range(n):
            for j in range(n):
                if i + 1 < n:
                    c.segment(node(i, j, layer), node(i + 1, j, layer), color="light", width=0.4)
                if j + 1 < n:
                    c.segment(node(i, j, layer), node(i, j + 1, layer), color="light", width=0.4)
                c.segment(node(i, j, 0), node(i, j, 1), color="light", width=0.4)
    # the ions, back layer first
    for layer in (1, 0):
        for i in range(n):
            for j in range(n):
                plus = (i + j + layer) % 2 == 0
                p = node(i, j, layer)
                r = RPLUS if plus else RMINUS
                k = 0.7 if layer else 0.85
                c.circle(p, r, color="ink", width=0.8 if layer == 0 else 0.6, fill=tint("ink", k))
                c.label(p, "+" if plus else r"-", pos="center", size="footnotesize")
    c.text((0.9, -0.55), "one grid, not single pairs", pos="center", size="footnotesize", color="mutedtext")
