"""C1, Chapter 11, fig:lab-cells. Two fields under the microscope: the cold cup keeps the cells joined in sheets,
the baking soda cup frees them as singles. Drawings of our own; a real slide would be the learner's own."""

import numpy as np

from bhb.figlib import figure, tint

CODE = "C1"

FIELD = "plastid"      # the onion cells, the green of the plant parts


@figure("c1-11-lab-cells", size=(4.18, 2.3), panels=2,
        alt="Two round fields under the microscope. Left, from the cold cup: cells joined edge to edge in sheets and "
            "clumps, with few single cells. Right, from the baking soda cup: mostly single rounded cells floating "
            "apart, with a few pairs.")
def lab_cells(cold, soda):
    _field(cold)
    _field(soda)
    _sheets(cold)
    _singles(soda)
    cold.text((0.0, -6.2), r"\text{cold: joined in sheets}", pos="below", color="ink")
    soda.text((0.0, -6.2), r"\text{soda: freed as singles}", pos="below", color="accent")


def _field(c):
    c.circle((0, 0), 5.0, color="muted", width=1.0)


def _cell(c, p, r=0.8, key=False):
    c.circle(p, r, fill=tint("accent", 0.4) if key else tint(FIELD, 0.5),
             color="accent" if key else FIELD, width=0.7)


def _sheets(c):
    # cells joined edge to edge in clumps
    for cx, cy, nx, ny in ((-1.8, 1.4, 3, 3), (1.6, -1.6, 3, 2), (-2.0, -2.2, 2, 2)):
        for i in range(nx):
            for j in range(ny):
                _cell(c, (cx + i * 1.5, cy + j * 1.5))
    _cell(c, (2.6, 2.4))     # a lone cell, few


def _singles(c):
    rng = np.random.default_rng(11)
    pts = rng.uniform(-3.6, 3.6, size=(11, 2))
    for p in pts:
        if np.hypot(*p) < 4.2:
            _cell(c, p, key=True)
    _cell(c, (2.8, -2.8))    # a pair, a few
    _cell(c, (3.6, -2.4), key=True)
