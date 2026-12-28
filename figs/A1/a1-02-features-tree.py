"""A1, Chapter 2, fig:a1-02-features-tree (section 6). Rings of the body on a tree of eight animals: three gains and one loss are the fewest changes."""

from _a1_02 import beetle, earthworm, fish, head, jellyfish, roundworm, say, snail, spoonworm, starfish, w
from bhb.figlib import figure

W, H = w(1), 3.3
ROWS = [("jellyfish", jellyfish, 0.30, "4", False), ("starfish", starfish, 0.32, "5", False), ("fish", fish, 0.42, "1", True), ("roundworm", roundworm, 0.42, "1", False),
        ("beetle", beetle, 0.36, "1", True), ("snail", snail, 0.36, "0", False), ("earthworm", earthworm, 0.46, "1", True), ("spoon worm", spoonworm, 0.42, "1", False)]
TOP, STEP, TIP = 2.74, 0.345, 2.42


def row(k):
    return TOP - STEP * k


@figure("a1-02-features-tree", size=(W, H), aspect="equal",
        alt="A tree on its side with eight tips: jellyfish, starfish, fish, roundworm, beetle, snail, earthworm and spoon worm. The jellyfish leaves first. Starfish "
            "and fish are neighbours, roundworm and beetle are neighbours, and snail, earthworm and spoon worm form one branch. Filled dots for the gain "
            "of rings sit on the branches of the fish, the beetle and the worms. An open dot for the loss sits on the branch of the spoon worm. Two "
            "columns give the mirrors of the adult body, 4, 5, 1, 1, 1, 0, 1, 1, and a tick for rings at fish, beetle and earthworm.")
def tree(c):
    c.view(0, W, 0, H)
    y = [row(k) for k in range(8)]
    # nodes: x of the split and y of its stem
    w67 = (1.72, (y[6] + y[7]) / 2)
    s57 = (1.12, (y[5] + w67[1]) / 2)
    e34 = (1.40, (y[3] + y[4]) / 2)
    p = (0.86, (e34[1] + s57[1]) / 2)
    d = (1.30, (y[1] + y[2]) / 2)
    b = (0.52, (d[1] + p[1]) / 2)
    r = (0.20, (y[0] + b[1]) / 2)

    def join(node, *kids):
        ys = [v for _, v in kids]
        c.segment((node[0], min(ys)), (node[0], max(ys)), color="ink", width=1.2)
        for x1, v in kids:
            c.segment((node[0], v), (x1, v), color="ink", width=1.2)

    c.segment((0.04, r[1]), r, color="ink", width=1.2)
    join(r, (TIP, y[0]), b)
    join(b, d, p)
    join(d, (TIP, y[1]), (TIP, y[2]))
    join(p, e34, s57)
    join(e34, (TIP, y[3]), (TIP, y[4]))
    join(s57, (TIP, y[5]), w67)
    join(w67, (TIP, y[6]), (TIP, y[7]))
    for x, v in ((1.95, y[2]), (1.95, y[4]), (1.42, w67[1])):
        c.circle((x, v), 0.07, fill="accent", color="accent", width=1.2)
    c.circle((2.06, y[7]), 0.07, fill="white", color="accent", width=1.8)
    head(c, 4.28, H - 0.15, "mirrors")
    head(c, 4.94, H - 0.15, "rings")
    for v, (name, icon, s, m, ringed) in zip(y, ROWS, strict=True):
        icon(c, TIP + 0.34, v, s)
        say(c, TIP + 0.64, v, name, pos="right")
        say(c, 4.28, v, m)
        if ringed:
            c.path([(4.85, v), (4.91, v - 0.07), (5.03, v + 0.08)], color="accent", width=2.0)
    c.circle((0.12, 0.08), 0.065, fill="accent", color="accent", width=1.2)
    say(c, 0.24, 0.08, "rings gained", pos="right")
    c.circle((1.52, 0.08), 0.065, fill="white", color="accent", width=1.8)
    say(c, 1.64, 0.08, "rings lost", pos="right")
