"""L5, Chapter 12, fig:l5-12-transect (03-a-line-across-a-change.md). A rice bund from the village to the canal with twelve
squares, and the cover of three plants in them. An example with made-up numbers."""

from _l5_12 import BLUE, CODE, GREEN, WOOD, frame, grass, lines, tree, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.55
X0, STEP = 1.2, 0.325                        # the first square, and 5 m on paper
AT = list(range(0, 60, 5))                   # metres from the last house
COVER = {                                    # percent of the square under each plant, made up
    "goosegrass": [60, 55, 50, 40, 25, 15, 10, 5, 0, 0, 0, 0],
    "whiteweed": [0, 5, 10, 25, 40, 45, 40, 30, 20, 10, 0, 0],
    "false daisy": [0, 0, 0, 0, 0, 0, 5, 10, 25, 40, 55, 60],
}
assert all(len(v) == len(AT) for v in COVER.values())
HIGH = 0.72                                  # inches for 100 percent


@figure("l5-12-transect", size=(W, H), aspect="equal",
        alt="Above, a side view of a rice bund from a house on the left to a canal on the right, with twelve small"
            " squares, every 5 m from 0 to 55 m. Below, three rows of bars show the cover in each square. Goosegrass falls"
            " from 60 percent at 0 m to nothing from 40 m on. Whiteweed is absent at 0 m, highest with 45 percent at 25 m,"
            " and absent from 50 m on. False daisy starts at 30 m and rises to 60 percent at 55 m.")
def transect(c):
    c.view(0, W, 0, H)
    g = 2.72
    xe = X0 + STEP * 11 + 0.18
    c.polygon([(0.05, g - 0.14), (xe - 0.02, g - 0.14), (xe - 0.02, g - 0.02), (xe - 0.1, g), (0.05, g)], fill=tint(WOOD, 0.55), color="ink", width=0.8)
    c.polygon([(xe - 0.02, g - 0.14), (W - 0.04, g - 0.14), (W - 0.04, g - 0.06), (xe - 0.02, g - 0.06)], fill=tint(BLUE, 0.45), color="ink", width=0.6)
    c.polygon([(0.2, g), (0.8, g), (0.8, g + 0.34), (0.2, g + 0.34)], fill=tint(WOOD, 0.8), color="ink", width=0.8)
    c.polygon([(0.12, g + 0.34), (0.88, g + 0.34), (0.5, g + 0.62)], fill=tint("accent", 0.5), color="ink", width=0.8)
    c.polygon([(0.43, g), (0.57, g), (0.57, g + 0.22), (0.43, g + 0.22)], fill="white", color="ink", width=0.6)
    for k, m in enumerate(AT):
        x = X0 + STEP * k
        for name, colour, tall in (("goosegrass", GREEN, 0.14), ("whiteweed", GREEN, 0.26), ("false daisy", GREEN, 0.19)):
            if COVER[name][k] == max(COVER[n][k] for n in COVER):
                grass(c, x + 0.11, g, tall, color=colour)
        c.segment((x - 0.09, g + 0.015), (x + 0.09, g + 0.015), color="accent", width=2.6)
        if m % 10 == 0:
            c.text((x, g - 0.26), f"\\strut {m} m", color="mutedtext")
    c.text((0.5, g + 0.75), "\\strut village")
    c.text((W - 0.3, g + 0.36), "\\strut canal")
    c.text((X0 + 5.5 * STEP, g + 0.55), "\\strut a square every 5 m", color="accent")
    for j, (name, row) in enumerate(COVER.items()):
        y = 1.72 - 0.76 * j
        c.segment((X0 - 0.14, y), (xe - 0.02, y), color="ink", width=0.8)
        c.segment((X0 - 0.14, y), (X0 - 0.14, y + 0.6 * HIGH), color="ink", width=0.8)
        c.text((X0 - 0.19, y + 0.6 * HIGH), "\\strut 60\\,\\%", pos="left", color="mutedtext")
        c.text((X0 - 0.19, y + 0.03), "\\strut 0", pos="left", color="mutedtext")
        for k, v in enumerate(row):
            x = X0 + STEP * k
            if v:
                c.polygon([(x - 0.1, y), (x + 0.1, y), (x + 0.1, y + HIGH * v / 100), (x - 0.1, y + HIGH * v / 100)], fill=tint(GREEN, 0.4), color="ink", width=0.6)
            else:
                c.circle((x, y + 0.035), 0.018, color=None, fill="ink", n=8)
        c.text((X0 + 5.5 * STEP, y - 0.15), "\\strut " + name)
