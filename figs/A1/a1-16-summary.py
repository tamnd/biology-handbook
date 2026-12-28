"""A1, Chapter 16, fig:a1-16-summary (summary.md). The named animals, the unnamed ones around them, and three ways to
guess how many they are. Not to scale."""

from _a1_16 import BLUE, BROWN, CODE, GREEN, caterpillar, lines, tree, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.3


@figure("a1-16-summary", size=(W, H), aspect="equal",
        alt="A diagram. A small box on the left reads named, 1.49 million. A much larger box with a dashed edge around it reads"
            " all kinds, several million to many more. Between the two edges stand four words: soil, crowns of trees, sea"
            " floor, inside other animals. Three arrows lead to the dashed edge, with the labels a chain of guesses, the"
            " pattern of ranks, and seen only once. Below the small box a line reads too many: double names; too few: hidden"
            " species.")
def summary(c):
    c.view(0, W, 0, H)
    c.polygon([(0.05, 0.62), (3.75, 0.62), (3.75, 3.24), (0.05, 3.24)], fill=tint(BLUE, 0.92), color=None)
    c.path([(0.05, 0.62), (3.75, 0.62), (3.75, 3.24), (0.05, 3.24), (0.05, 0.62)], color="ink", width=1.5, dash="dashed")
    lines(c, 1.9, 3.06, ["\\textbf{all kinds}", "several million to many more"])
    c.rounded_rect(0.22, 1.1, 1.38, 1.72, 0.05, color="accent", width=1.6, fill="white")
    lines(c, 0.8, 1.5, ["\\textbf{named}", "1.49 million"])
    for x, y, words in ((2.75, 2.3, "crowns of trees"), (0.75, 2.3, "soil"), (2.6, 1.75, "inside other animals"), (2.6, 1.2, "sea floor")):
        c.text((x, y), "\\strut " + words)
    for y, words in ((2.75, ["a chain", "of guesses"]), (1.93, ["the pattern", "of ranks"]), (1.11, ["seen", "only once"])):
        lines(c, 4.72, y + 0.08, words)
        c.path([(4.25, y), (3.82, y)], color="accent", width=1.3, arrow="->")
    c.text((0.05, 0.4), "\\strut too many: double names", pos="right")
    c.text((0.05, 0.18), "\\strut too few: hidden species", pos="right")
    c.path([(0.8, 1.1), (0.8, 0.53)], color="accent", width=1.0)
