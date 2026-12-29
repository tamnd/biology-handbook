"""P1, Chapter 7, fig:p1-07-summary (summary.md). The room, the gate, the price."""

from _p1_07 import SKIN, WALL, gate_cut, gate_face, head, round_cell, say, tall_cell, turned, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45
EDGES = [(0.02, 1.74), (1.82, 3.54), (3.62, W - 0.02)]


def room(c, x):
    x0, x1 = x - 0.74, x + 0.74
    for y, pore in ((2.05, None), (0.72, x + 0.02)):
        k = 0
        while k < 6:
            a = x0 + (x1 - x0) * k / 6
            if pore is None or not (k in (2, 3)):
                c.polygon(turned(sh.blob((x1 - x0) / 12 - 0.004, 0.055, 0, n=36, power=4), (a + (x1 - x0) / 12, y), 0), fill=SKIN, color=WALL, width=0.8)
            k += 1
    gate_cut(c, x, 0.72, 1.0)
    for m in (-1, 1):
        c.polygon(turned(sh.blob(0.045, 0.055, 0, n=36, power=4), (x + m * 0.195, 0.72), 0), fill=SKIN, color=WALL, width=0.8)
    for i in range(8):
        a = x0 + 0.01 + i * 0.184
        tall_cell(c, a, a + 0.170, 1.46, 1.98, n=8)
    for k, (dx, dy, a, b) in enumerate(((-0.55, 1.28, 0.15, 0.10), (-0.10, 1.26, 0.16, 0.11), (0.40, 1.29, 0.16, 0.10), (-0.50, 0.97, 0.15, 0.12), (0.52, 1.00, 0.16, 0.11))):
        round_cell(c, x + dx, dy, a, b, n=6, seed=k)
    say(c, x, 0.36, "tall cells, air rooms,")
    say(c, x, 0.17, "a skin with pores")


def gate(c, x):
    gate_face(c, x - 0.40, 1.42, 1.0, 0.0)
    gate_face(c, x + 0.40, 1.42, 1.0, 1.0)
    say(c, x - 0.40, 0.76, "slack")
    say(c, x + 0.40, 0.76, "full")
    say(c, x, 0.36, "potassium, then water,")
    say(c, x, 0.17, "then bent cells")


def price(c, x):
    y = 1.42
    c.segment((x - 0.76, y), (x - 0.30, y), color=WALL, width=8)
    c.segment((x + 0.30, y), (x + 0.76, y), color=WALL, width=8)
    c.arrow((x, 0.98), (x, 1.92), color="ink", width=1.6, dash="dashed")
    for v in (-0.21, -0.14, -0.07, 0.07, 0.14, 0.21):
        c.arrow((x + v, 1.84), (x + v * 1.7, 0.94), color="water", width=0.9)
    say(c, x, 2.06, "1 in")
    say(c, x, 0.76, "hundreds out")
    say(c, x, 0.36, "carbon dioxide in,")
    say(c, x, 0.17, "water vapour out")


@figure("p1-07-summary", size=(W, H), aspect="equal",
        alt="Three panels. The room: a cut through a leaf with tall green cells above, round cells with air between them, and a pore in the lower skin. The gate: a shut pair of guard cells marked slack and an "
            "open pair marked full. The price: one dashed arrow of carbon dioxide goes in through a pore while six thin arrows of water vapour come out.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("The room", "The gate", "The price"), (room, gate, price), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
