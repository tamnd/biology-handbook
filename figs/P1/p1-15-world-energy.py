"""P1, Chapter 15, fig:p1-15-world-energy (01-a-few-grasses-on-most-plates.md). The share of food energy by crop, for the
world and for Viet Nam, from the FAO food balance sheets of 2024. The three grasses stand in the accent colour with dots."""

from _p1_15 import CODE, PALE, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.56
X0, X1 = 1.66, 5.14          # the bar area in x
PMAX = 45.0                  # the share scale, percent
BAR = 0.10
STEP = 0.166
GRASS = ("rice", "wheat", "maize")

WORLD = [("wheat", 18.0), ("rice", 17.0), ("vegetable oils", 10.6), ("sugar and sweeteners", 7.8),
         ("maize", 4.7), ("cassava", 2.3), ("potatoes", 2.0), ("other plants", 19.7), ("animal foods", 17.9)]
VIET = [("rice", 43.4), ("maize", 4.1), ("wheat", 3.9), ("cassava", 1.0), ("potatoes", 0.2)]


def xof(p):
    return X0 + (X1 - X0) * p / PMAX


def row(c, y, name, value):
    grass = name in GRASS
    x = xof(value)
    fill = tint("accent", 0.52) if grass else PALE
    c.rounded_rect(X0, y - BAR / 2, max(x, X0 + 0.012), y + BAR / 2, 0.015,
                   fill=fill, color="accent" if grass else "ink", width=0.8)
    if grass:
        rs = sh.rng(CODE, "dots" + name)
        for _ in range(max(2, int((x - X0) / 0.14))):
            dx = rs.uniform(X0 + 0.05, x - 0.04)
            c.circle((dx, y + rs.uniform(-0.03, 0.03)), 0.015, fill="accent", color=None)
    say(c, X0 - 0.09, y, name, pos="left")
    say(c, x + 0.07, y, f"{value:.1f}", pos="right", color="accent" if grass else "mutedtext")


@figure("p1-15-world-energy", size=(W, H), aspect="equal",
        alt="Two bar charts with one scale, the share of food energy in percent. Panel a, the world: wheat 18.0, rice 17.0, "
            "vegetable oils 10.6, sugar and sweeteners 7.8, maize 4.7, cassava 2.3, potatoes 2.0, other plants 19.7, animal "
            "foods 17.9. Panel b, Viet Nam: rice 43.4, maize 4.1, wheat 3.9, cassava 1.0, potatoes 0.2. The three grasses are "
            "drawn in the accent colour with dots, and the other bars are plain.")
def world_energy(c):
    c.view(0, W, 0, H)
    c.segment((X0, 0.34), (xof(40), 0.34), color="light", width=0.6)
    for p in (0, 10, 20, 30, 40):
        x = xof(p)
        c.segment((x, 0.30), (x, 0.38), color="light", width=0.6)
        say(c, x, 0.17, str(p), color="mutedtext")
    say(c, (X0 + X1) / 2, 0.02, "share of food energy, percent", color="mutedtext")
    y = H - 0.18
    c.text((0.0, y), r"\strut\textbf{(a) the world}", pos="right")
    y -= 0.23
    for name, value in WORLD:
        row(c, y, name, value)
        y -= STEP
    y -= 0.07
    c.text((0.0, y), r"\strut\textbf{(b) Viet Nam}", pos="right")
    y -= 0.23
    for name, value in VIET:
        row(c, y, name, value)
        y -= STEP
