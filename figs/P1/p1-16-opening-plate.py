"""P1, Chapter 16, fig:p1-16-opening-plate (index.md). Two ribbed balls in clay pots on one window sill: a cactus and a spurge."""

from _p1_16 import CLAY, FLESH, SOFT, SOIL, ball, cup, curve, open_flower, oval, w
from bhb.figlib import figure, tint

W, H = w(1), 3.05
SILL = 0.42


def pot(c, x, y, a):
    """A clay pot with its rim at the height y + 0.80; a is half the width of the rim."""
    c.polygon([(x - 0.70 * a, y), (x + 0.70 * a, y), (x + 0.90 * a, y + 0.62), (x - 0.90 * a, y + 0.62)], fill=CLAY, color="ink", width=1.1)
    c.polygon([(x + 0.30 * a, y), (x + 0.70 * a, y), (x + 0.90 * a, y + 0.62), (x + 0.42 * a, y + 0.62)], fill=tint("membrane", 0.30), color=None)
    c.rounded_rect(x - a, y + 0.60, x + a, y + 0.80, 0.03, fill=CLAY, color="ink", width=1.1)


def soil(c, x, y, a):
    c.polygon(oval(x, y + 0.80, a * 0.98, 0.07), fill=SOIL, color="ink", width=1.0)


@figure("p1-16-opening-plate", size=(W, H), aspect="equal",
        alt="A window sill with two clay pots, seen from the side. In each pot sits a grey-green ball about as wide as the pot, with broad ribs and no leaves. The left ball "
            "has a row of white woolly dots along each rib and a wide yellow flower with many petals on its top. The right ball has pale bands across its ribs, a row of "
            "small bumps along each rib and three tiny cups on its top. Behind the pots is a window with a hill and a sun.")
def plate(c):
    c.view(0, W, 0, H)
    x0, x1, top = 0.10, W - 0.10, H - 0.04
    c.polygon([(x0, SILL), (x1, SILL), (x1, top), (x0, top)], fill=tint("water", 0.88), color=None)
    c.circle((2.62, 2.36), 0.20, fill="#F8DE96", color=None)
    hill = [(x0, 1.05), (0.8, 1.22), (1.7, 1.52), (2.5, 1.46), (3.3, 1.16), (4.2, 1.30), (x1, 1.12)]
    c.polygon([(x0, SILL), *curve(hill, 60).tolist(), (x1, SILL)], fill=FLESH, color=None)
    c.path(curve(hill, 60), color=SOFT, width=1.2)
    c.polygon([(x0, SILL), (x1, SILL), (x1, top), (x0, top)], fill=None, color="ink", width=1.6)
    c.path([(W / 2 - 0.035, SILL), (W / 2 - 0.035, top)], color="ink", width=0.8)
    c.path([(W / 2 + 0.035, SILL), (W / 2 + 0.035, top)], color="ink", width=0.8)
    c.polygon([(0.02, SILL), (W - 0.02, SILL), (W - 0.02, 0.20), (0.02, 0.20)], fill=tint("muted", 0.86), color="ink", width=1.2)
    c.polygon([(0.12, 0.20), (W - 0.12, 0.20), (W - 0.12, 0.06), (0.12, 0.06)], fill=tint("muted", 0.70), color="ink", width=0.9)
    for x, kind in ((1.30, "cactus"), (W - 1.30, "spurge")):
        y = 0.32
        soil(c, x, y, 0.74)
        ball(c, x, y + 1.16, 0.70, kind, width=1.0)
        pot(c, x, y, 0.74)
    open_flower(c, 1.30, 1.97, 0.66, width=0.7)
    for dx, dy in ((-0.13, 0.0), (0.12, 0.0), (0.0, -0.05)):
        cup(c, W - 1.30 + dx, 1.99 + dy, 0.17, width=0.7)
