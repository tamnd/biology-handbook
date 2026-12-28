"""F12, Chapter 8, fig:f12-08-summary (summary.md). The crack, the grass, the tree."""

from _f12_08 import RED, SOIL, WATER, dandelion, grass, head, oval, rect, say, slabs, tint, tree, w
from bhb.figlib import figure

W, H = w(1), 2.46
EDGES = [(0.02, 1.76), (1.84, 3.52), (3.60, W - 0.02)]


def crack(c, x):
    rect(c, x - 0.78, 0.36, x + 0.78, 0.98, SOIL)
    slabs(c, x - 0.78, x + 0.78, 0.80, 0.98, [(x, 0.13)])
    rect(c, x - 0.065, 0.80, x + 0.065, 0.97, SOIL)
    dandelion(c, x, 0.99, 0.48, 0.72, 1.0, 0.04)
    for u, v in ((-0.62, 0.62), (-0.40, 0.48), (-0.22, 0.66), (0.18, 0.50), (0.40, 0.65), (0.61, 0.47)):
        c.polygon(oval(x + u, v, 0.035, 0.024, 14), fill="ink", color=None)
    say(c, x, 0.19, "seeds that wait")


def mown(c, x):
    rect(c, x - 0.74, 0.36, x + 0.74, 0.56, SOIL)
    grass(c, x, 0.56, 1.30, 1.0, 1.42, thick=0.075)
    c.path([(x - 0.76, 1.42), (x + 0.76, 1.42)], color="ink", width=1.2, dash="dashed")
    say(c, x, 1.60, "the mower")
    say(c, x, 0.19, "the growing point")


def shade(c, x):
    rect(c, x - 0.74, 0.40, x + 0.74, 0.54, tint(RED, 0.10))
    rect(c, x - 0.40, 0.40, x + 0.74, 0.54, tint(WATER, 0.35))
    c.path([(x - 0.74, 0.54), (x + 0.74, 0.54)], color="ink", width=1.0)
    tree(c, x + 0.17, 0.54, 1.06, 0.50, "sum", 1.0, 0.13)
    say(c, x - 0.52, 0.20, "40 °C")
    say(c, x + 0.20, 0.20, "27 °C")


@figure("f12-08-summary", size=(W, H), aspect="equal",
        alt="Three panels. The crack: a small plant with a yellow flower between two slabs, and seeds in the soil below. The grass: a grass plant with a red dot at the soil, under a "
            "dashed line. The tree: a street tree, with 27 degrees Celsius in its shade and 40 degrees Celsius beside it.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("The crack", "The grass", "The tree"), (crack, mown, shade), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.18, name)
        draw(c, (x0 + x1) / 2)
