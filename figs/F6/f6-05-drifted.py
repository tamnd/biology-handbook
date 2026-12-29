"""F6, Chapter 5, fig:f6-05-drifted (04). Two lists that come apart, and one box for one bird."""

from _f6_05 import gentoo, head, oval, row, say, struct, w
from bhb.figlib import figure, tint

W, H = w(1), 2.86
B, X = 0.86, 0.10
NAMES, MASSES = ["Gentoo", "Adelie", "Chinstrap"], ["4500", "3750", "3500"]


@figure("f6-05-drifted", size=(W, H), aspect="equal",
        alt="(a) Name boxes, Gentoo, Adelie, Chinstrap, over mass boxes, 4500, 3750, 3500. After the sort the names "
            "are Adelie, Chinstrap, Gentoo, and the masses have not moved. (b) A gentoo penguin beside a box with the "
            "name bird and three parts, species Gentoo, flipper 211, mass 4500.")
def drifted(c):
    c.view(0, W, 0, H)
    head(c, 0.06, 2.72, "(a) two lists", pos="right")
    for y, names, words in ((1.76, NAMES, "before the sort"), (0.40, sorted(NAMES), "after the sort of the names")):
        say(c, X, y + 0.72, words, pos="right")
        row(c, X, y + 0.30, names, wide=B, high=0.27, numbers=False, new=() if y > 1 else (0, 1, 2))
        row(c, X, y - 0.06, MASSES, wide=B, high=0.27, numbers=False)
        for i in range(3):
            c.segment((X + (i + 0.5) * B, y + 0.21), (X + (i + 0.5) * B, y + 0.30), color="ink", width=1.4, dash="solid" if y > 1 else "dotted")
    say(c, X + 1.5 * B, 0.14, "each mass under a wrong name")
    c.segment((2.80, 0.10), (2.80, 2.78), color=tint("ink", 0.7), width=0.8)
    head(c, 2.94, 2.72, "(b) one box for one bird", pos="right")
    c.polygon(oval(3.36, 0.66, 0.46, 0.09), fill=tint("ink", 0.88), color=None)
    gentoo(c, 3.38, 0.64, 1.50)
    struct(c, 3.83, 0.98, "bird", [("species", "Gentoo"), ("flipper", "211"), ("mass", "4500")], left=0.66, right=0.74, high=0.29)
