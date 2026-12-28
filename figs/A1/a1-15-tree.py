"""A1, Chapter 15, fig:a1-15-tree (section 7). Twelve branches of the animals and four ways of life at their tips."""

import numpy as np

from _a1_15 import CODE, lines, rect, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.6
TOP, STEP, TIP = 3.10, 0.262, 1.28
#        name            partners parasites colonies two lives
ROWS = [("sponges", "p..l"), ("cnidarians", "pacl"), ("acoels", "p..."), ("flatworms", ".a.l"), ("annelids", "pa.l"), ("molluscs", "pa.l"), ("bryozoans", "..cl"),
        ("roundworms", ".a.."), ("arthropods", ".a.l"), ("echinoderms", "...l"), ("tunicates", "..cl"), ("vertebrates", ".a.l")]
XS = (2.62, 3.36, 4.10, 4.84)


def mark(c, kind, x, y):
    if kind == "p":
        c.circle((x, y), 0.075, fill="series1", color="ink", width=0.7, n=28)
    elif kind == "a":
        c.polygon([(x - 0.085, y - 0.068), (x + 0.085, y - 0.068), (x, y + 0.088)], fill="series2", color="ink", width=0.7)
    elif kind == "c":
        for u in (-0.09, 0.0, 0.09):
            rect(c, x + u - 0.043, y - 0.06, x + u + 0.043, y + 0.06, fill="series3", color="ink", width=0.7)
    elif kind == "l":
        c.polygon([(x - 0.085, y), (x, y + 0.085), (x, y - 0.085)], fill="ink", color="ink", width=0.7)
        c.polygon([(x + 0.085, y), (x, y + 0.085), (x, y - 0.085)], fill="white", color="ink", width=0.7)


@figure("a1-15-tree", size=(W, H), aspect="equal",
        alt="A tree on its side with twelve tips and four columns of signs. Partners at sponges, cnidarians, acoels, annelids and molluscs; parasites at cnidarians, flatworms, annelids,"
            " molluscs, roundworms, arthropods and vertebrates; colonies at cnidarians, bryozoans and tunicates; two lives at all but acoels and roundworms. The branch of the acoels is"
            " dashed.")
def tree(c):
    c.view(0, W, 0, H)
    y = [TOP - STEP * k for k in range(12)]
    ink = {"color": "ink", "width": 1.2}

    def fork(x, a, b, xa=TIP, xb=TIP):
        c.path([(xa, a), (x, a), (x, b), (xb, b)], **ink)
        return (a + b) / 2
    # spiralians: flatworms, annelids, molluscs, bryozoans
    m = fork(1.13, y[4], y[5])
    c.path([(TIP, y[3]), (0.96, y[3]), (0.96, y[6]), (TIP, y[6])], **ink)
    c.segment((0.96, m), (1.13, m), **ink)
    spir = (y[3] + y[6]) / 2
    # moulting animals
    ecd = fork(1.03, y[7], y[8])
    prot = fork(0.76, spir, ecd, 0.96, 1.03)
    # deuterostomes
    chord = fork(1.10, y[10], y[11])
    deut = fork(0.90, y[9], chord, TIP, 1.10)
    bil = fork(0.56, prot, deut, 0.76, 0.90)
    c.segment((TIP, y[2]), (0.40, y[2]), color="ink", width=1.2, dash="densely dashed")
    c.segment((0.40, y[2]), (0.40, bil), **ink)
    c.segment((0.40, bil), (0.56, bil), **ink)
    a = (y[2] + bil) / 2
    b = fork(0.26, y[1], a, TIP, 0.40)
    r = fork(0.13, y[0], b, TIP, 0.26)
    c.segment((0.04, r), (0.13, r), **ink)
    for k, (name, marks) in enumerate(ROWS):
        say(c, TIP + 0.05, y[k], name, pos="right")
        if k % 2 == 0:
            rect(c, 2.26, y[k] - STEP / 2, W - 0.04, y[k] + STEP / 2, fill=tint("muted", 0.90), color=None)
        for x, kind in zip(XS, marks, strict=True):
            if kind != ".":
                mark(c, kind, x, y[k])
    for x, t in zip(XS, (["partners", "inside"], ["parasites"], ["colonies"], ["two", "lives"]), strict=True):
        lines(c, x, 3.48, t)
