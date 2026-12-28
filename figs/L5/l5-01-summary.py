"""L5, Chapter 1, fig:l5-01-summary (summary.md). The chapter on one page: the six steps on the way to the tree, and what you take
and what you leave."""

import _l5_01 as d
from _l5_01 import BLUE, BROWN, CODE, GREEN, RED, boxed, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.95
STEPS = ["question", "place", "permission", "sky", "a person", "back"]
TAKE = ["numbers", "words", "pictures", "your rubbish"]
LEAVE = ["animals and plants", "stones as they lay", "nests", "gates as they were"]


@figure("l5-01-summary", size=(W, H), aspect="equal",
        alt="A drawing with a tree in the middle and an open door on the left. Above the path from the door to the tree stand six words:"
            " question, place, permission, sky, a person, back. On the right are two lists. Take: numbers, words, pictures, your"
            " rubbish. Leave: animals and plants, stones as they lay, nests, gates as they were.")
def summary(c):
    c.view(0, W, 0, H)
    # the path and the open door
    c.polygon([(0.05, 0.42), (3.55, 0.42), (3.55, 0.05), (0.05, 0.05)], fill=tint(BROWN, 0.8), color=None)
    c.segment((0.05, 0.42), (3.55, 0.42), color="ink", width=0.9)
    boxed(c, 0.12, 0.42, 0.62, 1.5, fill=tint(BLUE, 0.82), width=1.2)
    c.polygon([(0.12, 0.42), (0.36, 0.3), (0.36, 1.44), (0.12, 1.5)], fill=tint(RED, 0.45), color="ink", width=0.9)
    c.circle((0.31, 0.86), 0.022, color=None, fill="ink", n=12)
    d.person(c, 1.12, 0.36, 1.0, hat="wide", top=tint(BLUE, 0.6))
    d.tree(c, 2.75, 0.4, 1.8)
    # the six steps
    for k, one in enumerate(STEPS):
        c.text((0.06 if k < 3 else 1.05, 2.78 - 0.21 * (k % 3)), f"\\strut {k + 1}~~{one}", pos="right", color="accent")
    # the lists
    for y, head, col, words in ((2.78, "take", GREEN, TAKE), (1.42, "leave", RED, LEAVE)):
        boxed(c, 3.75, y - 0.13, W - 0.03, y + 0.13, fill=tint(col, 0.65), width=0.8)
        c.text((3.75 + (W - 0.03 - 3.75) / 2, y), f"\\strut \\textbf{{{head}}}", color="ink")
        lines(c, 3.77, y - 0.32, words, pos="right", color="ink")
