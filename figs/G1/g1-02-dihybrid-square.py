"""G1, Chapter 2, fig:dihybrid-square. The four by four Punnett square for R r Y y crossed with R r Y y. Each parent

makes four kinds of sex cell, so the square has sixteen cells. The nine cells that are round and yellow are shaded, and
the whole square sorts into the ratio nine round yellow, three round green, three wrinkled yellow, one wrinkled green.
"""

from _g1_02 import CODE, GROUPS, group_of, punnett, w  # noqa: F401
from bhb.figlib import figure


def _combine(a, b):
    """Join two sex cells such as R Y and r y into a four-letter genotype, capital allele first at each place."""
    r = "".join(sorted([a[0], b[0]], key=lambda ch: (ch.lower(), ch.islower())))
    y = "".join(sorted([a[1], b[1]], key=lambda ch: (ch.lower(), ch.islower())))
    return r + y


_GAMETES = ["RY", "Ry", "rY", "ry"]


@figure("g1-02-dihybrid-square", size=(w(1.0), 3.3), aspect="equal",
        alt="A four by four Punnett square for R r Y y crossed with R r Y y. The top and the side are each labelled"
            " with the four sex cells R Y, R y, r Y and r y. The sixteen cells hold the genotypes that result. The nine"
            " cells that carry at least one R and one Y, the round yellow seeds, are shaded in the accent colour. Below"
            " the square the counts read nine round yellow, three round green, three wrinkled yellow, one wrinkled"
            " green.")
def dihybrid_square(c):
    contents, tones = [], {}
    for i, side in enumerate(_GAMETES):
        row = []
        for j, top in enumerate(_GAMETES):
            g = _combine(top, side)
            row.append(g)
            tones[(i, j)] = GROUPS[group_of(g)][1]
        contents.append(row)
    punnett(c, x0=1.15, ytop=3.15, cell=0.66, top=_GAMETES, side=_GAMETES,
            contents=contents, tones=tones)
    for k, (n, (name, fill)) in enumerate(zip((9, 3, 3, 1), GROUPS)):
        y = 2.68 - 0.44 * k
        c.polygon([(4.2, y - 0.1), (4.4, y - 0.1), (4.4, y + 0.1), (4.2, y + 0.1)], fill=fill, color="ink", width=0.8)
        c.text((4.5, y), f"{n} {name}", pos="right", size="footnotesize")
