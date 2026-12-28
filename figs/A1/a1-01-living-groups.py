"""A1, Chapter 1, fig:a1-01-living-groups (07-what-counts-as-an-animal-across-scales.md). The living animals in five bundles
with the number of phyla in the Catalogue of Life of December 2026."""

from _a1_01 import CODE, fork, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
Y = [2.88, 2.44, 2.0, 1.52, 1.0, 0.35]
TIPS = [(["sponges"], "1"), (["comb jellies"], "1"), (["placozoans"], "1"), (["jellyfish, corals", "and their kin"], "1"),
        (["animals with a left", "and a right side"], "30"), (["choanoflagellates"], "")]


@figure("a1-01-living-groups", size=(W, H), aspect="equal",
        alt="A tree with six tips. Choanoflagellates lie outside a box named animals. In the box a fork with a question mark leads to"
            " sponges (1), comb jellies (1) and a branch that splits in placozoans (1), jellyfish and corals (1), and animals"
            " with a left and a right side (30).")
def living_groups(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.75, 0.66, W - 0.05, 3.42, 0.08, color="accent", width=0.9, fill=tint("accent", 0.9))
    e = 2.75
    inner = fork(c, 2.05, Y[2:5], e, stem=1.25, y=Y[3])
    root = fork(c, 1.25, [Y[0], Y[1], inner], [e, e, 1.25], stem=0.4, y=2.2)
    fork(c, 0.4, [root, Y[5]], [0.4, e], stem=0.1, y=1.3)
    c.circle((1.25, root), 0.13, color="ink", width=0.9, fill="white")
    c.text((1.25, root), "?")
    c.text((0.88, 3.2), "\\strut animals", pos="right", gap=0, color="accent")
    c.text((4.85, 3.2), "\\strut phyla", color="mutedtext")
    for y, (words, n) in zip(Y, TIPS):
        lines(c, e + 0.08, y + 0.0825 * (len(words) - 1), words, pos="right", gap=0)
        if n:
            c.text((4.85, y), "\\strut " + n)
