"""A1, Chapter 3, fig:a1-03-row-and-threads (01-the-row-from-fish-to-human.md). The row that everybody knows, and the same
four living animals on a tree. The order of the splits is drawn, and no dates."""

from _a1_03 import Part, animal, line, ringed, say, time_arrow, w
from bhb.figlib import figure

W, H = w(1), 2.55
PW = 2.60
KINDS = [("tuna", 0.52, 0.08), ("frog", 0.42, 0.0), ("cat", 0.46, 0.0), ("human", 0.66, 0.0)]
XS = [0.36, 0.98, 1.62, 2.24]


def row(c, y, name):
    for (n, s, up), x in zip(KINDS, XS, strict=True):
        animal(c, n, x + (0.02 if n == "cat" else 0.0), y + up, s)
        say(c, x, name, n)


@figure("a1-03-row-and-threads", size=(W, H), aspect="equal",
        alt="Two panels with the same four animals: tuna, frog, cat and human. In panel a arrows lead from the tuna to the "
            "frog, from the frog to the cat and from the cat to the human. In panel b the four animals stand side by side on "
            "one line marked today. Below it the lines of cat and human meet first, the frog joins further down, and the "
            "tuna joins last. Rings mark the three places where lines meet.")
def row_and_threads(c):
    c.view(0, W, 0, H)
    a, b = Part(c, 0), Part(c, W - PW)
    say(a, 0.08, H - 0.12, "(a) the row", pos="right")
    say(b, 0.08, H - 0.12, "(b) the tree", pos="right")
    row(a, 0.95, 0.81)
    for x0, x1 in zip(XS[:-1], XS[1:], strict=True):
        a.arrow((x0 + 0.08, 1.80), (x1 - 0.08, 1.80), color="accent", width=1.8)
    top = 1.42
    row(b, top + 0.24, top + 0.12)
    line(b, (0.08, top), (PW - 0.04, top), color="muted", width=0.8)
    say(b, 0.76, top - 0.12, "today", color="mutedtext")
    n1 = (1.93, 1.18)
    n2 = (1.56, 0.80)
    n3 = (1.12, 0.36)
    tips = [(x, top) for x in XS]
    for n, kids in ((n1, (tips[2], tips[3])), (n2, (tips[1], n1)), (n3, (tips[0], n2))):
        for k in kids:
            line(b, n, k, width=1.6)
    line(b, n3, (1.12, 0.14), width=1.6)
    for n in (n1, n2, n3):
        ringed(b, n)
    time_arrow(b, (2.45, 0.20), (2.45, top - 0.06), "time", "left", at=(2.42, 0.60))
