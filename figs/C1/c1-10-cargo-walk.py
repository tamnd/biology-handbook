"""C1, Chapter 10, fig:cargo-walk (04-moving-things-inside.md). A motor carries a sac straight along a microtubule
rail, while a loose molecule only wanders. Our own drawing. One unit is one micrometre."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_10 import MEMBRANE, THREAD, WATER, crooked, random_walk, scalebar, smooth_arrow

CODE = "C1"


@figure("c1-10-cargo-walk", size=(4.25, 2.6),
        alt="A wide cell with microtubule rails running from near the central nucleus out to the edge. On one rail a "
            "motor drags a round sac in a straight smooth line towards the edge. Beside it a free small molecule has "
            "a short crooked path that doubles back and makes little progress. A 5 micrometre scale bar.")
def cargo_walk(c):
    # the cell outline and nucleus
    ang = np.linspace(0, 2 * np.pi, 200)
    out = np.stack([14 * np.cos(ang), 9.5 * np.sin(ang)], axis=1)
    c.path(out, color="ink", width=1.2, fill=tint("ink", 0.96), closed=True)
    c.circle((0, 0), 3.2, fill=tint("dna", 0.8), color="dna", width=1.0)
    c.text((0, 0), "nucleus", pos="center", color="dna")
    # microtubule rails from the nucleus out to the edge
    for a in np.linspace(0, 2 * np.pi, 9, endpoint=False):
        p = np.array([3.2 * np.cos(a), 3.2 * np.sin(a)])
        q = np.array([13.5 * np.cos(a), 9.0 * np.sin(a)])
        c.segment(p, q, color=THREAD, width=0.9)
    # a motor drags a sac straight out along one rail (long smooth arrow, in the accent)
    a = np.radians(-18)
    rail = lambda r: np.array([r * np.cos(a), r * np.sin(a)])
    sac = rail(7.5)
    c.circle(sac, 1.3, fill=tint(MEMBRANE, 0.6), color=MEMBRANE, width=1.0)
    c.circle(rail(6.1), 0.5, fill=tint(THREAD, 0.5), color=THREAD, width=0.8)
    smooth_arrow(c, rail(9.0), rail(12.0), color="accent", width=1.6)
    c.text(sac + (0, 1.8), "sac, carried", pos="above", color="accent")
    # a loose molecule wanders and makes little ground (thin crooked path and arrow)
    rng = np.random.default_rng(5)
    walk = random_walk(rng, (4.0, 4.5), 40, step=0.45)
    c.path(walk, color=WATER, width=0.8)
    crooked(c, walk[0], walk[-1], color=WATER, amp=0.25, waves=4, width=0.9)
    c.text((5.5, 6.6), "loose molecule", pos="above", color=WATER)
    scalebar(c, (4.0, -8.6), 5, r"5\ \mu\mathrm{m}")
