"""P1, Chapter 15, fig:p1-15-rice-rows (06-when-every-plant-is-the-same.md). (a) The planting pattern in Yunnan:
rows of sticky rice set among rows of a hybrid. (b) What the sticky rice gained, with its own plot set to 100."""

import numpy as np

from _p1_15 import head, say, w, GREY
from bhb.figlib import tint
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.25

ALT = ("Two panels. (a) A field seen from above, rows top to bottom: four rows of small plain circles, one row of "
       "larger dotted circles, four plain rows, one dotted row, four plain rows. Plain rows are labelled hybrid rice, "
       "dotted rows sticky rice. (b) Two pairs of bars for the sticky rice, its own plot set to 100. Severity of "
       "blast: 100 by itself, 6 in the mixture. Grain: 100 by itself, 189 in the mixture.")

ROWS = [0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0]       # 0 hybrid, 1 sticky


def field(c):
    x0, x1 = 0.42, 2.30
    ytop, ybot = 3.02, 0.92
    xs = np.linspace(x0, x1, 7)
    for r, kind in enumerate(ROWS):
        y = ytop - (ytop - ybot) * r / (len(ROWS) - 1)
        if kind == 0:
            for x in xs:
                c.circle((x, y), 0.045, fill=tint("ink", 0.55), color=None)
        else:
            for x in xs:
                c.circle((x, y), 0.078, fill=tint("accent", 0.35), color="accent", width=0.9, dash="dashed")
    # a small key below the field
    c.circle((0.52, 0.55), 0.045, fill=tint("ink", 0.55), color=None)
    say(c, 0.62, 0.55, "hybrid rice", pos="right")
    c.circle((0.52, 0.28), 0.078, fill=tint("accent", 0.35), color="accent", width=0.9, dash="dashed")
    say(c, 0.62, 0.28, "sticky rice", pos="right")


def bars(c):
    f = ph.Frame(c, (0, 4), (0, 200), box=(3.12, 0.95, W - 0.12, H - 0.30))
    f.axes("", "", xticks=(), yticks=(0, 100, 200), xticklabels=(), yticklabels=("0", "100", "200"),
           grid=False, over=(0.10, 0.10))
    # the reference line of the sticky rice on its own plot
    c.segment(f(0, 100), f(4, 100), color=GREY, width=0.6, dash="dashed")
    spec = [(0.65, 100, "muted", "100"), (1.25, 6, "accent", "6"),
            (2.55, 100, "muted", "100"), (3.15, 189, "accent", "189")]
    bw = 0.42
    for cx, val, col, lab in spec:
        p0 = f(cx - bw / 2, 0)
        p1 = f(cx + bw / 2, val)
        c.polygon([(p0[0], p0[1]), (p1[0], p0[1]), (p1[0], p1[1]), (p0[0], p1[1])],
                  fill=tint(col, 0.25 if col == "accent" else 0.55), color="ink", width=0.7)
        say(c, f(cx, 0)[0], p1[1] + 0.10, lab)
    say(c, f(0.95, 0)[0], f(0, 0)[1] - 0.20, "blast")
    say(c, f(2.85, 0)[0], f(0, 0)[1] - 0.20, "grain")
    # a key for the two kinds of bar
    kx = f(0.2, 0)[0]
    for dy, col, lab in ((0.0, "muted", "by itself"), (-0.24, "accent", "in mixture")):
        yy = H - 0.42 + dy
        c.polygon([(kx, yy), (kx + 0.12, yy), (kx + 0.12, yy + 0.12), (kx, yy + 0.12)],
                  fill=tint(col, 0.25 if col == "accent" else 0.55), color="ink", width=0.6)
        say(c, kx + 0.17, yy + 0.06, lab, pos="right")


@figure("p1-15-rice-rows", size=(W, H), aspect="equal", alt=ALT)
def rice_rows(c):
    c.view(0, W, 0, H)
    field(c)
    bars(c)
    head(c, 0.24, H - 0.14, "(a)")
    head(c, 2.95, H - 0.14, "(b)")
