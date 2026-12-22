"""C1, Chapter 8, fig:beta-cell. A slice of the pancreas: a round islet of Langerhans among the larger, darker cells
that make digestive juice. The beta cells inside the islet carry grains, drawn as small dots. An arrow points to one
beta cell, enlarged, which carries over to the next figures. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import HALF, bio, figure, tint

from _c1_08 import CARGO, CYTO, GRAIN, MEMBRANE, blob, grain, nucleus

CODE = "C1"


def acinar(c, at, seed):
    """A darker cell that makes digestive juice, drawn as a rounded polygon with a small dark grain store."""
    pts = blob(at, 0.95, 0.85, seed=seed, wobble=0.14, n=11, modes=(2, 3))
    c.polygon(pts, fill=tint(GRAIN, 0.3), color="ink", width=0.5)
    c.circle(at, 0.22, fill=tint(CARGO, 0.4), color=CARGO, width=0.4)


@figure("c1-08-beta-cell", size=(HALF, 2.4),
        alt="A rounded cell with a large nucleus. Near the nucleus a folded network is studded with dots. Beside it a "
            "stack of flat sacs. The rest of the cell is full of dark round grains, and a few touch the membrane next "
            "to a thin blood vessel.")
def beta_cell(c):
    # the slice, on the left: acinar cells around a pale islet
    rs = np.random.default_rng(11)
    for i in range(22):
        a, rad = rs.uniform(0, 2 * np.pi), rs.uniform(2.3, 3.4)
        p = (-4.2 + rad * np.cos(a), 0.2 + rad * 0.78 * np.sin(a))
        acinar(c, p, seed=100 + i)
    islet = blob((-4.2, 0.2), 1.9, 1.7, seed=7, wobble=0.05)
    c.polygon(islet, fill=tint("plastid", 0.78), color="ink", width=0.7)
    betas = [(-4.9, 0.9), (-3.5, 0.9), (-4.9, -0.4), (-3.5, -0.4), (-4.2, 0.25)]
    for i, p in enumerate(betas):
        c.circle(p, 0.62, fill=CYTO, color=MEMBRANE, width=0.5)
        gr = np.random.default_rng(30 + i)
        for _ in range(7):
            q = np.asarray(p) + gr.uniform(-0.35, 0.35, 2)
            c.circle(q, 0.09, fill=tint(CARGO, 0.3), color=CARGO, width=0.3)

    c.text((-4.2, -2.0), "islet of Langerhans", pos="below")
    c.arrow(betas[1], (-0.8, 0.9), color="ink", width=1.0)

    # the enlarged beta cell, on the right
    big = blob((1.9, 0.2), 2.0, 1.9, seed=9, wobble=0.05)
    c.polygon(big, fill=CYTO, color=MEMBRANE, width=1.4)
    nucleus(c, (1.1, 0.7), 0.7)
    bg = np.random.default_rng(3)
    for _ in range(24):
        q = (1.9, 0.2) + bg.uniform(-1.4, 1.4, 2)
        if np.hypot(q[0] - 1.1, q[1] - 0.7) > 0.95 and np.hypot((q[0] - 1.9) / 2.0, (q[1] - 0.2) / 1.9) < 0.86:
            grain(c, q, 0.2, core=True)
    c.text((1.9, -2.0), "one beta cell", pos="below")

    bio.not_to_scale(c, (-0.3, -2.7), pos="below")
