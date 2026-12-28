"""A1, Chapter 4, fig:a1-04-nerves (07-cards-and-chromosomes.md). Nerves on the two trees, each with the fewest changes. The
counts are found here by trying every history with gains and losses on the lines."""

from itertools import product

from _a1_04 import CODE, ORDERS, fork_tree, w  # noqa: F401
from bhb.figlib import figure

PANELS = 2
W, H = 2.55, 2.2
NERVES = {"combs", "jellyfish", "mirror"}


def cost(order):
    """The fewest changes of the trait on the tree when no nerves were there before the first fork."""
    best = 9
    for inner in product((0, 1), repeat=4):                    # the state just before each of the four forks
        n = inner[0] + sum(abs(inner[k] - inner[k + 1]) for k in range(3))
        n += sum(abs(inner[k] - (order[k] in NERVES)) for k in range(4)) + abs(inner[3] - (order[4] in NERVES))
        best = min(best, n)
    return best


def bar(c, x, y, gain):
    """A bar across a line: full for a gain, open for a loss."""
    c.polygon([(x - 0.045, y - 0.12), (x + 0.045, y - 0.12), (x + 0.045, y + 0.12), (x - 0.045, y + 0.12)],
              fill="accent" if gain else "white", color="accent", width=1.1)


@figure("a1-04-nerves", size=(w(1), 2.6), panels=PANELS, cols=2,
        alt="The two trees with marks for nerves. Tree a: a full bar after the fork of the sponges and an open bar on the line of"
            " the placozoans. Tree b: a full bar on the line of the comb jellies and one on the line to jellyfish and animals"
            " with two mirror halves. A full circle marks tips with nerves.")
def nerves(a, b):
    for c, key in ((a, "a"), (b, "b")):
        assert cost(ORDERS[key]) == 2
        c.view(0, W, 0, H)
        forks, ys = fork_tree(c, ORDERS[key], 0.05, 1.27, 1.98, 0.43, gap=0.14)
        for t, y in zip(ORDERS[key], ys):
            c.circle((1.34, y), 0.055, color="ink", width=0.9, fill="ink" if t in NERVES else "white", n=24)
        if key == "a":
            bar(c, (forks[0][0] + forks[1][0]) / 2, forks[1][1], True)
            bar(c, (forks[2][0] + 1.27) / 2, ys[2], False)
        else:
            bar(c, (forks[0][0] + 1.27) / 2, ys[0], True)
            bar(c, (forks[2][0] + forks[3][0]) / 2, forks[3][1], True)
    a.caption = "one gain, one loss"
    b.caption = "two gains"
