"""G2, Chapter 11, fig:g2-11-transfer-strip (section 1), with mech:g2-11-transfer. Five steps from a gut cell to a tadpole."""

import numpy as np

from _g2_11 import donor, egg, inch, pipette, tadpole
from bhb.figlib import FILL, MARK, figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 5
W, H = 5.18, 1.75
NAMES = ["the egg", "the gut cell", "the transfer", "the start", "the end"]


@figure("g2-11-transfer-strip", size=(W, H), panels=PANELS, cols=5, share=False,
        alt="Five panels. a, an egg with a dark upper half under a lamp; a cross marks its nucleus. b, a glass tube holds one gut cell with an orange nucleus. c, the tip of the tube lies in the egg and the "
            "orange nucleus is inside. d, a ball of many small cells, each with an orange nucleus. e, a tadpole.")
def strip(*panels):
    for k, c in enumerate(panels):
        inch(c, 0.98, 1.28)
        x, y = 0.49, 0.48
        if k == 0:
            egg(c, x, y, 0.36)
            c.path([(x - 0.17, 1.24), (x + 0.17, 1.24), (x + 0.11, 1.08), (x - 0.11, 1.08)], closed=True, fill=tint("muted", 0.5), color="ink", width=0.9)
            for d in (-0.07, 0, 0.07):
                t = np.linspace(0, 1, 30)
                c.path(np.stack([x + d + 0.012 * np.sin(20 * t), 1.06 - 0.19 * t], axis=1), color="protein", width=1.1, layer=MARK)
            c.circle((x, y + 0.22), 0.06, fill="white", color="ink", width=0.8, layer=MARK)
            for s in (-1, 1):
                c.segment((x - 0.09, y + 0.22 - 0.09 * s), (x + 0.09, y + 0.22 + 0.09 * s), color="series5", width=1.7, layer=MARK)
        if k == 1:
            pipette(c, (0.10, 0.62), 0, 0.88, 0.115, 0.17)
            c.path(sh.place(sh.blob(0.21, 0.105, 0.05, sh.rng("cell", 2)), (0.38, 0.62)), closed=True, fill=tint("series2", 0.80), color="ink", width=0.9)
            donor(c, 0.40, 0.62, 0.065)
        if k == 2:
            egg(c, x, y, 0.36)
            pipette(c, (x + 0.02, y + 0.04), 58, 0.85, 0.055, 0.12)
            donor(c, x - 0.04, y - 0.05, 0.06)
        if k == 3:
            rs = sh.rng("ball", 1)
            spots = [(0, 0)] + [(0.155 * np.cos(a), 0.155 * np.sin(a)) for a in np.arange(6) * np.pi / 3 + 0.2] + [(0.30 * np.cos(a), 0.30 * np.sin(a)) for a in np.arange(12) * np.pi / 6]
            for j, (a, b) in enumerate(spots):
                dark = b > 0.03
                c.path(sh.place(sh.blob(0.088, 0.085, 0.05, sh.rng("ball", j)), (x + a, y + b)), closed=True, fill=tint("wall", 0.35 if dark else 0.80), color="ink", width=0.7, layer=FILL)
                donor(c, x + a, y + b, 0.032)
            del rs
        if k == 4:
            tadpole(c, 0.05, 0.62, 0.90)
        c.caption = NAMES[k]
