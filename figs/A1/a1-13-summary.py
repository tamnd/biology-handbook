"""A1, Chapter 13, fig:a1-13-summary (summary.md). The rod, the change, the relatives."""

from _a1_13 import DARK, GREY, MIDDLE, PALE, bag, baglet, fishlet, head, larva, say, slip, small_bend, tree, w
from bhb.figlib import figure

W, H = w(1), 2.45
EDGES = [(0.02, 1.74), (1.82, 3.54), (3.62, W - 0.02)]


def the_rod(c, x):
    small_bend(c, x, 1.60, 1.25, 1.3, 0.32)
    say(c, x, 1.26, "with a rod: a bend")
    y = 0.74
    c.rounded_rect(x - 0.36, y - 0.23, x + 0.36, y + 0.23, 0.10, fill=PALE, color="ink", width=0.9)
    c.rounded_rect(x - 0.30, y + 0.05, x + 0.30, y + 0.17, 0.03, fill=DARK, color="ink", width=0.6)
    c.rounded_rect(x - 0.30, y - 0.17, x + 0.30, y - 0.05, 0.03, fill=MIDDLE, color="ink", width=0.6)
    say(c, x, 0.34, "without: short")
    say(c, x, 0.16, "and thick")


def change(c, x):
    larva(c, x, 1.82, 1.45, slits=False)
    c.arrow((x, 1.56), (x, 1.32), color="ink", width=1.6)
    c.rounded_rect(x - 0.62, 0.52, x + 0.62, 0.62, 0.02, fill=GREY, color="ink", width=0.8)
    bag(c, x + 0.02, 0.62, 0.66)
    say(c, x, 0.34, "the rod goes,")
    say(c, x, 0.16, "the slits stay")


def relatives(c, x):
    ys = (1.86, 1.42, 0.98)
    t = x + 0.10
    tree(c, [(t, y) for y in ys], [(x - 0.22, ("t", 0), ("t", 1)), (x - 0.56, ("n", 0), ("t", 2))])
    fishlet(c, t + 0.30, ys[0], 0.46)
    baglet(c, t + 0.26, ys[1], 0.38)
    slip(c, t + 0.30, ys[2], 0.50)
    say(c, x, 0.60, "sea squirts, not")
    say(c, x, 0.42, "lancelets, are")
    say(c, x, 0.24, "nearest to you")


@figure("a1-13-summary", size=(W, H), aspect="equal",
        alt="Three panels. The rod: a body with a rod in the middle bends when one side pulls, and a body without a rod gets short. The change: a "
            "tadpole-like larva with a rod, an arrow, and a bag with two openings on a wall. The relatives: a small tree in which lancelets branch off "
            "first, and tunicates and vertebrates share the last fork.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("The rod", "The change", "The relatives"), (the_rod, change, relatives), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
