"""B1, Chapter 5, fig:b1-05-summary (summary.md). The jar, the lists of givers and takers, and the shared meal."""

from _b1_05 import BLACK, GREEN, GREY, PALE, PURPLE, RUST, WATER, head, jar, pair, rod, say, w
from bhb.figlib import figure

W, H = w(1), 2.62
EDGES = [(0.02, 1.36), (1.44, 3.60), (3.68, W - 0.02)]


def column(c, x):
    jar(c, x, 0.56, 0.66, 1.42, [(0.62, BLACK), (0.24, GREEN), (0.24, PURPLE), (0.20, RUST), (0.26, WATER)], room=0.06)
    c.arrow((x + 0.50, 2.02), (x + 0.50, 1.50), width=1.4)
    c.arrow((x - 0.50, 0.58), (x - 0.50, 1.10), width=1.4)
    say(c, x, 0.36, "oxygen from above,")
    say(c, x, 0.17, "sulfide from below")


def stairs(c, x):
    """Givers go down on the left, takers on the right: a long fall from giver to taker is a rich meal."""
    givers, takers = ("hydrogen", "sulfide", "ammonium", "iron"), ("carbon dioxide", "sulfate", "nitrate", "oxygen")
    say(c, x - 0.56, 2.18, "givers")
    say(c, x + 0.52, 2.18, "takers")
    for k in range(4):
        y = 1.90 - 0.29 * k
        say(c, x - 1.02, y, givers[k], pos="right")
        say(c, x + 1.02, y, takers[k], pos="left")
    c.arrow((x - 0.30, 1.76), (x + 0.36, 1.10), color="accent", width=1.6)
    say(c, x, 0.60, "a long fall:")
    say(c, x, 0.41, "much energy")


def meal(c, x):
    y = 1.36
    c.polygon(rod(x - 0.40, y, 0.52, 0.32), fill=GREY, color="ink", width=0.9)
    c.polygon(rod(x + 0.42, y, 0.58, 0.20), fill=PALE, color="ink", width=0.9)
    pair(c, x - 0.02, y + 0.08, 0.026)
    pair(c, x + 0.02, y - 0.07, 0.026)
    say(c, x - 0.40, 2.00, "ethanol")
    c.arrow((x - 0.40, 1.88), (x - 0.40, 1.56), width=1.2)
    c.arrow((x + 0.42, 1.22), (x + 0.42, 0.92), width=1.2)
    say(c, x + 0.42, 0.78, "methane")
    say(c, x, 0.36, "hydrogen")
    say(c, x, 0.17, "stays scarce")


@figure("b1-05-summary", size=(W, H), aspect="equal",
        alt="Three panels. The jar: green water, a purple and a green band and black mud, with oxygen from above and sulfide from below. Giver and taker: the "
            "givers hydrogen, sulfide, ammonium and iron, the takers carbon dioxide, sulfate, nitrate and oxygen, and an arrow that falls from hydrogen to oxygen. "
            "A shared meal: two cells with hydrogen between them, ethanol going in and methane coming out.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("The jar", "Giver and taker", "A shared meal"), (column, stairs, meal), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
