"""A1, Chapter 12, fig:a1-12-summary (summary.md). The chapter on one page: a foot, a life, a plan and a tree."""

from _a1_12 import CLEAR, CODE, acorn_worm, brittle, cucumber, feather, foot, larva, lines, oval, say, starfish, urchin, w  # noqa: F401
from _a1_02 import fish
from bhb.figlib import figure, tint

W, H = w(1), 3.55


@figure("a1-12-summary", size=(W, H), aspect="equal",
        alt="Four fields. One foot: a tube foot with its bladder; the bladder makes it long, muscle makes it short, glue holds it. One life: a larva with a small star on its left, an"
            " arrow, and a starfish; two sides become five. One plan: five small drawings of the groups. Relatives: a small tree of starfish, acorn worm and fish, with a question mark"
            " and a dashed line at the join of the fish.")
def summary(c):
    c.view(0, W, 0, H)
    m, h = 2.62, 1.8
    c.segment((m, 0.06), (m, H - 0.06), color="muted", width=0.8)
    c.segment((0.04, h), (W - 0.04, h), color="muted", width=0.8)
    for x, y, t in ((0.05, H - 0.14, "One foot"), (m + 0.13, H - 0.14, "One life"), (0.05, h - 0.17, "One plan"), (m + 0.13, h - 0.17, "Relatives")):
        say(c, x, y, "\\textbf{" + t + "}", pos="right")
    # one foot
    x = 0.55
    c.segment((x - 0.4, 2.0), (x + 0.4, 2.0), color="ink", width=0.9)
    c.polygon(oval(x, 2.012, 0.17, 0.022), fill="accent", color="accent", width=1.0)
    foot(c, (x, 2.65), (x, 2.02), (0.13, 0.13), wide=0.12)
    for y, p, t in ((2.93, (0.7, 2.93), "bladder: long"), (2.5, (0.63, 2.5), "muscle: short"), (2.07, (0.74, 2.03), "glue: holds")):
        say(c, 1.22, y, t, pos="right")
        c.path([(1.18, y), p], color="ink", width=0.6)
    # one life
    larva(c, 3.22, 2.72, 0.46, arm=0.22, band=False, wide=1.2)
    starfish(c, 3.06, 2.63, 0.14, fill="accent", grooves=False, mouth=False, width=0.4)
    c.path([(3.68, 2.72), (4.0, 2.72)], color="ink", width=1.2, arrow="->")
    starfish(c, 4.58, 2.68, 0.45, grooves=True)
    say(c, 3.22, 1.98, "two sides")
    say(c, 4.58, 1.98, "five sides")
    # one plan
    feather(c, 0.42, 0.98, 0.42)
    starfish(c, 1.29, 1.12, 0.28)
    brittle(c, 2.1, 1.12, 0.31)
    urchin(c, 0.75, 0.42, 0.2, spines=20)
    cucumber(c, 1.72, 0.42, 0.62)
    # relatives
    y = (1.2, 0.76, 0.3)
    c.path([(4.25, y[0]), (3.55, y[0]), (3.55, y[1]), (4.25, y[1])], color="ink", width=1.2)
    t = (y[0] + y[1]) / 2
    c.path([(3.55, t), (2.98, t), (2.98, y[2]), (4.25, y[2])], color="ink", width=1.2)
    c.segment((3.27, t), (3.27, y[2]), color="accent", width=1.6, dash="densely dashed")
    say(c, 3.13, 0.64, "\\textbf{?}", color="accent")
    starfish(c, 4.66, y[0] + 0.0, 0.2)
    acorn_worm(c, 4.66, y[1], 0.66, width=0.7)
    fish(c, 4.66, y[2], 0.52)
