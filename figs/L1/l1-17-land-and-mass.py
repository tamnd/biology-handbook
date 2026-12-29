"""L1, Chapter 17, fig:l1-17-land-and-mass. The land that is neither ice nor barren, one square for each million square
kilometres (Our World in Data), and the mass of mammals in million tonnes (Greenspoon and co-workers, 2023)."""

from _l1_17 import CODE, bars, box, tint, w, words  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.2
LAND = [("livestock", 38, tint("membrane", 0.62)), ("crops", 10, tint("membrane", 0.05)), ("forest", 40, tint("plastid", 0.15)), ("shrubs", 14, tint("plastid", 0.65)), ("towns and roads", 1, "ink")]
MASS = [("livestock", 630, tint("membrane", 0.62), "ink"), ("people", 390, tint("ink", 0.45), "ink"), ("wild, in the sea", 40, "water", "ink"), ("wild, on land", 20, "plastid", "ink")]
CELL, ROWS = 0.205, 10


@figure("l1-17-land-and-mass", size=(W, H), aspect="equal",
        alt="Left, a grid of 103 squares: 38 for livestock, 10 for crops, 40 for forest, 14 for shrubs and 1 for towns and roads. Right, bars of the mass of mammals in million tonnes:"
            " livestock 630, people 390, wild in the sea 40, wild on land 20.")
def land_and_mass(c):
    c.view(0, W, 0, H)
    words(c, 0.02, 3.05, "land, million km²", pos="right", color="mutedtext")
    k, top = 0, 2.86
    for _, n, colour in LAND:
        for _ in range(n):
            i, j = divmod(k, ROWS)
            x, y = 0.06 + i * CELL, top - (j + 1) * CELL
            box(c, x, x + 0.86 * CELL, y, y + 0.86 * CELL, colour, width=0.4)
            k += 1
    for m, (name, n, colour) in enumerate(LAND):
        x, y = (0.06, 1.02, 2.00)[m % 3] if m < 3 else (0.06, 1.02)[m - 3], 0.54 if m < 3 else 0.28
        box(c, x, x + 0.13, y - 0.065, y + 0.065, colour, width=0.4)
        words(c, x + 0.14, y, f"{name} {n}", pos="right")
    words(c, 3.02, 3.05, "mammals, million tonnes", pos="right", color="mutedtext")
    bars(c, 3.06, 4.82, 2.62, MASS, 630, thick=0.22, step=0.56)
