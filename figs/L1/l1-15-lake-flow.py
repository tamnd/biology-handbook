"""L1, Chapter 15, fig:l1-15-lake-flow. Cedar Bog Lake and its energy, after Lindeman (1942). Data:
data/L1/energy-budgets, in calories per square centimetre there and ten times as many kilocalories per square metre
here."""

from _l1_15 import (BUDGETS, CODE, MUD, WATER, carp, heat, role, rows, snail, sun, w, weed, words)  # noqa: F401
from bhb.figlib import figure, tint

LAKE = rows(BUDGETS, "lakes.csv")[0]
P, H, C = (round(10 * float(LAKE[k])) for k in ("plants", "plant_eaters", "animal_eaters"))
assert (P, H, C) == (1113, 148, 31)


@figure("l1-15-lake-flow", size=(w(0.95), 3.2), aspect="equal",
        alt="A cut through a small shallow lake with a thick floor of brown mud, pondweed, a snail, a small fish and "
            "a sun above. Beside the lake three circles with the letters P, H and C stand one above the other. Next "
            "to them are the numbers 1,113, 148 and 31. Arrows between the circles get thinner from P to H to C, and "
            "at each circle a red wavy arrow points away and stands for heat.")
def lake_flow(c):
    c.view(0, 11, 0, 7)
    ground = [(0, 4.5), (0.5, 4.4), (0.9, 3.3), (1.8, 2.55), (4.2, 2.45), (5.3, 3.2), (5.8, 4.4), (6.2, 4.5)]
    c.polygon([(0.55, 4.25), (0.9, 3.3), (1.8, 2.55), (4.2, 2.45), (5.3, 3.2), (5.74, 4.25)], fill=WATER, color=None)
    c.polygon(ground + [(6.2, 0.4), (0, 0.4)], fill=MUD, color=None)
    c.path(ground, color="ink", width=1.0)
    c.segment((0.55, 4.25), (5.74, 4.25), color=tint("water", 0.1), width=1.0)
    words(c, 3.1, 1.35, "mud")
    for x, y, h in ((1.7, 2.6, 1.45), (2.3, 2.5, 1.6), (4.5, 2.62, 1.2)):
        weed(c, x, y, h, width=1.1)
    snail(c, 3.05, 2.62, 0.3)
    carp(c, 3.6, 3.65, 0.45, width=0.7)
    sun(c, 1.2, 6.0, 0.5)
    c.arrow((1.9, 5.55), (2.7, 4.6), color=tint("rna", 0.1), width=1.6)
    x = 8.1
    for y, letter, n in ((1.2, "P", P), (3.4, "H", H), (5.6, "C", C)):
        role(c, x, y, letter, 0.42)
        c.text((x - 0.5, y), f"{n:,}".replace(",", "{,}"), pos="left", gap=3)
        heat(c, x + 0.55, y, {"P": 1.9, "H": 1.35, "C": 0.95}[letter], 0, waves={"P": 4, "H": 3, "C": 2}[letter],
             amp=0.12, width={"P": 2.4, "H": 1.6, "C": 1.0}[letter])
    c.arrow((x, 1.68), (x, 2.92), color="ink", width=3.0)
    c.arrow((x, 3.88), (x, 5.12), color="ink", width=1.2)
    words(c, x + 1.6, 6.4, "heat", color="accent")
