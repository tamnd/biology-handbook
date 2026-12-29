"""P1, Chapter 5, fig:p1-05-opening-plate (index.md). The edge of a rice field with the soil cut away: a tuft of roots and a tap root."""


from _p1_05 import PALE, SOIL, STEM, WET, line, pair, rice, say, taproot, three, tuft, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
WATER, MUD, BANK = 1.92, 1.66, 2.06


@figure("p1-05-opening-plate", size=(W, H), aspect="equal",
        alt="A cut through the edge of a rice field. On the left a rice plant stands in shallow water, and a tuft of many roots of equal thickness spreads in the mud below it. "
            "On the right, on a dry bank, stands a bean plant with one main root that goes straight down and thinner side roots.")
def plate(c):
    c.view(0, W, 0, H)
    ground = sh.spline([(0, MUD), (1.2, MUD - 0.02), (2.55, MUD), (2.85, MUD + 0.10), (3.10, BANK - 0.06), (3.35, BANK), (4.4, BANK + 0.02), (W, BANK)], 8)
    c.polygon([(0, MUD - 0.1), (3.05, MUD - 0.1), (3.05, WATER), (0, WATER)], fill=WET, color=None)
    c.polygon([(0, 0), *ground, (W, 0)], fill=SOIL, color=None)
    c.path(ground, color="ink", width=1.2)
    c.path([(0, WATER), (2.97, WATER)], color="water", width=1.2)
    rs = sh.rng("p1-05", "stones")
    for x, y, r in ((2.62, 1.15, 0.07), (2.75, 0.45, 0.09), (5.05, 1.45, 0.08), (3.16, 0.95, 0.06), (4.95, 0.75, 0.10), (0.16, 0.95, 0.06), (0.22, 0.30, 0.08), (3.25, 0.30, 0.07), (2.55, 0.80, 0.05)):
        c.polygon(sh.blob(r, r * 0.8, rough=0.1, rs=rs, n=30) + [x, y], fill=PALE, color="ink", width=0.6)
    tuft(c, 1.32, MUD + 0.02, 1.22, 2.0, n=23, width=1.5)
    rice(c, 1.32, MUD, 1.62, shoots=4, seed=3)
    taproot(c, 4.12, BANK + 0.03, 1.62, 1.35, n=13, width=5.4)
    x, y = 4.12, BANK
    line(c, (x, y), (x + 0.02, y + 0.35), (x - 0.02, y + 0.72), (x + 0.01, y + 1.02), color=STEM, width=2.2)
    pair(c, (x + 0.02, y + 0.30), 0.34)
    three(c, (x - 0.02, y + 0.66), 130, 0.22, 0.32)
    three(c, (x + 0.01, y + 1.00), 48, 0.17, 0.28)
    say(c, 0.10, H - 0.16, "rice", pos="right")
    say(c, 3.02, H - 0.16, "bean", pos="right")
    say(c, 0.10, 0.17, "a tuft of roots", pos="right")
    say(c, 4.12, 0.17, "one main root")
    say(c, 2.42, (WATER + MUD) / 2, "water")
