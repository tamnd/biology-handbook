"""A1, Chapter 11, fig:a1-11-orders-tree (section 6). A simple tree of the insects and their nearest relatives after Misof and others (2014)."""

from _a1_11 import (dragonfly, grasshopper, head, join, mayfly, moth, put, say, shrimp, silverfish, tip_beetle, tip_bug, tip_fly, tiptail, w, wasp)
from bhb.figlib import figure

W, H = w(1), 3.58
TOP, STEP, TIP = 3.42, 0.318, 2.62
ROWS = [("crustacean", shrimp, 0.44), ("springtail", tiptail, 0.46), ("silverfish", silverfish, 0.40), ("mayfly", mayfly, 0.42), ("dragonfly", dragonfly, 0.31),
        ("grasshopper", grasshopper, 0.42), ("true bug", tip_bug, 0.46), ("wasp", wasp, 0.46), ("beetle", tip_beetle, 0.46), ("moth", moth, 0.46), ("fly", tip_fly, 0.44)]


@figure("a1-11-orders-tree", size=(W, H), aspect="equal",
        alt="A tree on its side with eleven tips from top to bottom: a shrimp-like crustacean, springtail, silverfish, mayfly, dragonfly, grasshopper, true bug, wasp, "
            "beetle, moth, fly. The crustacean leaves first, then the springtail, then the silverfish. A filled bar on the branch after the silverfish is marked "
            "wings. Mayfly, dragonfly and the rest leave one point as three branches. Then the grasshopper leaves, then the true bug. A filled bar on the branch of "
            "wasp, beetle, moth and fly is marked pupa. The wasp leaves first there, then the beetle, and moth and fly are neighbours. A bracket marks the insects "
            "from the silverfish to the fly.")
def tree(c):
    c.view(0, W, 0, H)
    y = [TOP - STEP * k for k in range(11)]
    mf = (2.36, (y[9] + y[10]) / 2)
    bm = (2.14, (y[8] + mf[1]) / 2)
    pu = (1.92, (y[7] + bm[1]) / 2)
    bu = (1.42, (y[6] + pu[1]) / 2)
    gr = (1.20, (y[5] + bu[1]) / 2)
    fl = (0.98, (y[3] + y[4] + gr[1]) / 3)
    si = (0.48, (y[2] + fl[1]) / 2)
    sp = (0.28, (y[1] + si[1]) / 2)
    cr = (0.10, (y[0] + sp[1]) / 2)
    c.segment((0.02, cr[1]), cr, color="ink", width=1.2)
    t = lambda k: (TIP, y[k])
    join(c, cr, t(0), sp)
    join(c, sp, t(1), si)
    join(c, si, t(2), fl)
    join(c, fl, t(3), t(4), gr)
    join(c, gr, t(5), bu)
    join(c, bu, t(6), pu)
    join(c, pu, t(7), bm)
    join(c, bm, t(8), mf)
    join(c, mf, t(9), t(10))
    for x, v, name in ((0.73, fl[1], "wings"), (1.67, pu[1], "pupa")):
        c.path([(x, v - 0.13), (x, v + 0.13)], color="accent", width=5.0)
        say(c, x, v - 0.26, name, color="accent")
    for v, (name, icon, s) in zip(y, ROWS, strict=True):
        flip = icon not in (moth, tip_fly)
        icon(c, put(TIP + 0.38, v, s * 1.08, flip=flip), 0.9)
        say(c, TIP + 0.80, v, name, pos="right")
    x = 4.40
    c.path([(x - 0.08, y[2] + 0.10), (x, y[2] + 0.10), (x, y[10] - 0.10), (x - 0.08, y[10] - 0.10)], color="ink", width=1.0)
    head(c, x + 0.10, (y[2] + y[10]) / 2, "insects", pos="right")
