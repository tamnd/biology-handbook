"""E1, Chapter 13, fig:e1-13-read-a-tree (01-the-hippopotamus-and-the-whale.md). The order of the branches follows Nikaido and
others 1999, ref nikaido1999. The lengths of the lines show the order of the events and not the years."""

from _e1_13 import animal, caterpillar, ringed, say, squared, time_arrow, w
from bhb.figlib import figure

W, H = w(1), 3.55
XS = [0.95, 1.84, 2.73, 3.60, 4.47]
TOP, SLOPE = 2.38, 1.08


@figure("e1-13-read-a-tree", size=(W, H), aspect="equal",
        alt="A tree of five living mammals. The tips at the top are camel, pig, cow, hippopotamus and whale, each with a "
            "small drawing. An arrow at the left shows time from the past at the bottom to today at the top. From the "
            "root at the bottom the camel line leaves first, then the pig line, then the cow line, and last the lines of "
            "the hippopotamus and the whale part at the youngest node. Labels point to a tip, a branch, a node and the "
            "root. The node of the hippopotamus and the whale is marked with a ring, and the older node that joins the "
            "pig is marked with a square.")
def read_a_tree(c):
    c.view(0, W, 0, H)
    nodes = caterpillar(c, XS, TOP, SLOPE, stem=0.34)
    for x, name, words, size in zip(XS, ("camel", "pig", "cow", "hippo", "whale"),
                                    ("camel", "pig", "cow", "hippopotamus", "whale"), (0.70, 0.72, 0.74, 0.76, 0.76), strict=True):
        animal(c, name, x, TOP + 0.36, size)
        say(c, x, TOP + 0.16, words)
    ringed(c, nodes[-1])
    squared(c, nodes[1])

    def back(y):
        return XS[-1] - (TOP - y) / SLOPE
    for y, at, words in ((TOP - 0.05, back(TOP - 0.05), "tip"), (TOP - 0.29, back(TOP - 0.29), "branch"),
                         (nodes[-1][1] - 0.03, nodes[-1][0] + 0.06, "node"), (nodes[0][1] - 0.20, nodes[0][0], "root")):
        c.segment((at + 0.05, y), (at + 0.30, y), color="muted", width=0.8)
        say(c, at + 0.31, y, words, pos="right")
    time_arrow(c, (0.30, 0.30), (0.30, TOP), "time", "right", at=(0.33, 1.35))
    say(c, 0.02, TOP + 0.16, "today", pos="right", color="mutedtext")
    say(c, 0.02, 0.13, "past", pos="right", color="mutedtext")
