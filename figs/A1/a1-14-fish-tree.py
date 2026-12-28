"""A1, Chapter 14, fig:a1-14-fish-tree (03-the-word-fish.md). The word "fish" on the tree of the vertebrates."""

from _a1_14 import CODE, bar, flat, line, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.6
TOP = 2.33
XS = [0.72, 1.53, 2.36, 3.18, 3.97, 4.93]
NAMES = [["lampreys,", "hagfish"], ["sharks,", "rays"], ["ray-finned", "fishes"], ["coelacanths"], ["lungfishes"], ["tetrapods"]]
ANIMALS = [("lamprey", 0.68), ("shark", 0.7), ("salmon", 0.68), ("coelacanth", 0.68), ("lungfish", 0.68), ("cow", 0.58)]
NODES = [0.42, 0.77, 1.12, 1.45, 1.75]       # the heights of the forks, from the base


@figure("a1-14-fish-tree", size=(W, H), aspect="equal",
        alt="A tree with six tips, time from bottom to top: lampreys and hagfish, sharks and rays, ray-finned fishes with a salmon, coelacanths, lungfishes, and tetrapods with a cow. The"
            " lungfishes and the tetrapods meet last. A bracket with the word fish stands above the first five tips. Filled bars mark new traits: backbone at the base, jaws, a skeleton of"
            " bone, one bone at the base of the limb, limbs with digits. Dates at three forks read 450, 427 and 412 million years ago.")
def fish_tree(c):
    c.view(0, W, 0, H)
    for x, names, (a, s) in zip(XS, NAMES, ANIMALS, strict=True):
        say(c, x, TOP + (0.29 if len(names) > 1 else 0.2), names)
        flat(c, a, x, TOP + (0.46 if a != "cow" else 0.42), s)
    a, b, y = XS[0] - 0.36, XS[4] + 0.38, 3.2
    line(c, (a, y - 0.09), (a, y), (b, y), (b, y - 0.09), width=1.6, color="accent")
    say(c, (a + b) / 2, y + 0.15, "\\textbf{fish}")
    # from the last fork down to the base
    right, up = XS[5], TOP
    joins = []
    for k in range(5):
        x, y = XS[4 - k], NODES[4 - k]
        line(c, (x, TOP), (x, y), (right, y), (right, up))
        right, up = (x + right) / 2, y
        joins.append((right, y))
    line(c, (right, up), (right, 0.06))
    bar(c, right, 0.24)
    say(c, right + 0.17, 0.24, "backbone", pos="right")
    for (x, y), n, dy in zip(joins[3::-1], ["jaws", "skeleton of bone", "one bone at the base of the limb"], (0.17, 0.17, 0.16), strict=False):
        bar(c, x, y - dy)
        say(c, x + 0.17, y - dy, n, pos="right")
    bar(c, XS[5], 2.07)
    say(c, XS[5] - 0.13, 2.15, ["limbs with", "digits"], pos="left")
    for (x, y), n in zip(joins[:3], ("412", "427", "450"), strict=True):
        c.circle((x, y), 0.04, fill="white", color="ink", width=1.2, n=24)
        say(c, x - 0.12, y - 0.12, n, pos="left", color="mutedtext")
    c.arrow((0.12, 0.3), (0.12, TOP), color="muted", width=1.1)
    say(c, 0.02, 0.19, "time", pos="right", color="mutedtext")
    say(c, W - 0.03, 0.24, "dates in millions of years ago", pos="left", color="mutedtext")
