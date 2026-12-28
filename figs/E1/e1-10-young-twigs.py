"""E1, Chapter 10, fig:e1-10-young-twigs (07-young-twigs.md). Lines without sex on a tree with made-up branches: short
twigs near the present, and one old group. Our own drawing."""

from _e1_10 import CODE, GREY, sheet, w, words  # noqa: F401
from bhb.figlib import figure

RIGHT, STEP = 10.2, 0.245
# A branch is (the place of its fork, the branches after the fork). A number is a line that reaches today. A pair
# (place, "twig") is a line with sex from which a line without sex starts at that place.
TREE = (0.8, [
    (1.9, [
        (4.0, [(5.6, [1, (9.1, "twig")]), (6.9, [1, 1])]),
        (3.0, [(6.2, [(9.5, "twig"), 1, 1]), (4.9, [1, (7.4, [1, (8.6, "twig")])])]),
    ]),
    (2.4, [
        (4.4, [1, (6.6, [(9.3, "twig"), 1])]),
        (3.6, [(5.2, [1, (9.7, "twig")]), (7.0, [1, 1, (8.9, "twig")])]),
    ]),
])
OLD = (3.4, [(5.0, [1, 1]), (4.3, [1, (6.4, [1, 1])])])


def line(c, pts, hot):
    c.polyline(pts, color="accent" if hot else GREY, width=1.8 if hot else 1.3)


def branch(c, node, x, tips, hot=False):
    """Draw the branch that begins at x. `tips` holds the height of the next free tip. Return the height of the branch."""
    if node == 1:
        y = tips[0]
        tips[0] -= STEP
        line(c, [(x, y), (RIGHT, y)], hot)
        return y
    fork, rest = node
    if rest == "twig":
        y = branch(c, 1, x, tips, hot)
        z = tips[0]
        tips[0] -= STEP
        line(c, [(fork, y), (fork, z), (RIGHT, z)], True)
        return y
    ys = [branch(c, part, fork, tips, hot) for part in rest]
    y = (ys[0] + ys[-1]) / 2
    line(c, [(fork, ys[0]), (fork, ys[-1])], hot)
    line(c, [(x, y), (fork, y)], hot)
    return y


@figure("e1-10-young-twigs", size=(w(0.95), 8.5 / 2.54), aspect="equal",
        alt="A branching tree that grows from left to right, with time along the bottom from long ago to today. "
            "Most branches are grey and reach the right edge; they are lines with sex. Six short coloured twigs "
            "start close to the right edge, each from a grey branch: lines without sex. One coloured group is "
            "different: near the bottom a branch marked bdelloid rotifers starts far to the left and carries "
            "several tips, with a question mark.")
def young_twigs(c):
    sheet(c, 12.75, 8.5)
    tips = [8.25]
    top = branch(c, TREE, 0.35, tips)
    tips[0] -= 0.1
    first = tips[0]
    old = branch(c, OLD, 1.2, tips, hot=True)
    line(c, [(0.35, top), (0.35, old), (1.2, old)], False)
    line(c, [(0.1, (top + old) / 2), (0.35, (top + old) / 2)], False)
    words(c, RIGHT + 0.2, (first + tips[0] + STEP) / 2 + 0.22, "bdelloid", pos="right", gap=0, color="accent")
    words(c, RIGHT + 0.2, (first + tips[0] + STEP) / 2 - 0.22, "rotifers ?", pos="right", gap=0, color="accent")
    words(c, RIGHT + 0.2, 6.2, "without sex", pos="right", gap=0, color="accent")
    words(c, RIGHT + 0.2, 6.65, "with sex", pos="right", gap=0, color="mutedtext")
    c.arrow((0.1, 0.65), (RIGHT + 0.1, 0.65), color="ink", width=1.0)
    words(c, 0.1, 0.3, "long ago", pos="right", gap=0)
    words(c, RIGHT + 0.1, 0.3, "today")
