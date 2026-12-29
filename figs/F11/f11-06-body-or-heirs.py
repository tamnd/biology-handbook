"""F11, Chapter 6, fig:body-or-heirs. Two families of three generations: a change in one body, and a change that heirs
carry on."""

from _f11_06 import CODE, member, mid, w, words  # noqa: F401
from bhb.figlib import figure

TOP, MIDDLE, LOW = 2.32, 1.52, 0.72


def tree(c, x, kids, grand):
    c.segment((x - 0.4, TOP), (x + 0.4, TOP), color="ink", width=1.0)
    c.segment((x, TOP), (x, 1.96), color="ink", width=1.0)
    c.path([(x - 0.62, MIDDLE), (x - 0.62, 1.96), (x + 0.62, 1.96), (x + 0.62, MIDDLE)], color="ink", width=1.0)
    for d in (-1, 1):
        m = x + 0.62 * d
        c.segment((m, MIDDLE), (m, 1.12), color="ink", width=1.0)
        c.path([(m - 0.3, LOW), (m - 0.3, 1.12), (m + 0.3, 1.12), (m + 0.3, LOW)], color="ink", width=1.0)
    member(c, x - 0.4, TOP, "f", True, 0.14)
    member(c, x + 0.4, TOP, "m", False, 0.14)
    for k, dot in enumerate(kids):
        member(c, x - 0.62 + 1.24 * k, MIDDLE, "x", dot, 0.13)
    for k, dot in enumerate(grand):
        member(c, x + (-0.92, -0.32, 0.32, 0.92)[k], LOW, "x", dot, 0.13)


@figure("f11-06-body-or-heirs", size=(w(1), 3.05), aspect="equal",
        alt="Two family trees with three generations each. Left, the change ends here: a woman with a dot and a "
            "man without one; their two children and four grandchildren have no dot. Right, the change goes on: "
            "a woman with a dot, edited as an embryo in both copies, and a man without one; both children have "
            "a dot, and two of the four grandchildren.")
def body_or_heirs(c):
    for x, head, kids, grand in ((1.28, "the change ends here", (0, 0), (0, 0, 0, 0)),
                                 (3.98, "the change goes on", (1, 1), (1, 0, 0, 1))):
        mid(c, x, 2.86, head)
        tree(c, x, kids, grand)
    c.segment((2.63, 0.5), (2.63, 2.95), color="muted", width=0.8, dash="dashed")
    c.circle((1.42, 0.17), 0.065, color="series1", width=0.6, fill="series1")
    words(c, 1.52, 0.17, "this person carries the change")
