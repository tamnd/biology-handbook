"""P1, Chapter 16, fig:p1-16-plant-tree (section 3). The land plants on an axis of time, with four new things.

The splits stand at the middle of the ranges of Morris and others (2018, table 1): land plants 494, mosses with hornworts 483, vascular plants 441,
ferns with seed plants 420, conifers with flowering plants 348 million years ago."""

from _p1_16 import LEAF, STEM, conifer, daisy, fern, leaf, moss, say, w
from bhb.figlib import figure

W, H = w(1), 3.55
NAMES = ["flowering plants", "conifers and kin", "ferns and horsetails", "clubmosses", "mosses and liverworts", "hornworts"]
Y = [3.17 - 0.485 * k for k in range(6)]
X0, X1 = 0.28, 3.18


def at(ma):
    return X0 + (X1 - X0) * (500 - ma) / 500


def edge(c, x0, x1, y, **kw):
    c.path([(x0, y), (x1, y)], color="ink", width=1.6, **kw)


def mark(c, x, y, n):
    c.path([(x, y - 0.10), (x, y + 0.10)], color="accent", width=3.5)
    c.circle((x, y + 0.22), 0.105, fill="white", color="accent", width=1.1)
    say(c, x, y + 0.22, str(n))


def clubmoss(c, x, y, s):
    for k in range(9):
        for m in (1, -1):
            leaf(c, (x, y + s * 0.09 * k), 90 + m * 42, 0.24 * s, 0.05 * s, width=0.4, rib=False)
    c.path([(x, y), (x, y + 0.85 * s)], color="ink", width=1.4)


def hornwort(c, x, y, s):
    c.spline([(x - 0.5 * s, y), (x - 0.3 * s, y + 0.16 * s), (x, y + 0.10 * s), (x + 0.3 * s, y + 0.17 * s), (x + 0.5 * s, y), (x, y - 0.05 * s)], closed=True, fill=LEAF, color="ink", width=0.7)
    for u, h, d in ((-0.22, 0.75, -0.06), (0.0, 0.95, 0.03), (0.22, 0.70, 0.09)):
        c.path([(x + u * s, y + 0.08 * s), (x + (u + d) * s, y + h * s)], color="ink", width=2.8)
        c.path([(x + u * s, y + 0.08 * s), (x + (u + d) * s, y + (h - 0.03) * s)], color=STEM, width=1.5)


@figure("p1-16-plant-tree", size=(W, H), aspect="equal",
        alt="A tree with a time axis from 500 million years ago at the left to today at the right. Six tips from top to bottom: flowering plants; conifers and their kin; ferns "
            "and horsetails; clubmosses; mosses and liverworts; hornworts. The first split parts mosses, liverworts and hornworts from all others. Then the clubmosses leave, "
            "then the ferns, then the conifers. Four numbered marks: 1 cuticle and spores on the stem of all, 2 water pipes before the clubmosses leave, 3 the seed before "
            "conifers and flowering plants part, 4 the flower on the branch of the flowering plants. The line to the hornworts is dashed at its start.")
def tree(c):
    c.view(0, W, 0, H)
    ax = 0.40
    c.path([(X0, ax), (X1, ax)], color="ink", width=0.9)
    for ma, word in ((500, "500"), (400, "400"), (300, "300"), (200, "200"), (100, "100"), (0, "today")):
        c.path([(at(ma), Y[5] - 0.10), (at(ma), Y[0] + 0.10)], color="muted", width=0.4, dash="dotted")
        c.path([(at(ma), ax), (at(ma), ax - 0.05)], color="ink", width=0.9)
        say(c, at(ma), ax - 0.14, word)
    say(c, (X0 + X1) / 2, 0.08, "million years ago")
    seed = (at(348), (Y[0] + Y[1]) / 2)
    leafy = (at(420), (seed[1] + Y[2]) / 2)
    pipes = (at(441), (leafy[1] + Y[3]) / 2)
    small = (at(483), (Y[4] + Y[5]) / 2)
    land = (at(494), (pipes[1] + small[1]) / 2)
    edge(c, 0.03, land[0], land[1])
    for node, kids in ((land, (pipes, small)), (pipes, (leafy, (X1, Y[3]))), (leafy, (seed, (X1, Y[2]))), (seed, ((X1, Y[0]), (X1, Y[1]))), (small, ((X1, Y[4]), None))):
        ys = [k[1] for k in kids if k]
        if node is small:
            c.path([(node[0], node[1]), (node[0], Y[4])], color="ink", width=1.6)
            c.path([(node[0], node[1]), (node[0], Y[5]), (node[0] + 0.62, Y[5])], color="ink", width=1.6, dash="dashed")
            edge(c, node[0] + 0.66, X1, Y[5])
        else:
            c.path([(node[0], min(ys)), (node[0], max(ys))], color="ink", width=1.6)
        for k in kids:
            if k:
                edge(c, node[0], k[0], k[1])
    mark(c, 0.14, land[1], 1)
    mark(c, (land[0] + pipes[0]) / 2 + 0.01, pipes[1], 2)
    mark(c, (leafy[0] + seed[0]) / 2, seed[1], 3)
    mark(c, at(235), Y[0], 4)
    for y, name in zip(Y, NAMES, strict=True):
        say(c, X1 + 0.08, y, name, pos="right")
    x = 5.02
    daisy(c, x, Y[0], 0.19)
    conifer(c, x, Y[1] - 0.22, 0.42)
    fern(c, x - 0.16, Y[2] - 0.17, 0.42, angle=48)
    clubmoss(c, x, Y[3] - 0.18, 0.42)
    moss(c, x, Y[4] - 0.19, 0.34)
    hornwort(c, x, Y[5] - 0.13, 0.34)
