"""E1, Chapter 13, fig:e1-13-summary (summary.md). Read, find and trust a tree. The votes come from data/E1/hippo-whale-genes."""

from _e1_13 import SHADE, animal, caterpillar, ringed, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.2
VOTES = [("hippo and whale", 39), ("pig and hippo", 16), ("pig and whale", 10)]


@figure("e1-13-summary", size=(W, H), aspect="equal",
        alt="Three panels. Read: a tree of pig, cow, hippo and whale, with a ring at the node of hippo and whale and a "
            "shaded clade around these two. Find: bars for the votes of 3,184 places in DNA, 39 for hippo and whale, 16 "
            "for pig and hippo, 10 for pig and whale. Trust: a list of three tests, namely repeated samples, other genes,"
            " and other kinds of traits.")
def summary(c):
    c.view(0, W, 0, H)
    edges = [(0.02, 1.80), (1.92, 3.56), (3.68, W - 0.02)]
    for (x0, x1), head in zip(edges, ("Read", "Find", "Trust"), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        c.text(((x0 + x1) / 2, H - 0.17), r"\strut\textbf{" + head + "}")
    xs, top = [0.27, 0.68, 1.09, 1.52], 1.32
    c.rounded_rect(xs[2] - 0.21, top - 0.32, xs[3] + 0.23, top + 0.56, 0.08, color=None, width=0, fill=SHADE)
    nodes = caterpillar(c, xs, top, 1.55, stem=0.14)
    for x, n, s in zip(xs, ("pig", "cow", "hippo", "whale"), (0.35, 0.35, 0.35, 0.35), strict=True):
        animal(c, n, x, top + 0.29, s)
        say(c, x, top + 0.13, n)
    ringed(c, nodes[-1])
    x0, x1 = edges[1]
    unit = 1.15 / 39
    for k, (n, v) in enumerate(VOTES):
        y = 1.70 - 0.46 * k
        say(c, x0 + 0.10, y, n, pos="right")
        c.polygon([(x0 + 0.155, y - 0.25), (x0 + 0.155 + unit * v, y - 0.25), (x0 + 0.155 + unit * v, y - 0.11), (x0 + 0.155, y - 0.11)],
                  fill="accent" if k == 0 else tint("muted", 0.4), color=None, width=0)
        say(c, x0 + 0.18 + unit * v, y - 0.18, str(v), pos="right")
    say(c, (x0 + x1) / 2, 0.21, "votes of 3,184 places")
    x0, x1 = edges[2]
    for k, (one, two) in enumerate((("repeated", "samples"), ("other", "genes"), ("other kinds", "of traits"))):
        y = 1.66 - 0.54 * k
        c.path([(x0 + 0.12, y - 0.08), (x0 + 0.19, y - 0.17), (x0 + 0.33, y + 0.05)], color="accent", width=2.2)
        say(c, x0 + 0.44, y, one, pos="right")
        say(c, x0 + 0.44, y - 0.17, two, pos="right")
