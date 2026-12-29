"""B1, Chapter 10, fig:b1-10-two-trees (section 6). Three domains or two: the same four tips and one join that differs."""

from _b1_10 import head, say, w
from bhb.figlib import figure

W, H = w(1), 2.25
YS = (1.66, 1.20, 0.74, 0.28)
TIPS = ("bacteria", "other archaea", "Asgard archaea", "eukaryotes")


def tree(c, x, name, archaea_together):
    """x is the left edge of the drawing."""
    head(c, x + 1.24, H - 0.14, name)
    r, m, n, t = x + 0.20, x + 0.52, x + 0.88, x + 1.32
    for y, words in zip(YS, TIPS, strict=True):
        say(c, t + 0.03, y, words, pos="right")
    pair, rest = ((YS[1], YS[2]), YS[3]) if archaea_together else ((YS[2], YS[3]), YS[1])
    p = sum(pair) / 2
    q = (p + rest) / 2
    c.segment((n, pair[0]), (n, pair[1]), width=1.6)
    for y in pair:
        c.segment((n, y), (t, y), width=1.6)
    c.segment((m, p), (n, p), width=1.6)
    c.segment((m, p), (m, rest), width=1.6)
    c.segment((m, rest), (t, rest), width=1.6)
    c.segment((r, q), (m, q), width=1.6)
    c.segment((r, q), (r, YS[0]), width=1.6)
    c.segment((r, YS[0]), (t, YS[0]), width=1.6)
    z = (q + YS[0]) / 2
    c.segment((x + 0.04, z), (r, z), width=1.6)
    c.circle((n, p), 0.06, fill="accent", color=None)


@figure("b1-10-two-trees", size=(W, H), aspect="equal",
        alt="Two trees side by side, each with the tips bacteria, other archaea, Asgard archaea and eukaryotes. Left, three domains: the two archaeal lines join each other first, and the "
            "eukaryote line joins them deeper. Right, two domains: the Asgard archaea and the eukaryotes join first, and the other archaea join deeper. The join that differs is marked "
            "with a dot in each tree.")
def trees(c):
    c.view(0, W, 0, H)
    tree(c, 0.02, "three domains", True)
    tree(c, 2.80, "two domains", False)
    c.segment((2.64, 0.10), (2.64, H - 0.06), color="muted", width=0.7)
