"""F6, Chapter 12, fig:f6-12-summary (summary.md). From one rule to a world, its tests, and the living thing."""

from _f6_12 import BLACK, BLINKER, JUMP, LEAF, NEW, WALK, around, head, hexagon, lattice, say, skin, small, square, step, sweep, w, world
from bhb.figlib import figure

W, H = w(1), 3.50


@figure("f6-12-summary", size=(W, H), aspect="equal",
        alt="Six pictures in a ring of arrows: a square with its neighbours, a row that becomes a column, a die "
            "with rows of circles, two uneven lines over time, a right and a lopsided shape, and a patch of six-"
            "sided scales. The last arrow leads back to the first picture.")
def summary(c):
    c.view(0, W, 0, H)
    x = [0.86, 2.645, 4.43]
    top, low = 2.42, 0.62
    s = 0.17
    # one rule
    world(c, x[0] - 1.5 * 0.27, top - 1.5 * 0.27, ["#..", "..#", ".#."], 0.27)
    square(c, x[0] - 0.135, top - 0.135, 0.27, fill=None, color="accent", width=2.2)
    # read old, write new
    world(c, x[1] - 0.63, top - 0.27, BLINKER[1:4], 0.108 * 1.05)
    world(c, x[1] + 0.63 - 5 * 0.1134, top - 0.27, step(BLINKER)[1:4], 0.1134)
    # chance and a seed
    c.rounded_rect(x[2] - 0.66, top - 0.23, x[2] - 0.20, top + 0.23, 0.07, fill="white", color="ink", width=1.2)
    for a, b in ((-0.12, -0.12), (0.12, 0.12), (0, 0), (-0.12, 0.12), (0.12, -0.12)):
        c.circle((x[2] - 0.43 + a, top + b), 0.035, n=20, fill="ink", color=None)
    for r, row in enumerate(("0110", "1110", "1111")):
        for k, ch in enumerate(row):
            c.circle((x[2] + 0.06 + 0.18 * k, top + 0.18 - 0.18 * r), 0.072, n=30, fill="accent" if ch == "1" else "white", color="ink", width=0.8)
    # many runs
    ox, oy = x[2] - 0.56, low - 0.36
    c.arrow((ox, oy), (ox + 1.20, oy), width=0.9)
    c.arrow((ox, oy), (ox, oy + 0.80), width=0.9)
    for data, col, wide in ((JUMP, "ink", 0.9), (WALK, "accent", 1.2)):
        c.path([(ox + 1.08 * i / 60, oy + 0.70 * v) for i, v in enumerate(data[:61])], color=col, width=wide)
    # test the rule
    world(c, x[1] - 0.66, low - 0.28, step(BLINKER)[0:5], 0.112)
    world(c, x[1] + 0.66 - 0.56, low - 0.28, sweep(BLINKER, 5), 0.112)
    c.path([(x[1] + 0.10 - 0.05, low - 0.33), (x[1] + 0.66 + 0.05, low + 0.33)], color="accent", width=1.8)
    # compare with life
    r = 0.115
    colours, spots = skin(5, 6, 30, seed=2), lattice(5, 6, r * 3 ** 0.5)
    for key, (a, b) in spots.items():
        c.polygon(hexagon(x[0] - 0.55 + a, low - 0.34 + b, r), fill=LEAF if colours[key] else BLACK, color="white", width=0.8)
    for k, words in enumerate(("one rule", "read old, write new", "chance and a seed")):
        head(c, x[k], 3.18, words)
    for k, words in enumerate(("compare with life", "test the rule", "many runs")):
        head(c, x[k], 1.36, words)
    c.arrow((x[0] + 0.56, top), (x[1] - 0.76, top), width=1.6)
    c.arrow((x[1] + 0.76, top), (x[2] - 0.78, top), width=1.6)
    c.arrow((x[2], top - 0.42), (x[2], 1.52), width=1.6)
    c.arrow((x[2] - 0.72, low), (x[1] + 0.80, low), width=1.6)
    c.arrow((x[1] - 0.80, low), (x[0] + 0.76, low), width=1.6)
    c.arrow((x[0], 1.52), (x[0], top - 0.50), color="accent", width=1.6)
    say(c, x[0] + 0.12, 1.74, "change one rule", pos="right", color="accent")
