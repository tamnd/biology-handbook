"""M2, Chapter 12, fig:m2-12-borrowed-carbon. One marked carbon atom is put on, and it leaves again."""

from _m2_12 import carbon, chem, inch, row
from _m2_map import coin
from bhb.figlib import figure

PANELS = 3
S = 0.19


def unit(c, x, y, marks):
    """Carbon atoms from the left to the right, with the sulfur of its carrier at the right end."""
    at = row(c, x, y, marks, step=S, r=0.066, zig=0.05)
    return at


def carrier(c, p, side=1):
    q = (p[0] + side * 0.19, p[1])
    c.segment((p[0] + side * 0.066, p[1]), (q[0] - side * 0.05, q[1]), width=1.1)
    c.label(q, r"\mathrm{S}", pos="center")


@figure(
    "m2-12-borrowed-carbon",
    size=(5.3, 1.75),
    panels=PANELS,
    share=True,
    alt=(
        "Three panels. One: a full disc, the marked carbon of carbon dioxide, is joined with ATP to a piece of two grey carbon"
        " atoms on sulfur. Two: the piece now has three carbon atoms, two grey and one full; an arrow leads from it to the end"
        " of a growing chain on another sulfur. Three: the chain has two more grey carbon atoms, and the full disc has left it"
        " as carbon dioxide."
    ))
def borrowed(one, two, three):
    for c in (one, two, three):
        inch(c)
        c.path([(0, 0), (1.62, 1.35)], color=None)
    c = one
    carbon(c, (0.3, 0.95), True, 0.066)
    chem(c, (0.3, 1.18), "CO2", color="accent")
    at = unit(c, 0.72, 0.5, "00")
    carrier(c, at[-1])
    c.arrow((0.4, 0.86), (0.65, 0.6), color="accent", width=1.3)
    coin(c, (1.05, 0.98), 3, word="right")
    c.caption = "a carbon is put on"
    c = two
    at = unit(c, 0.3, 1.0, "100")
    carrier(c, at[-1])
    at = unit(c, 0.3, 0.32, "0000")
    carrier(c, at[-1])
    c.arrow((0.52, 0.86), (0.78, 0.47), color="ink", width=1.3)
    c.caption = "it meets the chain"
    c = three
    at = unit(c, 0.15, 0.32, "000000")
    carrier(c, at[-1])
    carbon(c, (1.05, 1.05), True, 0.066)
    chem(c, (1.33, 1.05), "CO2", color="accent")
    c.arrow((0.84, 0.5), (0.99, 0.92), color="accent", width=1.3)
    c.caption = "it leaves, two stay"
