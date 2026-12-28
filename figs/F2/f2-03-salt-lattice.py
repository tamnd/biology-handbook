"""F2, Chapter 3, fig:salt-lattice. A small block of the salt lattice: each ion gripped by six of the opposite sign."""

from _f2_03 import w
from bhb.figlib import figure, tint

A = 0.88                    # inches between neighbours in a layer
DX, DY = 0.4, 0.27          # offset of the back layer, to suggest depth
RPLUS, RMINUS = 0.13, 0.2


def node(i, j, layer):
    return (i * A + layer * DX, j * A + layer * DY)


@figure("f2-03-salt-lattice", size=(w(0.8), 2.6),
        alt="A cube built of small balls in a checkerboard of two kinds. Smaller balls marked with a plus sign and"
            " larger balls marked with a minus sign sit at the corners of a repeating grid, so that every plus ball"
            " has minus balls as its nearest neighbours above, below and to each side, and the other way round. Light"
            " lines join the nearest neighbours to show the regular packing.")
def salt_lattice(c):
    n = 3
    spots = [(i, j, layer) for layer in (1, 0) for i in range(n) for j in range(n)]
    # the lines that join nearest neighbours
    for i, j, layer in spots:
        for step in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
            end = (i + step[0], j + step[1], layer + step[2])
            if end in spots:
                c.segment(node(i, j, layer), node(*end), color="muted", width=0.5)
    # the ions, back layer first
    for i, j, layer in spots:
        plus = (i + j + layer) % 2 == 0
        c.circle(node(i, j, layer), RPLUS if plus else RMINUS, color="ink", width=0.6 if layer else 0.9,
                 fill=tint("ink", 0.7 if layer else 0.88))
        c.label(node(i, j, layer), "+" if plus else "-", pos="center")
    c.text((A + DX / 2, -0.25), "one grid, not single pairs", pos="below")
