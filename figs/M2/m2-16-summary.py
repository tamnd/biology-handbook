"""M2, Chapter 16, fig:m2-16-summary. The map with three broken steps, a pool, and the counts of a test."""

import numpy as np
from _m2_16 import bar, drop, inch, lines, pool, tint, turn
from _m2_map import metabolic_map
from bhb.figlib import figure


@figure(
    "m2-16-summary",
    size=(5.35, 3.15),
    alt=(
        "Left: the map of metabolism in grey with the way of the sugar in colour, and two bars across it: one after glycogen and one"
        " after the amino acids, called one step fails. Right, from top to bottom: a high pool with a bar at its way out, called too"
        " much before, too little after; five spots of blood, called first a wide test, then a sharp one; a full disc on a round way,"
        " called one carbon goes round."
    ))
def summary(c):
    inch(c)
    at = metabolic_map(c, lit=["glycolysis", "pyruvate-to-acetyl", "cycle"], at=(0, 0.62), width=3.0, tone="accent")
    for a, b, t in (("glycogen", "glucose 6-phosphate", 0.5), ("amino acids", "cycle", 0.4)):
        p, q = np.array(at[a]), np.array(at[b])
        bar(c, p + t * (q - p), angle=np.degrees(np.arctan2(*(q - p)[::-1])) + 90, long=0.24, color="ink", width=3.0)
    lines(c, (1.5, 0.3), "one step fails,|the whole map feels it")
    x = 4.2
    top = pool(c, x - 0.15, 2.5, 0.7, 0.55, 0.85, fill=tint("water", 0.7))
    c.arrow((x - 0.35, 3.2), (x - 0.35, top + 0.03), color="water", width=1.6)
    bar(c, (x + 0.24, 2.6), long=0.22)
    c.arrow((x + 0.3, 2.6), (x + 0.62, 2.6), color="muted", width=1.0, dash="densely dashed")
    lines(c, (x, 2.24), "too much before,|too little after")
    for k in range(5):
        drop(c, x - 0.48 + 0.24 * k, 1.72, 0.085, seed=k + 3)
    lines(c, (x, 1.38), "first a wide test,|then a sharp one")
    turn(c, x, 0.72, 0.26, 70, -250, width=1.4)
    c.circle((x, 0.98), 0.075, n=32, fill="accent", color="accent", width=0.8, layer=6)
    lines(c, (x, 0.28), "one carbon goes round")
