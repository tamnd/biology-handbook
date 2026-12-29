"""L1, Chapter 9, fig:l1-09-glued-spiders (06-prey-on-the-watch.md). Three cages with grasshoppers, and what the spider changes."""

from _l1_09 import CODE, grass, grasshopper, herb, lines, rect, say, spider, w  # noqa: F401
from bhb.figlib import figure

W, H = w(0.95), 3.6
CAGES = (0.98, 2.52, 4.06)
HALF = 0.66


def cage(c, x, kind):
    y0, y1 = 2.10, 3.38
    c.segment((x - HALF, y0), (x + HALF, y0), color="ink", width=1.2)
    c.path([(x - HALF, y0), (x - HALF, y1), (x + HALF, y1), (x + HALF, y0)], color="muted", width=0.9, dash="dashed")
    grass(c, x - 0.32, y0, 0.92, width=1.4)
    herb(c, x + 0.27, y0, 0.74)
    if kind == 0:
        grasshopper(c, x - 0.34, y0 + 0.36, 0.30, angle=80)
        grasshopper(c, x - 0.17, y0 + 0.60, 0.27, angle=66)
    else:
        grasshopper(c, x + 0.44, y0 + 0.26, 0.27, angle=14)
        grasshopper(c, x + 0.10, y0 + 0.47, 0.27, angle=-14, mirror=True)
        spider(c, x - 0.24, y0 + 0.98, 0.46, -35, glued=kind == 1)


@figure("l1-09-glued-spiders", size=(W, H), aspect="equal",
        alt="Three cages side by side, each with a grass stem and herbs, and under them bars. Cage 1, no spider: grasshoppers on the grass, density set to 100. Cage 2, spider with a closed mouth:"
            " grasshoppers on the herbs, density 80. Cage 3, hunting spider: grasshoppers on the herbs, density 71. A second row of bars shows the share of grass in the food of grasshoppers: 91"
            " percent without a spider and 32.5 percent with one.")
def glued(c):
    c.view(0, W, 0, H)
    for k, (x, name) in enumerate(zip(CAGES, (["no", "spider"], ["spider with", "closed mouth"], ["spider", "hunting"]), strict=True)):
        cage(c, x, k)
        lines(c, x, 1.98, name)
    say(c, 0.06, 1.60, "grasshoppers left, without a spider = 100", pos="right", gap=0, color="mutedtext")
    base, tall = 0.95, 0.50
    c.segment((0.2, base), (W - 0.2, base), color="ink", width=0.8)
    for x, v in zip(CAGES, (100, 80, 71), strict=True):
        rect(c, x - 0.20, base, x + 0.20, base + tall * v / 100, fill="accent", color="ink", width=0.8)
        say(c, x + 0.27, base + tall * v / 100 - 0.10, f"{v}", pos="right", gap=0)
    say(c, 0.06, 0.78, "share of grass in the food", pos="right", gap=0, color="mutedtext")
    x0, long = CAGES[0] + 0.75, 2.6
    for y, v, one, name in ((0.50, 91, "91\\,\\%", "without a spider"), (0.17, 32.5, "32.5\\,\\%", "with a spider")):
        rect(c, x0, y - 0.10, x0 + long, y + 0.10, fill="white", color="ink", width=0.8)
        rect(c, x0, y - 0.10, x0 + long * v / 100, y + 0.10, fill="plastid", color="ink", width=0.8)
        say(c, x0 - 0.08, y, name, pos="left", gap=0)
        say(c, x0 + long + 0.06, y, one, pos="right", gap=0)
