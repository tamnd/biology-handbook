"""L1, Chapter 17, fig:l1-17-summary (summary.md). Four stories of the chapter on the four steps of the volume."""

from _l1_17 import CODE, LEVELS, NIGHT, SOIL, WOOD, bend, box, caterpillar, cone, hedge, house, lamp, owl, rat, rice, tint, w, words  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.45
RUN, RISE = 1.31, 0.36


@figure("l1-17-summary", size=(W, H), aspect="equal",
        alt="Four rising steps, each with a drawing. Conditions: a house with a warm wall at night. Numbers: a lamp shines on one half of a hedge, with two caterpillars in the light and four in the"
            " dark. Food web: a rat with a crust and an arrow from the rat to an owl on a post. Energy and matter: a block of rice plants and an arrow from it to a bowl.")
def summary(c):
    c.view(0, W, 0, H)
    up = [0.10 + RISE * (k + 1) for k in range(4)]
    for k, name in enumerate(LEVELS):
        x0 = 0.02 + k * RUN
        box(c, x0, x0 + RUN, 0.10, up[k], tint("accent", 0.92 - 0.10 * k), width=0.8)
        words(c, x0 + RUN / 2, 0.27, *([name] if k < 3 else ["energy, matter"]))
    # conditions: a wall that is still warm
    y = up[0]
    box(c, 0.02, 0.02 + RUN - 0.06, y, y + 1.22, NIGHT, edge=None)
    house(c, 0.12, 0.70, y, 0.78, floors=2, wide=2, lit=((1, 0),), roof=0.18, width=0.7)
    for k in range(3):
        c.arrow((0.76, y + 0.18 + 0.24 * k), (1.12, y + 0.18 + 0.24 * k), color="accent", width=1.8)
    # numbers: a hedge under a lamp
    x, y = 0.02 + RUN, up[1]
    cone(c, x + 0.36, y + 1.02, y, 0.30)
    hedge(c, x + 0.05, x + 0.64, y, 0.50, seed=2, fill=tint("plastid", 0.62))
    hedge(c, x + 0.64, x + 1.25, y, 0.50, seed=5, fill=tint("plastid", 0.30))
    lamp(c, x + 0.08, y, 1.10, arm=0.28, width=1.6)
    for a, b, t in ((0.24, 0.16, 0), (0.46, 0.33, 20), (0.80, 0.12, 0), (1.08, 0.20, 180), (0.82, 0.32, 15), (1.10, 0.39, -10)):
        caterpillar(c, x + a, y + b, 0.21, t)
    # food web: rat and owl
    x, y = 0.02 + 2 * RUN, up[2]
    c.polygon([(x + 0.94, y), (x + 1.04, y), (x + 1.04, y + 0.52), (x + 0.94, y + 0.52)], fill=WOOD, color="ink", width=0.7)
    owl(c, x + 0.99, y + 0.52, 0.56)
    rat(c, x + 0.43, y + 0.01, 0.38, flip=-1)
    c.polygon([(x + 0.06, y), (x + 0.20, y), (x + 0.17, y + 0.09), (x + 0.09, y + 0.10)], fill=tint("membrane", 0.55), color="ink", width=0.6)
    c.arrow((x + 0.40, y + 0.24), (x + 0.76, y + 0.72), color="ink", width=1.3)
    # energy and matter: rice that is carried off
    x, y = 0.02 + 3 * RUN, up[3]
    box(c, x + 0.10, x + 0.64, y, y + 0.13, SOIL, width=0.7)
    for k in range(4):
        rice(c, x + 0.20 + 0.115 * k, y + 0.13, 0.27)
    c.arrow((x + 0.52, y + 0.60), (x + 0.84, y + 0.34), color="ink", width=1.6)
    bowl = bend((x + 0.76, y + 0.20), (x + 0.80, y + 0.0), (x + 0.96, y + 0.0)) + bend((x + 1.04, y + 0.0), (x + 1.20, y + 0.0), (x + 1.24, y + 0.20))
    c.polygon(bend((x + 0.78, y + 0.20), (x + 1.0, y + 0.36), (x + 1.22, y + 0.20)), fill="white", color="ink", width=0.6)
    c.polygon(bowl, fill=tint("water", 0.6), color="ink", width=0.8)
