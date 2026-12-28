"""A1, Chapter 3, fig:a1-03-three-drawings (02-read-the-animal-tree.md). One tree of seven animals, drawn with three orders of
the tips. The ring is the node of worm and fly, the square the node of the four animals with a backbone."""

from _a1_03 import Part, animal, join, ringed, say, squared, time_arrow, w
from bhb.figlib import figure

W, PH = w(1), 3.25
PW = 1.80
SIZE = {"human": 0.36, "cat": 0.30, "frog": 0.27, "tuna": 0.35, "fly": 0.30, "worm": 0.36, "jellyfish": 0.26}
LOW = {"human": 0.18, "cat": 0.125, "frog": 0.10, "tuna": 0.07, "fly": 0.10, "worm": 0.035, "jellyfish": 0.14}
ORDERS = [("human", "cat", "frog", "tuna", "fly", "worm", "jellyfish"), ("worm", "fly", "human", "cat", "frog", "tuna", "jellyfish"),
          ("jellyfish", "fly", "worm", "human", "cat", "frog", "tuna")]
JOINS = [("worm+fly", ("worm", "fly"), 0.62), ("mammals", ("cat", "human"), 0.70), ("limbs", ("frog", "mammals"), 0.56),
         ("backbone", ("tuna", "limbs"), 0.40), ("two sides", ("worm+fly", "backbone"), 0.24), ("root", ("jellyfish", "two sides"), 0.10)]


def tree(c, order):
    tips = {n: (0.84, PH - 0.50 - 0.385 * k) for k, n in enumerate(order)}
    pts = dict(tips)
    for n, (a, b), x in JOINS:
        pts[n] = (x, (pts[a][1] + pts[b][1]) / 2)
    join(c, tips, {n: pts[n] for n, _, _ in JOINS}, [(n, kids) for n, kids, _ in JOINS], side=True)
    c.segment((0.01, pts["root"][1]), pts["root"], color="ink", width=1.4)
    for n in order:
        y = tips[n][1]
        say(c, 0.86, y, n, pos="right")
        animal(c, n, 1.53, y - LOW[n], SIZE[n])
    ringed(c, pts["worm+fly"], 0.056)
    squared(c, pts["backbone"], 0.050)


@figure("a1-03-three-drawings", size=(W, PH), aspect="equal",
        alt="Three drawings of one tree with seven tips, lying on its side with time from left to right. In drawing a the "
            "tips from top to bottom are human, cat, frog, tuna, fly, worm, jellyfish. In drawing b they are worm, fly, "
            "human, cat, frog, tuna, jellyfish. In drawing c they are jellyfish, fly, worm, human, cat, frog, tuna. In all "
            "three a ring marks the node of worm and fly, and a square marks the node of the four animals with a backbone.")
def three_drawings(canvas):
    canvas.view(0, W, 0, PH)
    for k, (order, words) in enumerate(zip(ORDERS, ("(a) human on top", "(b) worm on top", "(c) human in the middle"), strict=True)):
        c = Part(canvas, k * (W - 1.74) / 2)
        tree(c, order)
        say(c, 0.0, PH - 0.12, words, pos="right")
        time_arrow(c, (0.05, 0.19), (0.84, 0.19), "time", "center", at=(0.44, 0.07))
