"""P1, Chapter 16, fig:p1-16-dry-tree (section 1). Two leafy plants and two balls on one tree, after the classification of the Catalogue of Life."""

from _p1_16 import STEM, ball, hand_leaf, leaf, rod, say, w
from bhb.figlib import figure

W, H = w(1), 3.05
Y = [2.62, 1.90, 1.12, 0.38]
TIP = 2.62


def join(c, node, *kids):
    ys = [k[1] for k in kids]
    c.path([(node[0], min(ys)), (node[0], max(ys))], color="ink", width=1.6)
    for k in kids:
        c.path([(node[0], k[1]), k], color="ink", width=1.6)


def bar(c, x, y):
    c.path([(x, y - 0.13), (x, y + 0.13)], color="accent", width=4.5)


@figure("p1-16-dry-tree", size=(W, H), aspect="equal",
        alt="A tree on its side with four tips from top to bottom: amaranth with thin leaves, star cactus with a ball, baseball plant with a ball, cassava with thin leaves. "
            "Amaranth and star cactus join first. Baseball plant and cassava join first. The two pairs join at the left. A thick bar marks the origin of the ball form on "
            "the branch of the star cactus and a second bar on the branch of the baseball plant.")
def tree(c):
    c.view(0, W, 0, H)
    n1, n2 = (1.40, (Y[0] + Y[1]) / 2), (1.40, (Y[2] + Y[3]) / 2)
    root = (0.42, (n1[1] + n2[1]) / 2)
    c.path([(0.12, root[1]), root], color="ink", width=1.6)
    join(c, root, n1, n2)
    join(c, n1, (TIP, Y[0]), (TIP, Y[1]))
    join(c, n2, (TIP, Y[2]), (TIP, Y[3]))
    bar(c, 2.05, Y[1])
    bar(c, 2.05, Y[2])
    say(c, 2.05, (Y[1] + Y[2]) / 2, "thick stem")
    for y, name in zip(Y, ("amaranth", "star cactus", "baseball plant", "cassava"), strict=True):
        say(c, TIP + 0.10, y, name, pos="right")
    x = 4.55
    foot = (x, Y[0] - 0.30)
    rod(c, [foot, (x + 0.01, Y[0]), (x - 0.01, Y[0] + 0.24)], 0.045, STEM, width=0.6, taper=0.6)
    for k, u in enumerate((0.10, 0.20, 0.30, 0.40, 0.50)):
        m = 1 if k % 2 else -1
        leaf(c, (x, foot[1] + u), 90 - m * 62, 0.40 - 0.04 * k, 0.13)
    leaf(c, (x - 0.01, foot[1] + 0.52), 90, 0.17, 0.07, rib=False)
    ball(c, x, Y[1], 0.33, "cactus", width=0.7)
    ball(c, x, Y[2], 0.33, "spurge", width=0.7)
    hand_leaf(c, x - 0.42, Y[3] - 0.16, 0.78, 18)
