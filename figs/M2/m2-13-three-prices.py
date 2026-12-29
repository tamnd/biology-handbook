"""M2, Chapter 13, fig:m2-13-three-prices. The milestone figure: one gram of nitrogen as ammonium, urea and uric acid."""

from _m2_13 import ammonium, dog, goldfish, heap, hen, inch, lines, urea, uric
from bhb.figlib import figure, tint

X = (1.5, 3.05, 4.6)
WATER = (0.48, 0.12, 0.0)          # litres for one gram of nitrogen at 0.300 mol of particles in a litre
ATP = (0.0, 143.0, 196.0)          # millimoles of ATP for one gram of nitrogen
SIDE = 0.66 / 0.48**0.5            # the side of a tank of one litre, so that the areas are to scale
COIN = 0.041                       # the height of a coin that stands for 10 millimoles


def stack(c, x, y, amount, w=0.46):
    """Coins of 10 millimoles, one on the other; the top one is cut to the rest."""
    k, left = 0, amount / 10
    while left > 0.01:
        h = COIN * min(1.0, left)
        c.rounded_rect(x - w / 2, y + k * COIN, x + w / 2, y + k * COIN + h, 0.4 * h, fill=tint("energy", 0.8), color="energy", width=0.8, layer=4)
        k, left = k + 1, left - 1


@figure(
    "m2-13-three-prices",
    size=(5.35, 3.6),
    alt=(
        "Three columns: goldfish, dog and hen. First row: ammonium with one full disc, urea with two, uric acid with"
        " four. Second row: tanks for the water that one gram of nitrogen takes along, 0.48 litres, 0.12 litres, and a"
        " small white heap. Third row: stacks of ATP, none, 143 and 196 millimoles."
    ))
def prices(c):
    inch(c)
    goldfish(c, (X[0] + 0.03, 3.13), 0.62)
    dog(c, (X[1] - 0.06, 2.86), 0.52)
    hen(c, (X[2], 2.86), 0.54)
    ammonium(c, X[0], 2.32)
    urea(c, X[1], 2.27, 0.22)
    uric(c, X[2] - 0.14, 2.27, 0.2)
    lines(c, (0.0, 2.3), "the|molecule", pos="right", align="left")
    for x, w in zip(X, ("ammonium", "urea", "uric acid"), strict=True):
        c.text((x, 1.83), w)
    c.segment((0.0, 1.69), (5.2, 1.69), color="light", width=0.8)
    # the water
    y = 0.95
    lines(c, (0.0, 1.27), "the water|for 1 g|of nitrogen", pos="right", align="left")
    for x, v, w in zip(X, WATER, ("0.48 L", "0.12 L", "next to none"), strict=True):
        s = SIDE * v**0.5
        if v:
            c.path([(x - 0.33, y), (x - 0.33 + s, y), (x - 0.33 + s, y + s), (x - 0.33, y + s)], closed=True, fill=tint("water", 0.7), color="water", width=1.0)
            c.text((x - 0.33 + s, y + s / 2), w, pos="right", gap=4)
        else:
            heap(c, x, y, 0.42, 0.17)
            c.text((x, y + 0.34), w)
        c.segment((x - 0.42, y), (x + 0.5, y), color="muted", width=1.1)
    c.segment((0.0, 0.83), (5.2, 0.83), color="light", width=0.8)
    # the ATP
    y = -0.15
    lines(c, (0.0, 0.27), "the ATP;|one coin is|10 mmol", pos="right", align="left")
    for x, v, w in zip(X, ATP, ("none", "143 mmol", "196 mmol"), strict=True):
        stack(c, x - 0.16, y, v)
        c.segment((x - 0.42, y), (x + 0.5, y), color="muted", width=1.1)
        if v:
            c.text((x + 0.07, y + 0.32), w, pos="right", gap=4)
        else:
            c.text((x, y + 0.16), w)
