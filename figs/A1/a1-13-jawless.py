"""A1, Chapter 13, fig:a1-13-jawless (section 7). Two answers for hagfish and lampreys."""

from _a1_13 import gain, head, loss, say, tree, w
from bhb.figlib import figure

W, H = w(1), 2.8
Y = (2.30, 1.68, 1.06)


@figure("a1-13-jawless", size=(W, H), aspect="equal",
        alt="Two trees on their sides, each with the tips hagfish, lampreys and jawed vertebrates. Left: hagfish branch off first, and lampreys and "
            "jawed vertebrates share the last fork. A filled mark for vertebrae stands on the branch that these two share. Right: hagfish and lampreys "
            "share the last fork, and jawed vertebrates branch off first. A filled mark for vertebrae stands at the root, and an open mark on the "
            "branch of the hagfish shows the loss of most of them. Below the right tree a line says that genes and a new look at bodies speak for it.")
def trees(c):
    c.view(0, W, 0, H)
    for x, title, order in ((0.04, "from a list of features", ("jawed vertebrates", "lampreys", "hagfish")), (2.78, "from many genes", ("hagfish", "lampreys", "jawed vertebrates"))):
        head(c, x, H - 0.14, title, pos="right")
        tip = x + 1.10
        at = tree(c, [(tip, y) for y in Y], [(x + 0.74, ("t", 0), ("t", 1)), (x + 0.34, ("n", 0), ("t", 2))])
        for y, k in zip(Y, order, strict=True):
            if k == "jawed vertebrates":
                say(c, tip + 0.08, y + 0.085, "jawed", pos="right")
                say(c, tip + 0.08, y - 0.085, "vertebrates", pos="right")
            else:
                say(c, tip + 0.08, y, k, pos="right")
        if x < 1:
            gain(c, x + 0.54, at[0][1])
        else:
            gain(c, at[-1][0] - 0.09, at[-1][1])
            loss(c, x + 0.92, Y[0])
    say(c, 2.82, 0.66, "genes and a new look", pos="right")
    say(c, 2.82, 0.49, "at bodies speak for it", pos="right")
    gain(c, 0.12, 0.15)
    say(c, 0.26, 0.15, "vertebrae: gain", pos="right")
    loss(c, 1.80, 0.15)
    say(c, 1.94, 0.15, "vertebrae: loss of most", pos="right")
