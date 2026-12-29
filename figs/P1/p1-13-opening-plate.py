"""P1, Chapter 13, fig:p1-13-opening-plate (index.md). Two young beans on a kitchen sill lean to the window at the left."""

from _p1_13 import CLAY, FAINT, PALE, bean, bent, light, line, pot, w
from bhb.figlib import figure

W, H = w(1), 3.10


@figure("p1-13-opening-plate", size=(W, H), aspect="equal",
        alt="A kitchen window seen from the side. The pane is at the left edge and light arrows come in through it. On the sill stand two pots. In each pot a young bean "
            "with two single opposite leaves leans over towards the pane in a smooth curve, and the lower stem is still upright. A cup stands at the right, and nothing "
            "pushes the plants.")
def plate(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.42, 0.10, W - 0.05, 0.30, 0.03, fill=PALE, color="ink", width=0.9)
    c.rounded_rect(0.50, 0.30, 0.70, 0.52, 0.02, fill=CLAY, color="ink", width=0.9)
    c.rounded_rect(0.50, H - 0.24, 0.70, H - 0.02, 0.02, fill=CLAY, color="ink", width=0.9)
    c.polygon([(0.57, 0.52), (0.63, 0.52), (0.63, H - 0.24), (0.57, H - 0.24)], fill=FAINT, color="ink", width=0.8)
    light(c, 0.05, 1.02, 2.62, 2.06, 1.50, 0.94, drop=0.16)
    for x, s, a in ((2.28, 1.00, 48), (3.70, 0.92, 52)):
        bean(c, bent(x, 0.30 + 0.45 * s, 0.56 * s, 0.72 * s, a, 0.22 * s), s, wide=0.075)
        pot(c, x, 0.30, 0.72 * s)
    x = 4.62
    c.polygon([(x - 0.17, 0.30), (x + 0.17, 0.30), (x + 0.23, 0.78), (x - 0.23, 0.78)], fill="white", color="ink", width=0.9)
    line(c, (x + 0.22, 0.70), (x + 0.38, 0.66), (x + 0.36, 0.46), (x + 0.19, 0.42), width=2.4)
    line(c, (x + 0.22, 0.70), (x + 0.38, 0.66), (x + 0.36, 0.46), (x + 0.19, 0.42), color="white", width=0.9)
