"""M1, Chapter 16, fig:m1-16-summary (summary.md). Copied, kept, found twice."""

import numpy as np

from _m1_16 import MAIN, PALE, SHADE, ball, chain, gene, globin_turn, haem, head, inch, ribbon, say, w
from bhb.figlib import figure

W, H = w(1), 2.60
EDGES = [(0.02, 1.62), (1.70, 3.72), (3.80, W - 0.02)]


def dots(c, x, y):
    for a, b in ((-0.15, -0.09), (0.15, -0.09), (0.0, 0.13)):
        c.circle((x + a, y + b), 0.055, fill="ink", color=None, layer=MAIN)


@figure("m1-16-summary", size=(W, H), aspect="equal",
        alt="Three cards. Card 1, copied: one box that becomes two, and two that become a small tree with four tips. Card 2, kept: two folded ribbons, side by side with the "
            "same path and with different letters under them. Card 3, found twice: two different frames, one round and one square, with the same three dots in each. Under the "
            "cards the words: one ancestor, one fold, two origins.")
def cards(c):
    inch(c, W, H)
    for (x0, x1), name, words in zip(EDGES, ("Copied", "Kept", "Found twice"), ("one ancestor", "one fold", "two origins"), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.20, name)
        say(c, (x0 + x1) / 2, 0.22, words)
    x = sum(EDGES[0]) / 2
    for pts in ([(-0.26, 2.06), (0.26, 2.06)], [(-0.50, 1.52), (0.50, 1.52)]):
        c.path([(x + a, b) for a, b in pts], color="ink", width=1.2)
    gene(c, x - 0.13, 2.06, 0.26, SHADE)
    for d in (-0.33, 0.07):
        gene(c, x + d, 1.52, 0.26, SHADE)
    c.arrow((x, 1.92), (x, 1.68), color="ink", width=1.2)
    for a, tips in ((-0.20, (-0.35, -0.05)), (0.20, (0.05, 0.35))):
        m = sum(tips) / 2
        for pts in ([(a, 1.41), (m, 0.98)], [(tips[0], 0.98), (tips[1], 0.98)], [(tips[0], 0.98), (tips[0], 0.56)], [(tips[1], 0.98), (tips[1], 0.56)]):
            c.path(np.array(pts) + (x, 0), color="ink", width=1.4)
    x = sum(EDGES[1]) / 2
    turn, centre = globin_turn(), chain("1MBN")["ca"].mean(0)
    for u, entry, name, row in ((x - 0.49, "1MBN", "A", "VLSEG"), (x + 0.49, "1GDJ", "A", "GALTE")):
        ribbon(c, [(chain(entry, name), "accent", 0.40)], turn, (u, 1.44), 0.0205, centre=centre, small=[haem(entry, name, half=0.45)], edge=0.25)
        for k, letter in enumerate(row):
            say(c, u - 0.30 + 0.15 * k, 0.62, letter)
    x = sum(EDGES[2]) / 2
    ball(c, x, 1.80, 0.34, fill=PALE)
    gene(c, x - 0.33, 0.90, 0.66, SHADE, high=0.66)
    dots(c, x, 1.80)
    dots(c, x, 0.90)
