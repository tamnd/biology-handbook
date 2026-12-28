"""A1, Chapter 16, fig:a1-16-volume-tree (notes.md). One tree for the ten strangers; dashed lines mark places where
studies disagree. The lengths of the lines have no meaning."""

from _a1_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.2
TIPS = ["A~~sponge", "B~~comb jelly", "C~~anemone", "D~~sea slug", "E~~fan worm", "F~~roundworm", "G~~water bear", "H~~barnacle",
        "I~~sea cucumber", "J~~sea squirt"]
XT = 3.55


@figure("a1-16-volume-tree", size=(W, H), aspect="equal",
        alt="A tree with ten tips. At the root a fork with a question mark has three branches: A sponge, B comb jelly"
            " and all others. Of these C anemone leaves first. The rest is in three groups: D sea slug and E fan worm;"
            " F roundworm, G water bear and H barnacle; I sea cucumber and J sea squirt. The branches of A, B and G are"
            " dashed, for studies disagree, and all others are thick, for good reasons.")
def volume_tree(c):
    c.view(0, W, 0, H)
    y = [3.02 - 0.312 * k for k in range(10)]
    for k, words in enumerate(TIPS):
        c.text((XT + 0.08, y[k]), "\\strut " + words, pos="right")

    def go(*pts, unsure=False):
        c.path(pts, color="accent" if unsure else "ink", width=1.3 if unsure else 1.9, dash="dashed" if unsure else "solid")

    # the skin shedders: the water bear stands between two neighbours
    f = (y[5] + y[7]) / 2
    go((2.5, f), (2.5, y[5]), (XT, y[5]))
    go((2.5, f), (2.5, y[7]), (XT, y[7]))
    go((2.5, f), (XT, y[6]), unsure=True) if f != y[6] else go((2.5, f), (XT, f), unsure=True)
    # snail and segmented worm
    m = (y[3] + y[4]) / 2
    go((2.5, m), (2.5, y[3]), (XT, y[3]))
    go((2.5, m), (2.5, y[4]), (XT, y[4]))
    d = (y[8] + y[9]) / 2
    go((2.5, d), (2.5, y[8]), (XT, y[8]))
    go((2.5, d), (2.5, y[9]), (XT, y[9]))
    p = (m + f) / 2                       # the first two groups are nearer to each other
    go((1.95, p), (1.95, m), (2.5, m))
    go((1.95, p), (1.95, f), (2.5, f))
    b = (p + d) / 2
    go((1.45, b), (1.45, p), (1.95, p))
    go((1.45, b), (1.45, d), (2.5, d))
    n = (y[2] + b) / 2
    go((0.95, n), (0.95, y[2]), (XT, y[2]))
    go((0.95, n), (0.95, b), (1.45, b))
    r = y[1] - 0.45
    go((0.42, r), (0.42, y[0]), (XT, y[0]), unsure=True)
    go((0.42, r), (0.62, r), (0.62, y[1]), (XT, y[1]), unsure=True)
    go((0.42, r), (0.42, n), (0.95, n))
    go((0.12, r), (0.42, r))
    c.text((0.27, r + 0.16), "\\textbf{?}", color="accent")
    c.text((2.95, f + 0.14), "\\textbf{?}", color="accent")
    c.segment((0.1, 0.38), (0.45, 0.38), color="ink", width=1.9)
    c.text((0.52, 0.38), "\\strut good reasons", pos="right")
    c.segment((0.1, 0.16), (0.45, 0.16), color="accent", width=1.3, dash="dashed")
    c.text((0.52, 0.16), "\\strut studies disagree", pos="right")
