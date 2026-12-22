"""C1, Chapter 2, fig:gel-cubes. The same dye rim of 2.8 mm on cubes of 1, 2 and 3 cm. Simulated data."""

import numpy as np

from bhb.figlib import FULL, figure, tint

from _c1_02 import CODE, STORE  # noqa: F401

RIM = 2.8        # millimetres, the simulated mean depth of the dye on every side
# (edge in millimetres, left x of the cut face, printed edge, printed share of the volume that is dyed)
CUBES = [(10, 0, "1 cm", r"91\%"), (20, 15, "2 cm", r"63\%"), (30, 40, "3 cm", r"46\%")]


@figure("c1-02-gel-cubes", size=(FULL, 2.9),
        alt="Three cut cubes with edges of 1, 2 and 3 centimetres, side by side at one scale. Each has a blue "
            "rim of the same depth, 2.8 millimetres. The small one is almost all blue, with a tiny clear core. "
            "The large one is mostly clear.")
def gel_cubes(c):
    for edge, _, _, share in CUBES:
        core = edge - 2 * RIM
        assert round(1 - (core / edge) ** 3, 2) == int(share.rstrip(r"\%")) / 100
    for edge, x0, name, share in CUBES:
        c.polygon([(x0, 0), (x0 + edge, 0), (x0 + edge, edge), (x0, edge)], color="ink", width=1.0,
                  fill=tint(STORE, 0.3))
        core = edge - 2 * RIM
        c.polygon([(x0 + RIM, RIM), (x0 + RIM + core, RIM), (x0 + RIM + core, RIM + core), (x0 + RIM, RIM + core)],
                  color="ink", width=0.8, fill="white")
        c.text((x0 + edge / 2, edge + 1.5), name, pos="above")
        c.text((x0 + edge / 2, -2.0), share, pos="below", color=STORE)
    # a scale bar of 1 cm
    c.path([(0, -8), (10, -8)], color="ink", width=1.6)
    c.text((5, -8), "1 cm", pos="below", gap=2.4)
    c.text((58, -8), "simulated", pos="center", color="muted", size="footnotesize")
