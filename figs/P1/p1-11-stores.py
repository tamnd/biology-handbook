"""P1, Chapter 11, fig:p1-11-stores (section 2). What 100 g of five foods made of seeds hold: water, protein, fat, and the rest."""

from _p1_11 import say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.72
#                      water protein fat
ROWS = [("white rice", 12.0, 7.1, 0.7),
        ("kidney bean", 10.9, 22.9, 1.3),
        ("peanut", 4.3, 25.0, 48.0),
        ("sunflower", 4.7, 20.8, 51.5),
        ("coconut meat", 47.0, 3.3, 33.5)]
FILLS = [tint("water", 0.70), tint("series4", 0.45), tint("series2", 0.40), tint("muted", 0.86)]
NAMES = ["water", "protein", "fat", "rest"]
X0, X1 = 1.16, W - 0.12
SC = (X1 - X0) / 100


@figure("p1-11-stores", size=(W, H), aspect="equal",
        alt="Five bars of equal length, each for 100 grams. White rice: water 12, protein 7.1, fat 0.7, rest 80.2. Kidney bean: 10.9, 22.9, 1.3, 64.9. Peanut: 4.3, 25, 48, 22.7. "
            "Sunflower kernel: 4.7, 20.8, 51.5, 23. Coconut meat: 47, 3.3, 33.5, 16.2.")
def stores(c):
    c.view(0, W - 0.0, 0, H)
    for k, (name, *v) in enumerate(ROWS):
        y = 1.96 - 0.38 * k
        say(c, X0 - 0.08, y, name, pos="left")
        x = X0
        for f, u in zip(FILLS, [*v, 100 - sum(v)], strict=True):
            c.polygon([(x, y - 0.13), (x + u * SC, y - 0.13), (x + u * SC, y + 0.13), (x, y + 0.13)], fill=f, color="ink", width=0.7)
            if u >= 7:
                say(c, x + u * SC / 2, y, f"{u:.0f}")
            x += u * SC
    for k in range(0, 101, 20):
        c.path([(X0 + k * SC, 0.26), (X0 + k * SC, 0.31)], color="ink", width=0.8)
        say(c, X0 + k * SC, 0.13, f"{k}")
    c.path([(X0, 0.285), (X1, 0.285)], color="ink", width=0.8)
    say(c, X0 - 0.08, 0.13, "grams", pos="left")
    x = X0
    for f, n, wide in zip(FILLS, NAMES, (0.86, 1.0, 0.95, 0.8), strict=True):
        c.polygon([(x, 2.38), (x + 0.16, 2.38), (x + 0.16, 2.54), (x, 2.54)], fill=f, color="ink", width=0.7)
        say(c, x + 0.21, 2.46, n, pos="right")
        x += wide
