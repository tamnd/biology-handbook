"""C1, Chapter 2, fig:onion-section. One onion skin cell cut lengthwise: a big vacuole and a thin living layer."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import WIDE, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, DNA, LIVING, MEMBRANE, STORE, KEY, crooked  # noqa: F401

# the living layer and the wall are drawn too thick to be seen: lengths in inches, not to scale
WALL = 0.09
CYTO = 0.1


@figure("c1-02-onion-section", size=(4.5, 1.75), aspect="equal",
        alt="A long onion cell cut lengthwise. A thick wall, a thin coat of cytoplasm with the nucleus pressed "
            "to one side, and a large pale vacuole that fills the middle. The arrow from the skin to the "
            "farthest living point is very short.")
def onion_section(c):
    inches(c, 4.5, 1.75)
    x0, y0, x1, y1 = 0.7, 0.3, 4.3, 1.25

    def layer(d, r, **kw):
        c.rounded_rect(x0 + d, y0 + d, x1 - d, y1 - d, r, **kw)
    layer(0, 0.16, color="ink", width=1.0, fill=tint(MEMBRANE, 0.45))                         # the wall
    layer(WALL, 0.12, color=MEMBRANE, width=1.0, fill=tint(LIVING, 0.6))                      # the living layer
    # the vacuole, with a dent at the left where the nucleus is pressed against the side
    d = WALL + CYTO
    nx, ny, r = 1.55, y0 + WALL + 0.19, 0.15
    hill = [(nx + 0.38 * s, y0 + d + 0.27 * (1 + np.cos(np.pi * s)) / 2) for s in np.linspace(-1, 1, 25)]
    c.path([(x0 + d, y0 + d), *hill, (x1 - d, y0 + d), (x1 - d, y1 - d), (x0 + d, y1 - d)], color="ink", width=0.6,
           closed=True, fill=tint(STORE, 0.86))
    c.circle((nx, ny), r, fill=tint(DNA, 0.5), color="ink", width=0.7)
    # the short crooked path from the skin to the farthest living point
    crooked(c, (x0 - 0.16, 0.85), (x0 + d, 0.85), color=KEY, width=1.1, steps=6, wobble=0.1, seed=2)
    c.text((x0 - 0.18, 0.85), "food", pos="left", color=KEY, gap=1)
    c.text((2.8, 0.78), "vacuole", pos="center")
    top = 1.42
    for name, p, x in (("cytoplasm", (1.35, y1 - WALL - CYTO / 2), 1.2), ("membrane", (2.35, y1 - WALL), 2.35),
                       ("wall", (3.4, y1 - WALL / 2), 3.4)):
        c.path([p, (x, top)], color="ink", width=0.5)
        c.point(p, r=1.1)
        c.text((x, top), name, pos="above", gap=1)
    c.path([(nx, ny), (nx + 0.05, 0.2)], color="ink", width=0.5)
    c.point((nx, ny), r=1.1)
    c.text((nx + 0.05, 0.21), "nucleus", pos="below", gap=1)
    bio.not_to_scale(c, (3.7, 0.24))
