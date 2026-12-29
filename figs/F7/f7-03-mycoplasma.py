"""F7, Chapter 3, fig:f7-03-mycoplasma. A stain for DNA on a clean culture and on one with mycoplasma, at one scale."""

import numpy as np
from _f7_03 import CODE, GLOW, NIGHT, around, inch, inside, oval, say  # noqa: F401
from bhb.figlib import figure

UM = 0.0535  # inches in a micrometre of the field
R = 1.22
NUCLEI = [(-0.5, 0.55, 0.4), (0.46, 0.62, -0.5), (-0.62, -0.38, 1.2), (0.12, -0.12, 0.1), (0.62, -0.56, 2.4)]


@figure(
    "f7-03-mycoplasma",
    size=(5.29, 2.85),
    alt=(
        "Two round dark fields, as through a microscope. Left, clean: five pale blue ovals and nothing between them. "
        "Right, with guests: five ovals, and around each many fine points of the same colour, none inside the ovals. "
        "A bar shows ten micrometres, about the length of an oval."
    ))
def mycoplasma(c):
    inch(c)
    ovals = [(x, y, 5.4 * UM, 3.9 * UM, t) for x, y, t in NUCLEI]
    rng = np.random.default_rng(11)
    for x0, word, guests in ((0, "clean", False), (2.66, "with guests", True)):
        c.circle((x0, 0), R, fill=NIGHT, color="ink", width=1.0)
        for x, y, a, b, t in ovals:
            c.polygon(oval(x + x0, y, a, b, t), fill=GLOW, color=GLOW, width=0.4)
        if guests:
            pts = [p for o in ovals for p in around(rng, o, 62)]
            pts = [p for p in pts if not any(inside(p, o, 1.1) for o in ovals) and np.hypot(*p) < R - 0.05]
            assert len(pts) > 200
            for x, y in pts:
                c.circle((x + x0, y), 0.25 * UM, n=10, fill=GLOW, color=GLOW, width=0.05)
        say(c, x0, R + 0.16, word)
    c.segment((2.66 - 5 * UM, -1.03), (2.66 + 5 * UM, -1.03), color="white", width=2.2)
    c.label((2.66, -1.0), r"10\,\mu\mathrm{m}", pos="above", color="white", gap=1.5)
