"""M1, Chapter 8, fig:m1-08-on-off (section 4). Six proteins from mixing to balance, and after the free ligand is washed away."""

import random

from _m1_08 import inch, ligand, protein, say
from bhb.figlib import figure, tint

PANELS = 4
W, H = 5.29, 3.45
R = 0.17
SPOTS = [(0.30, 0.30), (0.86, 0.24), (1.42, 0.30), (0.44, 0.86), (1.00, 0.80), (1.50, 0.88)]
FULL = [(), (1, 3), (0, 2, 4, 5), (2, 4)]
FREE = [9, 7, 5, 0]
RATE = [(0.72, 0.0), (0.46, 0.24), (0.34, 0.34), (0.0, 0.18)]
NAMES = ["after mixing", "filling", "balance", "after the washing"]


@figure("m1-08-on-off", size=(W, H), panels=PANELS, cols=2, share=False,
        alt="Four panels, each with six proteins with a notch, ligands as dots, and arrows for the two rates. Panel a: all notches are empty, and the arrow for "
            "arriving is long. Panel b: two are full, and both arrows are of middle length. Panel c: four are full, and the arrows are equal. Panel d: no free "
            "dots, two are full, and there is only an arrow for leaving.")
def on_off(*panels):
    for k, c in enumerate(panels):
        inch(c, 2.54, 1.36)
        c.rounded_rect(0.04, 0.04, 1.78, 1.32, 0.08, fill=tint("water", 0.93), color="muted", width=0.7)
        rng = random.Random(21 + k)
        for i, (x, y) in enumerate(SPOTS):
            protein(c, x, y, R, full=i in FULL[k], way=(70, 110, 95, 80, 100, 90)[i])
        done, tries = [], 0
        while len(done) < FREE[k] and tries < 20000:
            tries += 1
            p = (rng.uniform(0.13, 1.69), rng.uniform(0.13, 1.23))
            if all((p[0] - x) ** 2 + (p[1] - y - 0.05) ** 2 > (R + 0.10) ** 2 for x, y in SPOTS) and \
                    all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.15 ** 2 for q in done):
                done.append(p)
                ligand(c, *p, 0.36 * R)
        assert len(done) == FREE[k]
        on, off = RATE[k]
        say(c, 1.84, 1.17, "arrive", pos="right", gap=0)
        say(c, 1.84, 0.58, "leave", pos="right", gap=0)
        for size, y in ((on, 0.94), (off, 0.35)):
            if size:
                c.arrow((1.87, y), (1.87 + 0.88 * size, y), width=2.2, color="accent")
        if not on:
            say(c, 1.87, 0.94, "none", pos="right", gap=0, color="mutedtext")
        if not off:
            say(c, 1.87, 0.35, "none", pos="right", gap=0, color="mutedtext")
        c.caption = NAMES[k]
