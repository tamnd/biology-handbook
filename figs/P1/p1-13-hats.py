"""P1, Chapter 13, fig:p1-13-hats (02-darwins-and-the-hidden-tip.md). Four coleoptiles of canary grass with light from the left. The counts are Darwin and Darwin 1880:
9 of 9 under clear tubes bent, 17 of 21 under foil caps upright, 7 of 14 under black tubes straight."""

from _p1_13 import GREY, SOIL, Tissue, bent, light, say, sheath, w
from bhb.figlib import figure

W, H = w(1), 2.75
XS = (0.98, 2.24, 3.50, 4.72)
Y = 0.78


@figure("p1-13-hats", size=(W, H), aspect="equal",
        alt="Four grass shoots in one pot of soil, with light arrows from the left. The first has no cover and is bent far to the left. The second wears a clear tube and is "
            "bent as far. The third wears a dark foil cap and stands upright. The fourth wears a black tube and stands upright. Below each stands a count: free, many, all "
            "bent; clear tube, 9 of 9 bent; foil cap, 17 of 21 upright; black tube, 7 of 14 straight.")
def hats(c):
    c.view(0, W, 0, H)
    c.polygon([(0.30, 0.52), (W - 0.05, 0.52), (W - 0.05, Y), (0.30, Y)], fill=SOIL, color="ink", width=0.9)
    light(c, 0.0, 0.30, 2.50, 1.62, 1.24)
    for k, x in enumerate(XS):
        p = bent(x + (0.28 if k < 2 else 0), Y - 0.02, 0.30, 0.72, 62, 0.50) if k < 2 else bent(x, Y - 0.02, 1.62, 0, 0)
        sheath(c, p, 0.17)
        if k == 1:
            q = Tissue(bent(x + 0.28, Y - 0.02, 0.30, 0.72, 62, 0.58), 0.27, tip=0).edge(0.655, 1.0)
            c.path(list(q) + [q[0]], color="ink", width=1.1)
        if k == 2:
            sheath(c, bent(x, Y + 1.13, 0.53, 0, 0), 0.23, fill=GREY)
        if k == 3:
            c.rounded_rect(x - 0.13, Y + 0.98, x + 0.13, Y + 1.70, 0.03, fill="ink", color="ink", width=0.9)
    for x, a, b in zip(XS, ("free", "clear tube", "foil cap", "black tube"), ("all bent", "9 of 9 bent", "17 of 21 upright", "7 of 14 straight"), strict=True):
        say(c, x, 0.36, a)
        say(c, x, 0.14, b)
