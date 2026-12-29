"""E4, Chapter 14, fig:e4-14-summary (summary.md). The chapter in four fields."""

from _e4_14 import CLAY, NEW, OLD, box, column_dots, crater_rings, dark_sun, fern, line, say, steps, w
from bhb.figlib import figure

W, H = w(1), 3.5


@figure("e4-14-summary", size=(W, H), aspect="equal",
        alt="Four fields. What happened: a layer of clay and a crater with two rings; iridium, 180 km, one day. What killed: a sun behind a cloud over a fern; dark and cold for years, then "
            "warm. The lavas: a hill with steps; began before, went on after. The last finds: three columns of dots below a line; few finds, large gap.")
def summary(c):
    c.view(0, W, 0, H)
    mx, my = W / 2, H / 2
    line(c, (mx, 0.08), (mx, H - 0.08), color="muted", width=0.8)
    line(c, (0.05, my), (W - 0.05, my), color="muted", width=0.8)
    for x, y, t in ((0.08, H - 0.14, "what happened"), (mx + 0.12, H - 0.14, "what killed"), (0.08, my - 0.18, "the lavas"), (mx + 0.12, my - 0.18, "the last finds")):
        say(c, x, y, t, pos="right", color="mutedtext")
    y = 2.62
    box(c, 0.25, y - 0.4, 1.0, y - 0.04, OLD)
    box(c, 0.25, y + 0.03, 1.0, y + 0.38, NEW)
    box(c, 0.25, y - 0.04, 1.0, y + 0.03, CLAY, width=0.4)
    crater_rings(c, 1.85, y, 0.38)
    say(c, 0.62, 1.98, "iridium")
    say(c, 1.85, 1.98, "180 km, one day")
    dark_sun(c, 3.35, 2.72, 1.0)
    fern(c, 4.45, 2.28, 0.72)
    say(c, 3.97, 1.98, "dark, cold years, then warm")
    steps(c, 1.32, 0.6, 1.5)
    say(c, 1.32, 0.3, "began before, went on after")
    top = 1.28
    line(c, (3.0, top), (4.95, top), width=1.6)
    for x, d in ((3.35, (0.03, 0.09, 0.17, 0.24, 0.33, 0.41, 0.52, 0.6, 0.7)), (3.97, (0.17, 0.36, 0.5, 0.68)), (4.6, (0.42, 0.66))):
        column_dots(c, x, top, d, r=2.0)
    say(c, 3.97, 0.3, "few finds, large gap")
