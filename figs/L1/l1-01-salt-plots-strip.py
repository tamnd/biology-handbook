"""L1, Chapter 1, fig:l1-01-salt-plots-strip. One block of the experiment of Kaspari and others (2009) in four steps. The
panels match mech:l1-01-salt-plots. The numbers of animals are drawn for the idea."""

from _l1_01 import CODE, SOIL, ant, drop, litter, slab, termite, turned, w, words  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of the mechanism
BOX = ((0.0, 1.9), (2.3, 4.2))


def block(p, leaves, first=True):
    p.view(-0.3, 4.5, -0.45, 1.95)
    for k, (x0, x1) in enumerate(BOX):
        slab(p, x0, x1, 0, 1.9, SOIL, width=1.0)
        litter(p, x0 + 0.03, x1 - 0.03, 0.03, 1.87, leaves[k], seed=11 + k, s=0.24, edge="muted")
        words(p, (x0 + x1) / 2, -0.25, ("water", "salt")[k])


def bottle(c, x, y):
    def at(pts):
        return turned(pts, x, y, 0.85, 118)
    c.spline(at([(-0.28, -0.75), (-0.28, 0.1), (-0.1, 0.32), (-0.1, 0.55), (0.1, 0.55), (0.1, 0.32), (0.28, 0.1),
                 (0.28, -0.75)]), color="ink", width=0.9, closed=True, fill=tint("water", 0.6))


@figure("l1-01-salt-plots-strip", size=(w(1), 3.5), panels=4, cols=2, aspect="equal",
        alt="Four panels, each with two squares of leaf litter side by side, the left one marked water and the right one"
            " marked salt. Panel a, day 0: both squares have the same leaves and one ant each. Panel b, every second day: a"
            " bottle pours over each square, and the right drops carry white grains. Panel c, the animals: the left square"
            " has two ants, the right square has four ants and three pale termites. Panel d, the harvest: the left square"
            " has much litter left, the right square has less.")
def salt_plots_strip(p1, p2, p3, p4):
    full = (30, 30)
    block(p1, full)
    ant(p1, 0.95, 0.95, 0.33, 30, fill="accent")
    ant(p1, 3.25, 0.95, 0.33, 150, fill="accent")
    p1.caption = "day 0"
    block(p2, full)
    for k, (x0, _) in enumerate(BOX):
        bottle(p2, x0 + 1.42, 1.45)
        for q, v in ((0.62, 0.95), (0.86, 0.68), (0.4, 0.62), (0.68, 0.36)):
            drop(p2, x0 + q, v, 0.15)
            if k:
                p2.circle((x0 + q, v - 0.02), 0.055, fill="white", color="ink", width=0.4)
    p2.caption = "every second day"
    block(p3, (27, 22))
    for x, y, t in ((0.55, 1.35, 20), (1.3, 0.55, 200), (2.7, 1.45, -30), (3.75, 1.5, 100), (2.75, 0.4, 60),
                    (3.8, 0.42, 170)):
        ant(p3, x, y, 0.3, t, fill="accent")
    for x, y, t in ((3.25, 1.3, 70), (3.1, 0.75, 10), (3.42, 0.25, -20)):
        termite(p3, x, y, 0.3, t)
    p3.caption = "the animals"
    block(p4, (24, 8))
    p4.caption = "the harvest"
