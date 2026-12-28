"""F12, Chapter 6, fig:f12-06-who-works-where (01-a-leaf-goes-missing.md). The ground to scale down to two metres (1.32 inches for each metre); the animals are too large."""

from _f12_06 import SOIL, THREAD, TOPSOIL, crumbs, lead, line, litter, millipede, rect, say, springtail, stones, threads, tint, w, woodlouse, worm
from bhb.figlib import figure

W, H = w(1), 3.55
M = 1.32
G = 2.86                      # the surface of the soil
X0, X1 = 0.66, 3.46


@figure("f12-06-who-works-where", size=(W, H), aspect="equal",
        alt="The ground cut open down to two metres, with a scale at the left. In the layer of leaves at the top are woodlice, millipedes and springtails. In the dark soil down to about 20 centimetres are worms, white threads and fine roots. Below, in pale soil, runs one narrow burrow down to almost two metres, with a worm at its end.")
def draw(c):
    c.view(0, W, 0, H)
    dark = G - 0.22 * M
    rect(c, X0, 0.10, X1, G, SOIL)
    rect(c, X0, dark, X1, G, TOPSOIL)
    crumbs(c, X0 + 0.04, X1 - 0.04, dark + 0.03, G - 0.03, 55, 3)
    stones(c, ((1.20, 0.45, 0.09), (2.95, 1.28, 0.11), (1.15, 1.60, 0.08), (2.85, 0.35, 0.08), (2.62, 1.95, 0.07)))
    # the burrow
    bx = 2.06
    line(c, (bx, G + 0.02), (bx + 0.03, 1.9), (bx - 0.03, 1.1), (bx + 0.02, G - 1.9 * M), color=tint(SOIL, 0.70), width=7.0)
    worm(c, ((bx - 0.03, 0.98), (bx - 0.02, 0.80), (bx + 0.02, 0.60), (bx + 0.02, 0.44)), wide=0.075)
    # roots and threads in the dark soil
    for x in (0.84, 1.04, 3.12, 3.30):
        line(c, (x, G), (x + 0.03, G - 0.14), (x - 0.02, G - 0.30), (x + 0.02, G - 0.44), color="#F3E9D2", width=1.6)
    for x, a, k in ((1.62, 250, 1), (1.72, 290, 4)):
        threads(c, (x, G - 0.02), a, 0.13, k, depth=3, color=THREAD, width=0.9, floor=dark, ceil=G - 0.02, x0=1.3, x1=1.94)
    worm(c, ((2.20, 2.70), (2.36, 2.76), (2.50, 2.67), (2.68, 2.72)), wide=0.07)
    # the leaves and their guests
    litter(c, X0 + 0.14, X1 - 0.14, G + 0.01, 8, n=19, s=(0.17, 0.24))
    woodlouse(c, (1.10, 3.16), 0.30, 10)
    millipede(c, ((1.66, 3.18), (1.80, 3.14), (1.96, 3.20), (2.14, 3.15)), wide=0.06)
    springtail(c, (2.60, 3.17), 0.20, 5)
    springtail(c, (3.00, 3.18), 0.16, 12, flip=True)
    # the scale
    c.path([(X0 - 0.10, G), (X0 - 0.10, G - 2 * M)], color="ink", width=0.9)
    for v, t in ((0, "0"), (0.5, "0.5"), (1, "1"), (1.5, "1.5"), (2, "2 m")):
        y = G - v * M
        c.path([(X0 - 0.17, y), (X0 - 0.10, y)], color="ink", width=0.9)
        say(c, X0 - 0.21, y, t, pos="left", gap=0)
    # the names
    x = X1 + 0.32
    for y, y1, t1, t2 in ((3.18, G + 0.10, "in the leaves:", "woodlice, millipedes, springtails"), (2.36, G - 0.15, "in the dark soil:", "worms, threads, fine roots"),
                          (1.05, 0.86, "in a burrow:", "one worm, far down")):
        lead(c, (X1 - 0.03 if y1 > 1 else bx + 0.10, y1), (x - 0.03, y - 0.02))
        c.text((x, y), r"\strut\textbf{" + t1 + "}", pos="right", gap=0)
        parts = [p.strip() for p in t2.split(",")]
        for k, p in enumerate(parts):
            say(c, x, y - 0.19 * (k + 1), p + ("," if k < len(parts) - 1 else ""), pos="right", gap=0)
