"""L1, Chapter 13, fig:l1-13-mother-tree (05-enemies-near-the-mother-tree.md). What enemies near a tree do to its seedlings, in four steps. The panels match mech:l1-13-mother-tree."""

from _l1_13 import CODE, beetle, seedling, tree, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
W = 1.25            # the width of a panel in its own units
NEAR = [0.50, 0.61, 0.72, 0.83]
FAR = [1.02, 1.16]


def parent(p):
    p.view(0, W, -0.1, 1.25)
    p.segment((0.02, 0), (W - 0.02, 0), color="ink", width=0.9)
    tree(p, "buttress", 0.33, 0, 1.2)


@figure("l1-13-mother-tree", size=(w(1), 1.95), panels=4, cols=4, aspect="equal",
        alt="Four panels with the same tall tree at the left edge. Panel a, seeds fall: four seeds lie near the tree and two far from it. Panel b, enemies gather: small beetles sit on the ground near the tree and none far from it. Panel c, near ones"
            " die: three of the four seedlings near the tree hang and are dead, and the two far ones stand. Panel d, others fill the place: near the tree a young tree of another shape grows, and far from it one of the same kind.")
def mother(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        parent(p)
    for p in (p1, p2):
        for x in NEAR + FAR:
            p.circle((x, 0.03), 0.026, fill="ink", color="ink", width=0.4)
    p1.caption = "seeds fall"
    for k, x in enumerate((0.44, 0.56, 0.68, 0.80)):
        beetle(p2, x, 0.13 + 0.09 * (k % 2), 0.13, angle=(-20, 200, 15, 170)[k])
    p2.caption = "enemies gather"
    for k, x in enumerate(NEAR):
        seedling(p3, x, 0, 0.17 if k != 2 else 0.22, dead=k != 2)
    for x in FAR:
        seedling(p3, x, 0, 0.24)
    p3.caption = "near ones die"
    tree(p4, "tiers", 0.70, 0, 0.5)
    tree(p4, "buttress", 1.06, 0, 0.5)
    p4.caption = "others fill in"
