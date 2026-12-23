"""G1, Chapter 2, fig:summary. The chapter in two panels. One trait: a monohybrid cross whose Punnett square gives

three to one. Two traits: a dihybrid cross whose square gives nine to three to three to one. Both ratios come from the
same rule, that the two alleles at each place separate and the places assort on their own.
"""

from _g1_02 import CODE, punnett, w  # noqa: F401
from bhb.figlib import figure


def _combine(a, b):
    r = "".join(sorted([a[0], b[0]], key=lambda ch: (ch.lower(), ch.islower())))
    y = "".join(sorted([a[1], b[1]], key=lambda ch: (ch.lower(), ch.islower())))
    return r + y


@figure("g1-02-summary", size=(w(1), 3.0), aspect="equal",
        alt="Two panels. The left panel, headed one trait, segregation, is a two by two Punnett square for R r crossed"
            " with R r; three of its four cells, the ones with at least one R, are shaded, and the caption reads three"
            " round to one wrinkled. The right panel, headed two traits, independent assortment, is a four by four"
            " Punnett square for R r Y y crossed with R r Y y; nine of its sixteen cells are shaded, and the caption"
            " reads nine to three to three to one. A line below both reads: one factor or two, Mendel's ratios come"
            " from alleles that separate and assort on their own.")
def summary(c):
    c.segment((4.7, 1.6), (4.7, 5.5), color="light", width=0.8)

    # left panel: one trait, segregation gives 3 : 1
    c.text((2.0, 5.3), "one trait: segregation", pos="center", size="footnotesize")
    punnett(c, x0=1.0, ytop=4.6, cell=1.0, top=["R", "r"], side=["R", "r"],
            contents=[["RR", "Rr"], ["Rr", "rr"]], shaded={(0, 0), (0, 1), (1, 0)})
    c.text((2.0, 2.2), "3 round : 1 wrinkled", pos="center", size="footnotesize", color="mutedtext")

    # right panel: two traits, independent assortment gives 9 : 3 : 3 : 1
    c.text((7.2, 5.3), "two traits: independent assortment", pos="center", size="footnotesize")
    gam = ["RY", "Ry", "rY", "ry"]
    contents, shaded = [], set()
    for i, s in enumerate(gam):
        row = []
        for j, t in enumerate(gam):
            g = _combine(t, s)
            row.append("")
            if "R" in g and "Y" in g:
                shaded.add((i, j))
        contents.append(row)
    punnett(c, x0=6.2, ytop=4.6, cell=0.5, top=gam, side=gam, contents=contents, shaded=shaded)
    c.text((7.2, 2.2), "9 : 3 : 3 : 1", pos="center", size="footnotesize", color="mutedtext")

    c.text((4.7, 1.1), "one factor or two, Mendel's ratios come from alleles that separate and assort",
           pos="center", size="footnotesize")
