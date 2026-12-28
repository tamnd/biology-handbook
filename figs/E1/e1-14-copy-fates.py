"""E1, Chapter 14, fig:e1-14-copy-fates (02). The three fates of a second copy of a gene with two jobs."""

from _e1_14 import CODE, cross, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.75
S = 0.32         # the side of the box of one job
A, B, C = tint("ink", 0.62), tint("ink", 0.86), tint("accent", 0.45)


def box(c, x, y, jobs, dead=False):
    """A gene as a row of boxes, one for each job, with its left end at x."""
    for k, one in enumerate(jobs):
        fill = {"A": A, "B": B, "C": C, "": "white"}[one]
        x0 = x + k * S
        c.polygon([(x0, y - S / 2), (x0 + S, y - S / 2), (x0 + S, y + S / 2), (x0, y + S / 2)], fill=fill,
                  color="muted" if dead else "ink", width=0.9)
        if one:
            c.text((x0 + S / 2, y), one, color="ink")
    if dead:
        cross(c, x + S, y, 0.13, color="muted", width=1.5)


@figure("e1-14-copy-fates", size=(W, H), aspect="equal",
        alt="A diagram. On the left one gene that does two jobs, A and B, shown as a box with two halves. An arrow"
            " leads to two equal boxes, the gene and its copy. From there three arrows lead to three rows on the"
            " right. Lost: one box with A and B, and one grey crossed box. Shared work: one box with only A, and one"
            " box with only B. New work: one box with A and B, and one box with a new job C in another colour.")
def fates(c):
    c.view(0, W, 0, H)
    y = 1.3
    box(c, 0.05, y, "AB")
    c.text((0.37, y + 0.36), "one gene", color="mutedtext")
    c.path([(0.78, y), (1.2, y)], color="ink", width=1.2, arrow="->")
    box(c, 1.3, y + 0.21, "AB")
    box(c, 1.3, y - 0.21, "AB")
    c.text((1.62, y + 0.57), "a copy", color="mutedtext")
    for yy, name, first, second, dead in ((2.28, "lost", "AB", ["", ""], True), (1.3, "shared work", "A ", None, False),
                                          (0.32, "new work", "AB", "C", False)):
        c.path([(2.06, y + 0.24 * (yy - y)), (2.72, y + 0.86 * (yy - y))], color="ink", width=1.2, arrow="->")
        c.text((2.86, yy), name, pos="right", gap=0)
        if name == "shared work":
            box(c, 3.8, yy, "A")
            box(c, 4.58, yy, "B")
        else:
            box(c, 3.8, yy, first)
            box(c, 4.58, yy, second, dead=dead)
