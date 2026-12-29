"""F7, Chapter 11, fig:f7-11-summary. Three ways of reading: what is seen, how it fails, what repairs it."""

from _f7_11 import CODE, BACK, PALE, card, head, inch, lines, pore, say, spot, tint  # noqa: F401
from bhb.figlib import figure


def ladder(c, x, y):
    c.rounded_rect(x - 0.36, y - 0.3, x + 0.36, y + 0.3, 0.03, fill="#EEF0F2", color="ink", width=0.8)
    for lane, v in ((0, -0.22), (3, -0.13), (2, -0.03), (3, 0.06), (1, 0.14), (3, 0.22)):
        u = x - 0.24 + 0.16 * lane
        c.rounded_rect(u - 0.06, y + v - 0.017, u + 0.06, y + v + 0.017, 0.01, fill="ink", color=None)


def clusters(c, x, y):
    for dx, dy, a in ((-0.24, 0.14, "A"), (0.02, -0.14, "T"), (0.25, 0.12, "G")):
        spot(c, x + dx, y + dy, 0.13, a)


def hole(c, x, y):
    pore(c, x - 0.12, y - 0.02, 0.7)
    c.segment((x - 0.12, y + 0.32), (x - 0.12, y - 0.3), color="series1", width=2.0)


ROWS = [("chains|that stop", ladder, "the lengths|of chains", "late bands|run together", "read the|other strand"),
        ("clusters", clusters, "the colour|in each round", "copies out|of step", "more|depth"),
        ("one|thread", hole, "the current|in a hole", "a long run|of one letter", "a second|method")]


@figure(
    "f7-11-summary",
    size=(5.29, 3.6),
    alt=(
        "A table with a picture for each of three ways of reading. Chains that stop: seen are the lengths of chains, late bands run "
        "together, and the other strand helps. Clusters: seen is the colour in each round, copies fall out of step, and more depth "
        "helps. One thread: seen is the current in a hole, a long run of one letter fails, and a second method helps."
    ))
def summary(c):
    inch(c)
    xs = (2.4, 3.55, 4.68)
    for x, words in zip(xs, ("what is seen", "how it fails", "what helps")):
        head(c, x, 3.42, words)
    for k, (name, icon, seen, fail, helps) in enumerate(ROWS):
        y = 2.72 - 1.08 * k
        card(c, 0, y - 0.48, 5.25, y + 0.48)
        lines(c, (0.08, y), name, pos="right", align="left", gap=0)
        icon(c, 1.34, y)
        for x, words in zip(xs, (seen, fail, helps)):
            lines(c, (x, y), words)
