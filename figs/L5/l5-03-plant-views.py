"""L5, Chapter 3, fig:l5-03-plant-views (04-views-that-decide.md). The seven views of a plant, on Bidens pilosa."""

from _l5_03 import CODE, LEAF, UNDER, bleaf, frame, fruit, head_front, head_side, line, put, ruler, say, w, weed  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.58
FW, FH, STEP = 1.36, 0.93, 1.19


@figure("l5-03-plant-views", size=(W, H), aspect="equal",
        alt="A weed in the middle, with a ruler beside it, and six frames round it. The frames show: the flower head from the front, the flower head from the side on its stalk, "
            "a ripe fruit with hooks, the upper side of a leaf, the lower side of the same leaf with raised veins, and a piece of stem where two leaves meet it.")
def plant_views(c):
    c.view(0, W, 0, H)
    left, right = 0.02, W - 0.02 - FW
    names = [["flower, front", "flower, side", "fruit"], ["leaf, upper side", "leaf, lower side", "stem"]]
    for j, x0 in enumerate((left, right)):
        for i in range(3):
            y1 = H - 0.02 - STEP * i
            y0 = y1 - FH
            frame(c, x0, y0, x0 + FW, y1)
            say(c, x0 + FW / 2, y0 - 0.12, names[j][i])
            x, y = x0 + FW / 2, (y0 + y1) / 2
            if (j, i) == (0, 0):
                head_front(c, x, y - 0.02, 0.42)
            elif (j, i) == (0, 1):
                head_side(c, x, y + 0.12, 0.42, stalk=0.95)
            elif (j, i) == (0, 2):
                fruit(c, (x - 0.30, y - 0.27), 0.86, -52, 1.3)
            elif i < 2:
                bleaf(c, (x, y0 + 0.04), 0.86, 0, 0.85, LEAF if i == 0 else UNDER, True, under=i == 1)
            else:
                node(c, x, y)
    x, y0 = W / 2 - 0.22, 0.42
    weed(c, x, y0, 2.98, 1.0)
    ruler(c, W / 2 + 0.80, y0, 1.7, 0.13, 6)
    say(c, W / 2, 0.10, "the whole plant")


def node(c, x, y):
    """A piece of stem with ridges, and the stalks of two leaves that meet it at one height."""
    for m in (1, -1):
        c.polygon([(x, y - 0.12), (x + m * 0.14, y - 0.06), (x + m * 0.62, y + 0.22), (x + m * 0.60, y + 0.30), (x + m * 0.10, y + 0.07)], fill=UNDER, color="ink", width=1.0)
    c.polygon([(x - 0.13, y - 0.45), (x + 0.13, y - 0.45), (x + 0.13, y - 0.08), (x + 0.15, y), (x + 0.12, y + 0.08), (x + 0.115, y + 0.45), (x - 0.115, y + 0.45), (x - 0.12, y + 0.08),
               (x - 0.15, y), (x - 0.13, y - 0.08)], fill=LEAF, color="ink", width=1.1)
    for a in (-0.045, 0.045):
        c.path([(x + a, y - 0.45), (x + a, y + 0.45)], color="ink", width=0.8)
    for i in range(9):
        yy = y - 0.40 + 0.095 * i
        for m in (1, -1):
            c.path([(x + m * 0.125, yy), (x + m * 0.18, yy + 0.03)], color="ink", width=0.6)
