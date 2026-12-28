"""A1, Chapter 4, fig:a1-04-fork (06-two-trees-for-one-question.md). The two trees for the first fork of the animals: sponges
first or comb jellies first. The length of the lines has no meaning."""

from _a1_04 import CODE, ORDERS, fork_tree, w  # noqa: F401
from bhb.figlib import figure

PANELS = 2
W, H = 2.55, 2.2


@figure("a1-04-fork", size=(w(1), 2.6), panels=PANELS, cols=2,
        alt="Two trees with the same five tips. In tree a the sponges part from all others at the first fork, in tree b the comb"
            " jellies. A question mark stands at the first fork of each tree. The rest is the same.")
def fork(a, b):
    for c, key in ((a, "a"), (b, "b")):
        c.view(0, W, 0, H)
        forks, _ = fork_tree(c, ORDERS[key], 0.1, 1.38, 1.98, 0.43)
        x, y = forks[0]
        c.circle((x, y), 0.115, color="accent", width=1.1, fill="white", n=32)
        c.text((x, y), "\\strut ?", color="accent")
    a.caption = "sponges first"
    b.caption = "comb jellies first"
