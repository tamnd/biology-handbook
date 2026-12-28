"""A1, Chapter 2, fig:a1-02-summary (summary.md). Look, cut, sort."""

from _a1_02 import PALE, head, jellyfish, oval, roundworm, say, scaleworm_above, snail, w
from _layers import hollow, inner, middle, outer
from bhb.figlib import figure

W, H = w(1), 2.35
EDGES = [(0.02, 1.72), (1.82, 3.52), (3.62, W - 0.02)]


def cut(c, x, y, room):
    outer(c, oval(x, y, 0.27), width=0.6)
    middle(c, oval(x, y, 0.235), holes=[oval(x, y, room or 0.12)], step=0.06, size=0.018)
    if room:
        hollow(c, oval(x, y, room))
        if room < 0.2:
            middle(c, oval(x, y, 0.125), holes=[oval(x, y, 0.1)], step=0.05, size=0.015)
    inner(c, oval(x, y, 0.105), oval(x, y, 0.06), cells=0.05)


@figure("a1-02-summary", size=(W, H), aspect="equal",
        alt="Three panels. Look: a jellyfish with many mirrors and no front, and a scale worm with one mirror and a front. Cut: three round cuts with an outer, a "
            "middle and an inner layer, one with no cavity, one with a cavity between the layers, one with a cavity in the middle layer. Sort: a question mark that leads to a snail by "
            "a solid line and to a worm by a dashed line, with the words: a key gives a name, a tree gives relatives.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name in zip(EDGES, ("Look", "Cut", "Sort"), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.17, name)
    x = sum(EDGES[0]) / 2
    jellyfish(c, x, 1.66, 0.50)
    say(c, x, 1.28, "many mirrors")
    scaleworm_above(c, x - 0.04, 0.80, 0.95, fill=PALE, width=0.4)
    say(c, x, 0.42, "one mirror,")
    say(c, x, 0.24, "one front")
    x0 = EDGES[1][0]
    for k, (room, one, two) in enumerate(((0, "no", "cavity"), (0.19, "between", "layers"), (0.185, "in middle", "layer"))):
        y = 1.76 - 0.62 * k
        if k == 1:
            outer(c, oval(x0 + 0.38, y, 0.27), width=0.6)
            middle(c, oval(x0 + 0.38, y, 0.235), holes=[oval(x0 + 0.38, y, 0.18)], step=0.05, size=0.018)
            hollow(c, oval(x0 + 0.38, y, 0.18))
            inner(c, oval(x0 + 0.38, y, 0.105), oval(x0 + 0.38, y, 0.06), cells=0.05)
        else:
            cut(c, x0 + 0.38, y, room)
        say(c, x0 + 0.74, y + 0.09, one, pos="right")
        say(c, x0 + 0.74, y - 0.09, two, pos="right")
    x = sum(EDGES[2]) / 2
    c.path([(x - 0.45, 1.58), (x - 0.10, 1.80), (x + 0.18, 1.80)], color="ink", width=1.1)
    c.path([(x - 0.45, 1.58), (x - 0.10, 1.36), (x + 0.18, 1.36)], color="ink", width=1.1, dash="dashed")
    c.circle((x - 0.50, 1.58), 0.13, fill="white", color="ink", width=1.4)
    c.text((x - 0.50, 1.58), "?")
    snail(c, x + 0.44, 1.80, 0.42)
    roundworm(c, x + 0.44, 1.36, 0.44)
    for k, words in enumerate(("a key gives", "a name,", "a tree gives", "relatives")):
        say(c, x, 0.98 - 0.19 * k, words)
