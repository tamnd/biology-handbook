"""A1, Chapter 8, fig:a1-08-worm-tree (section 6). A simple tree of nine annelids after Struck and others (2011) and Weigert and others (2014)."""

from _a1_08 import GREY, earthworm, head, leech, oval, ragworm, say, scaleworm, w
from bhb.figlib import figure

W, H = w(1), 3.55
TOP, STEP, TIP = 3.10, 0.335, 2.10


def tube_worm(c, x, y, s):
    c.rounded_rect(x - 0.5 * s, y - 0.09 * s, x + 0.22 * s, y + 0.09 * s, 0.03, fill="white", color=GREY, width=1.0)
    c.path([(x - 0.42 * s, y), (x + 0.28 * s, y)], color=GREY, width=3.0)
    for v in (-0.12, -0.04, 0.04, 0.12):
        c.path([(x + 0.28 * s, y), (x + 0.46 * s, y + v * s)], color=GREY, width=1.0)


def parchment(c, x, y, s):
    c.polygon(oval(x + 0.28 * s, y, 0.18 * s, 0.09 * s), fill=GREY, color=None)
    for u in (0.02, -0.10, -0.22):
        c.polygon(oval(x + u * s, y, 0.05 * s, 0.14 * s), fill=GREY, color="white", width=0.4)
    c.polygon(oval(x - 0.38 * s, y, 0.13 * s, 0.055 * s), fill=GREY, color=None)


def peanut(c, x, y, s):
    c.polygon(oval(x - 0.18 * s, y, 0.32 * s, 0.13 * s), fill=GREY, color=None)
    c.path([(x + 0.10 * s, y), (x + 0.46 * s, y)], color=GREY, width=3.2)


def crown_lying(c, x, y, s):
    tube_worm(c, x - 0.12 * s, y, s * 0.9)
    for v in (-0.22, -0.13, 0.13, 0.22):
        c.path([(x + 0.13 * s, y), (x + 0.44 * s, y + v * s)], color=GREY, width=1.0)


def plume_lying(c, x, y, s):
    c.rounded_rect(x - 0.5 * s, y - 0.10 * s, x + 0.12 * s, y + 0.10 * s, 0.03, fill="white", color=GREY, width=1.0)
    c.polygon(oval(x + 0.30 * s, y, 0.20 * s, 0.095 * s), fill=GREY, color=None)


ROWS = [("owenia", tube_worm, "many"), ("parchment worm", parchment, "many"), ("peanut worm", peanut, ""), ("ragworm", ragworm, "many"), ("scale worm", scaleworm, "many"),
        ("peacock worm", crown_lying, "many"), ("giant tube worm", plume_lying, "many"), ("earthworm", earthworm, "few"), ("leech", leech, "none")]


@figure("a1-08-worm-tree", size=(W, H), aspect="equal",
        alt="A tree on its side with nine tips from top to bottom: owenia, a tube worm; parchment worm; peanut worm; ragworm; scale worm; peacock worm; giant tube "
            "worm; earthworm; leech. Owenia leaves first, then the parchment worm, then the peanut worm. Ragworm and scale worm are neighbours. Peacock worm, giant "
            "tube worm and the pair of earthworm and leech leave one point as three branches. A column gives the old box: many bristles for six tips, a dash for "
            "the peanut worm, few bristles for the earthworm, none for the leech. An open dot on the branch of the peanut worm and one on the branch of the leech "
            "mark losses.")
def tree(c):
    c.view(0, W, 0, H)
    y = [TOP - STEP * k for k in range(9)]
    el = (1.52, (y[7] + y[8]) / 2)
    sed = (1.14, (y[5] + y[6] + el[1]) / 3)
    err = (1.36, (y[3] + y[4]) / 2)
    big = (0.86, (err[1] + sed[1]) / 2)
    n3 = (0.60, (y[2] + big[1]) / 2)
    n2 = (0.38, (y[1] + n3[1]) / 2)
    n1 = (0.16, (y[0] + n2[1]) / 2)

    def join(node, *kids):
        ys = [v for _, v in kids]
        c.segment((node[0], min(ys)), (node[0], max(ys)), color="ink", width=1.2)
        for x1, v in kids:
            c.segment((node[0], v), (x1, v), color="ink", width=1.2)

    c.segment((0.02, n1[1]), n1, color="ink", width=1.2)
    join(n1, (TIP, y[0]), n2)
    join(n2, (TIP, y[1]), n3)
    join(n3, (TIP, y[2]), big)
    join(big, err, sed)
    join(err, (TIP, y[3]), (TIP, y[4]))
    join(sed, (TIP, y[5]), (TIP, y[6]), el)
    join(el, (TIP, y[7]), (TIP, y[8]))
    for v in (y[2], y[8]):
        c.circle((1.82, v), 0.07, fill="white", color="accent", width=1.8)
    head(c, 4.84, H - 0.13, "bristles")
    for v, (name, icon, box) in zip(y, ROWS, strict=True):
        icon(c, TIP + 0.36, v, 0.50)
        say(c, TIP + 0.70, v, name, pos="right")
        if box:
            say(c, 4.84, v, box)
        else:
            c.segment((4.78, v), (4.90, v), color="ink", width=1.4)
    c.circle((0.12, 0.13), 0.065, fill="white", color="accent", width=1.8)
    say(c, 0.24, 0.13, "loss of bristles", pos="right")
