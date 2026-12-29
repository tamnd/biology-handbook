"""L1, Chapter 13, fig:l1-13-opening-plate (index.md). A tropical forest with many kinds of tree beside a cool one with few."""

from _l1_13 import CODE, lines, tree, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.0
G = 0.62        # the ground
# kind, place, height
HOT = [("buttress", 0.56, 1.92), ("column", 1.08, 1.5), ("umbrella", 1.72, 1.7), ("tiers", 2.38, 1.55)]
LOW = [("palm", 0.80, 0.98), ("small", 0.23, 0.55), ("round", 1.38, 0.95), ("broad", 2.04, 0.78), ("cone", 2.68, 0.72)]
COOL = [("cone", 3.37, 1.62), ("broad", 3.80, 1.25), ("cone", 4.16, 1.72), ("broad", 4.55, 1.35), ("cone", 4.93, 1.42)]


@figure("l1-13-opening-plate", size=(W, H), aspect="equal",
        alt="Two drawings of a forest from the side. Left, a tropical forest: nine trees, each with a crown of another shape, among them a palm, an umbrella and a tall column. Right, a cool forest: five trees of only two"
            " shapes, pointed and round. Words below the left forest: Barro Colorado, Panama, 299 kinds in 50 hectares. Words below the right one: Žofín, Czech Republic, 12 kinds in 25 hectares.")
def plate(c):
    c.view(0, W, 0, H)
    for x0, x1 in ((0.02, 2.9), (3.0, W - 0.02)):
        c.segment((x0, G), (x1, G), color="ink", width=1.0)
    for one in (HOT, LOW, COOL):
        for kind, x, s in one:
            tree(c, kind, x, G, s)
    c.text((1.45, 2.82), "\\strut tropical forest", color="mutedtext")
    c.text((4.1, 2.82), "\\strut cool forest", color="mutedtext")
    lines(c, 1.45, 0.42, ["Barro Colorado, Panama:", "299 kinds in 50 hectares"])
    lines(c, 4.1, 0.42, ["Žofín, Czech Republic:", "12 kinds in 25 hectares"])
