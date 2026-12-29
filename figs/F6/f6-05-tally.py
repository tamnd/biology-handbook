"""F6, Chapter 5, fig:f6-05-tally (03). A row of birds goes past, and the card of the map grows."""

from _f6_05 import BIRDS, card, say, w
from bhb.figlib import figure

W, H = w(1), 2.85
ROW = ["sparrow", "dove", "sparrow", "egret", "sparrow", "bulbul", "dove", "sparrow"]
FULL = {"sparrow": "tree sparrow", "dove": "spotted dove", "egret": "great egret", "bulbul": "red-whiskered bulbul"}
SHOW = [(1, 0.06, 0.95), (4, 1.62, 0.95), (8, 3.38, 1.44)]
STEP = (W - 0.1) / 8


def counts(n):
    """The rows of the card after n birds, in the order of the first sighting, and the rows that the last bird changed."""
    out = {}
    for name in ROW[:n]:
        out[FULL[name]] = out.get(FULL[name], 0) + 1
    return list(out.items()), [list(out).index(FULL[ROW[n - 1]])]


assert counts(8)[0] == [("tree sparrow", 4), ("spotted dove", 2), ("great egret", 1), ("red-whiskered bulbul", 1)]


@figure("f6-05-tally", size=(W, H - 0.15), aspect="equal",
        alt="Eight birds in a row: sparrow, dove, sparrow, egret, sparrow, bulbul, dove, sparrow. Below them, three "
            "states of a card. After 1 bird: tree sparrow 1. After 4 birds: tree sparrow 2, spotted dove 1, great "
            "egret 1. After 8 birds: 4, 2, 1, and a new row, red-whiskered bulbul 1.")
def tally(c):
    c.view(0, W, 0.15, H)
    c.segment((0.05, 2.12), (W - 0.05, 2.12), color="muted", width=1.6)
    for i, name in enumerate(ROW):
        x = 0.05 + (i + 0.5) * STEP
        BIRDS[name](c, x + (0.07 if name == "dove" else 0), 2.13, 0.46 if name != "egret" else 0.60)
        say(c, x, 2.00, name)
    for n, x, left in SHOW:
        lines, new = counts(n)
        card(c, x, 1.42, [(k, str(v)) for k, v in lines], left=left, right=0.44, high=0.235, new=new)
        say(c, x + (left + 0.44) / 2, 1.55, "after 1 bird" if n == 1 else f"after {n} birds")
        px = 0.05 + (n - 0.5) * STEP
        c.path([(0.07, 1.86), (0.07, 1.80), (W - 0.07, 1.80), (W - 0.07, 1.86)], color="muted", width=0.6)
        c.arrow((px, 1.86), (min(max(px, x + 0.2), x + left + 0.3), 1.65), width=1.0)
