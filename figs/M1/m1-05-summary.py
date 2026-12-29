"""M1, Chapter 5, fig:m1-05-summary (summary.md). One chain, its parts and partners, and a fold that moves."""

from _m1_05 import GREY, ball, chain, haem, head, inch, kinase, myo_turn, ribbon, say, w
from bhb.figlib import figure

W, H = w(1), 3.12
EDGES = [(0.02, 1.74), (1.82, 3.50), (3.58, W - 0.02)]


@figure("m1-05-summary", size=(W, H), aspect="equal",
        alt="Three cards. Card 1, one chain: the fold of myoglobin with its haem, and under it the words: far on the chain, near in space. Card 2, parts: a row of "
            "four balls on a chain, called domains, and four balls in a square, called subunits. Card 3, moving: adenylate kinase open and shut, one above the "
            "other, with arrows both ways.")
def cards(c):
    inch(c, W, H)
    for (x0, x1), name in zip(EDGES, ("One chain", "Parts", "Moving"), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.20, name)
    x = sum(EDGES[0]) / 2
    ribbon(c, [(chain("1MBN"), "series3", 0.40)], myo_turn(), (x, 1.78), 0.0355, small=[haem("1MBN", half=0.42)], edge=0.3)
    say(c, x, 0.46, "far on the chain,")
    say(c, x, 0.26, "near in space")
    x = sum(EDGES[1]) / 2
    c.path([(x - 0.70, 2.36), (x + 0.70, 2.36)], color="ink", width=1.5)
    for k in range(4):
        ball(c, x - 0.45 + 0.30 * k, 2.36, 0.115, fill=GREY)
    say(c, x, 2.04, "domains")
    for a, b, f in ((-1, 1, GREY), (1, 1, "white"), (-1, -1, "white"), (1, -1, GREY)):
        ball(c, x + 0.19 * a, 1.20 + 0.19 * b, 0.19, fill=f)
    say(c, x, 0.64, "subunits")
    x = sum(EDGES[2]) / 2
    kinase(c, "4AKE", (x + 0.02, 2.17), 0.0235)
    kinase(c, "1AKE", (x + 0.02, 0.86), 0.0235)
    c.arrow((x - 0.12, 1.66), (x - 0.12, 1.44), color="ink", width=1.3)
    c.arrow((x + 0.12, 1.44), (x + 0.12, 1.66), color="ink", width=1.3)
    say(c, x + 0.44, 1.56, "open", pos="center")
    say(c, x, 0.22, "shut")
