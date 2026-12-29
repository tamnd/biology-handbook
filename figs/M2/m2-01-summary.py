"""M2, Chapter 1, fig:m2-01-summary. The map with its crossroads, the carriers and the pool."""

from _m2_01 import inch, lines, pool
from _m2_map import coin, hexa, metabolic_map, square
from bhb.figlib import figure


@figure(
    "m2-01-summary",
    size=(5.35, 3.0),
    alt=(
        "Left: the map of metabolism in grey without words, with the line from glucose to the ring in colour and large dots on"
        " pyruvate, acetyl-CoA and the ring, called a few crossroads. Right, from top to bottom: a disc with three dots, a full"
        " square and a hexagon with S, called three small carriers; a basin with an arrow in and an arrow out, called pools stay,"
        " matter flows."
    ))
def summary(c):
    inch(c)
    at = metabolic_map(c, lit=["glycolysis", "pyruvate-to-acetyl", "cycle", "chain"], at=(0, 0.5), width=3.0, tone="accent")
    for n in ("pyruvate", "acetyl-CoA"):
        c.circle(at[n], 0.075, n=32, fill="accent", color="white", width=0.8, layer=7)
    lines(c, (1.5, 0.22), "a few crossroads on one line")
    x = 4.15
    coin(c, (x - 0.55, 2.3), r=0.14, word=None)
    square(c, (x, 2.3), r=0.12, word=None)
    hexa(c, (x + 0.55, 2.3), r=0.15, word=None)
    lines(c, (x, 1.93), "three small carriers")
    top = pool(c, x, 0.68, 0.8, 0.6, 0.6)
    c.path([(x - 0.72, 1.45), (x - 0.22, 1.45), (x - 0.22, top + 0.04)], color="water", width=1.8, arrow="->")
    c.path([(x + 0.41, 0.76), (x + 0.75, 0.76)], color="water", width=1.8, arrow="->")
    lines(c, (x, 0.35), "pools stay,|matter flows")
