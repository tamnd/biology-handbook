"""C1, Chapter 10, fig:cargo-walk (04-moving-things-inside.md). A motor carries a sac straight along a microtubule
rail, while a loose molecule only wanders. Our own drawing. One unit is one micrometre."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_10 import THREAD, WATER, crooked, lead, microtubule, motor, rail, random_walk, sac, scalebar


CODE = "C1"


@figure("c1-10-cargo-walk", size=(4.25, 2.5),
        alt="A wide cell with microtubule rails running from near the central nucleus out to the edge. On one rail a "
            "motor drags a round sac in a straight smooth line towards the edge. Beside it a free small molecule has "
            "a short crooked path that doubles back and makes little progress. A 5 micrometre scale bar.")
def cargo_walk(c):
    inches(c, 4.25, 2.5)
    s, mid = 0.105, (1.72, 1.3)            # inches for one micrometre
    skin = shape.blob(12.6 * s, 9.6 * s, rough=0.03, rs=shape.rng("cargo-cell"), power=2.3) + np.array(mid)
    c.polygon(skin, fill=tint("ink", 0.95), color="ink", width=1.3)
    c.circle((1.16, 1.34), 3.0 * s, fill=tint("dna", 0.75), color="dna", width=1.0)
    c.text((1.16, 1.34), "nucleus", pos="center", color="dna")
    hub = np.array([1.62, 1.28])
    for a in (-128, -95, -17, 42, 80, 118):
        t = np.radians(a)
        d = np.array([np.cos(t), np.sin(t)])
        r = next(r for r in np.arange(0.3, 2.5, 0.01) if not shape.inside(skin, [hub + (r + 0.08) * d])[0])
        rail(c, hub + 0.05 * d, hub + r * d)
    c.circle(tuple(hub), 0.05, fill=tint(THREAD, 0.3), color=THREAD, width=0.6)
    t = np.radians(-17)
    u, v = np.array([np.cos(t), np.sin(t)]), np.array([-np.sin(t), np.cos(t)])
    load = motor(c, hub + 0.52 * u, angle=-17, load=0.1)
    c.arrow(tuple(load + 0.13 * u), tuple(load + 0.42 * u), color="accent", width=1.6)
    lead(c, (3.18, 1.28), tuple(load + 0.4 * u + 0.04 * v))
    lines(c, (3.2, 1.28), r"sac, carried\\by a motor", pos="right", align="left", color="accent", gap=0)
    lead(c, (3.18, 2.02), tuple(hub + 0.82 * np.array([np.cos(np.radians(42)), np.sin(np.radians(42))])))
    c.text((3.2, 2.02), "microtubule", pos="right", color=THREAD, gap=0)
    walk = random_walk(3, (0, 0), 34, 0.05)
    walk = walk - walk.mean(axis=0) + np.array([2.12, 0.78])
    c.polyline(walk, color=WATER, width=0.8)
    c.point(tuple(walk[-1]), color=WATER, r=2.2)
    lead(c, (3.18, 0.62), tuple(walk[-1]))
    c.text((3.2, 0.62), "loose molecule", pos="right", color=WATER, gap=0)
    scalebar(c, (3.6, 0.24), 5 * s, r"5\ \mu\mathrm{m}")
