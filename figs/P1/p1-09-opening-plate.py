"""P1, Chapter 9, fig:p1-09-opening-plate (index.md). Two beans of one age in water, without and with minerals, and the bag."""

from _p1_09 import FAINT, GREEN, SICK, bean, jar, roots, sack, say, w
from bhb.figlib import figure

W, H = w(1), 3.55
SILL = 0.42


@figure("p1-09-opening-plate", size=(W, H), aspect="equal",
        alt="A window sill with two glass jars of the same size, each with a bean plant that stands with its roots in water. The left plant is low and pale, and its label "
            "says rain water. The right plant is tall and dark green, and its label says rain water with minerals. Behind the right jar stands a paper bag with the "
            "numbers 16, 16 and 8.")
def opening_plate(c):
    c.view(0, W, 0, H)
    for a, b in ((0.25, 2.62), (2.70, 5.04)):
        c.polygon([(a, SILL + 0.10), (b, SILL + 0.10), (b, H - 0.08), (a, H - 0.08)], fill=FAINT, color="muted", width=1.0)
    c.polygon([(0.05, SILL - 0.12), (W - 0.05, SILL - 0.12), (W - 0.05, SILL + 0.04), (0.05, SILL + 0.04)], fill="white", color="ink", width=1.0)
    y = SILL + 0.04
    sack(c, 4.42, y, 0.84, 1.18)
    for x in (1.42, 3.30):
        jar(c, x, y, 0.70, 0.94)
    roots(c, 1.42, y + 0.90, 0.62, 0.50, n=6)
    roots(c, 3.30, y + 0.90, 0.68, 0.60, n=9, seed=8)
    bean(c, 1.42, y + 0.94, 0.62, [(0.86, 1, 0.55, SICK, "plastid")], first=(SICK, 0.36), first_at=0.42)
    bean(c, 3.30, y + 0.94, 1.78, [(0.40, 1, 1.15, GREEN, "white"), (0.58, -1, 1.15, GREEN, "white"), (0.76, 1, 1.0, GREEN, "white"), (0.92, -1, 0.75, GREEN, "white")],
         first=(GREEN, 0.40), first_at=0.17)
    say(c, 1.42, 0.13, "rain water")
    say(c, 3.30, 0.13, "rain water with minerals")
