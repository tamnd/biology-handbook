"""F7, Chapter 9, fig:f7-09-whose-dna. Where the sequences of the old bone stood in the tree, and the test without bone."""

from _f7_09 import CODE, NEW, OLD, gel, inch, lines, say, tube  # noqa: F401
from bhb.figlib import figure, tint


@figure(
    "f7-09-whose-dna",
    size=(5.33, 3.25),
    alt=(
        "Left, a family tree with crocodiles, birds, mouse and human. A dashed branch between crocodiles and birds is "
        "marked: a dinosaur should stand here. An arrow beside the human branch is marked: the sequences stood here. Right, "
        "two rows of tubes. Bone plus primers gives a band. Human nuclear DNA plus the same primers gives a band too, of "
        "nearly the same letters."
    ))
def whose(c):
    inch(c)
    # the tree: root on the left, tips on the right
    tip, y = 1.3, {"crocodiles": 2.45, "dino": 1.95, "birds": 1.45, "mouse": 0.8, "human": 0.35}
    up, down = (0.4, 2.075), (0.62, 0.575)
    root = (0.1, 1.325)
    c.segment((-0.06, root[1]), root, width=1.4)
    c.segment((root[0], up[1]), (root[0], down[1]), width=1.4)
    c.segment((root[0], up[1]), up, width=1.4)
    c.segment((root[0], down[1]), down, width=1.4)
    c.segment((up[0], y["crocodiles"]), (up[0], 1.7), width=1.4)
    c.segment((up[0], y["crocodiles"]), (tip, y["crocodiles"]), width=1.4)
    c.segment((up[0], 1.7), (0.75, 1.7), width=1.4)
    c.segment((0.75, y["birds"]), (0.75, 1.7), width=1.4)
    c.segment((0.75, 1.7), (0.75, y["dino"]), color=OLD, width=1.4, dash="dashed")
    c.segment((0.75, y["dino"]), (1.1, y["dino"]), color=OLD, width=1.4, dash="dashed")
    c.segment((0.75, y["birds"]), (tip, y["birds"]), width=1.4)
    c.segment((down[0], y["mouse"]), (down[0], y["human"]), width=1.4)
    for k in ("mouse", "human"):
        c.segment((down[0], y[k]), (tip, y[k]), width=1.4)
    for k in ("crocodiles", "birds", "mouse", "human"):
        say(c, tip + 0.06, y[k], k, pos="right", gap=0)
    lines(c, (1.16, y["dino"]), "a dinosaur should|stand here", pos="right", align="left", gap=0, color=OLD)
    c.arrow((1.0, -0.06), (1.0, y["human"] - 0.06), color=NEW, width=1.4)
    say(c, 1.0, -0.19, "the sequences stood here", color=NEW)
    # the test
    for v, words in ((1.8, "old bone"), (-0.02, "human nuclear DNA")):
        tube(c, 2.92, v, 0.72, liquid=tint("muted", 0.8))
        c.arrow((3.2, v + 0.36), (3.72, v + 0.36), width=1.2)
        gel(c, 3.86, v - 0.02, 0.5, 0.78, (0.95,), at=0.4)
        say(c, 2.72, v + 0.98, words, pos="right", gap=0)
    for v in (1.8, -0.02):
        for dx, dy in ((-0.05, 0.3), (0.05, 0.22), (0.0, 0.38)):
            c.segment((2.92 + dx - 0.035, v + dy), (2.92 + dx + 0.035, v + dy + 0.01), color=NEW, width=1.6)
    lines(c, (3.54, 1.44), "the same primers,|nearly the same letters", color=NEW)
