"""E1, Chapter 13, fig:e1-13-ladder-and-tree (09-trees-wrong-ideas.md). The ladder and the tree that replaces it. The two dates are
those of Scally and others 2012, ref scally2012; the oldest node has no date here."""

from _e1_13 import line, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.85
TOP, YEAR = 2.36, 0.13


@figure("e1-13-ladder-and-tree", size=(W, H), aspect="equal",
        alt="Two panels. In panel a four names stand on the steps of a ladder: macaque at the bottom, then gorilla, "
            "chimpanzee and human at the top. The ladder is crossed out. In panel b the same four names stand side by "
            "side at the tips of a tree. Chimpanzee and human meet at the youngest node, about 6 million years ago, "
            "gorilla joins at about 10 million years, and macaque joins at the oldest node. All four tips are at the same"
            " height, today.")
def ladder_and_tree(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.10, "(a)", pos="right")
    say(c, 1.82, H - 0.10, "(b)", pos="right")
    lo, hi = 0.18, 0.70
    wood = tint("ink", 0.45)
    for x in (lo, hi):
        c.segment((x, 0.12), (x, 2.44), color=wood, width=3.2)
    for k, n in enumerate(("macaque", "gorilla", "chimpanzee", "human")):
        y = 0.44 + 0.56 * k
        c.segment((lo, y), (hi, y), color=wood, width=2.6)
        say(c, hi + 0.10, y, n, pos="right")
    for p, q in (((0.08, 0.30), (0.80, 2.30)), ((0.08, 2.30), (0.80, 0.30))):
        line(c, p, q, color="accent", width=3.0)
    xs = [2.12, 2.72, 3.22, 3.80]
    y6, y10, y0 = TOP - 6 * YEAR, TOP - 10 * YEAR, 0.42
    a = (xs[2] + xs[3]) / 2
    b = (xs[1] + a) / 2
    r = (xs[0] + b) / 2
    for y, words in ((y6, ("about 6 million", "years ago")), (y10, ("about 10 million", "years ago"))):
        c.segment((a if y == y6 else b, y), (4.24, y), color=tint("muted", 0.2), width=0.9, dash="dashed")
        say(c, 4.27, y + 0.085, words[0], pos="right", color="mutedtext")
        say(c, 4.27, y - 0.085, words[1], pos="right", color="mutedtext")
    for p in ([(xs[2], TOP), (xs[2], y6), (xs[3], y6), (xs[3], TOP)], [(xs[1], TOP), (xs[1], y10), (b, y10), (a, y10), (a, y6)],
              [(xs[0], TOP), (xs[0], y0), (b, y0), (b, y10)], [(r, y0), (r, 0.16)]):
        c.path(p, color="ink", width=1.5)
    for x, y in ((a, y6), (b, y10), (r, y0)):
        c.circle((x, y), 0.045, fill="ink", color=None)
    for x, n in zip(xs, ("macaque", "gorilla", "human", "chimpanzee"), strict=True):
        say(c, x, TOP + 0.13, n)
    say(c, 4.27, TOP + 0.13, "today", pos="right", color="mutedtext")
