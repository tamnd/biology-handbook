"""A1, Chapter 2, fig:a1-02-cavities (section 4). Three ways to fill the room between gut and skin."""

import numpy as np

from _a1_02 import say, w
from _layers import MIDDLE, hollow, inner, legend, middle, outer, oval
from bhb.figlib import figure

W, H = w(1), 2.45
CY = 1.36


@figure("a1-02-cavities", size=(W, H), aspect="equal",
        alt="Three round cuts through worms. Panel a, no cavity: the middle layer fills all the room between the outer layer and the gut. Panel b, a cavity "
            "between the layers: white room lies between a ring of middle layer on the outside and the bare inner layer of the gut. Panel c, a "
            "cavity inside the middle layer: white room with middle layer on both sides, on the body wall and round the gut, and two thin bridges "
            "of middle layer that hold the gut.")
def cavities(c):
    c.view(0, W, 0, H)
    xs = (0.88, 2.64, 4.41)
    for x, name in zip(xs, ("(a)~no cavity", "(b)~between layers", "(c)~in the middle layer"), strict=True):
        say(c, x, H - 0.13, name)
        outer(c, oval(x, CY, 0.74))
    x = xs[0]
    middle(c, oval(x, CY, 0.67), holes=[oval(x, CY, 0.29)], step=0.085)
    x = xs[1]
    middle(c, oval(x, CY, 0.67), holes=[oval(x, CY, 0.52)], step=0.075)
    hollow(c, oval(x, CY, 0.52))
    say(c, x, CY - 0.405, "cavity")
    x = xs[2]
    middle(c, oval(x, CY, 0.67), holes=[oval(x, CY, 0.52)], step=0.075)
    hollow(c, oval(x, CY, 0.52))
    c.polygon(np.array([(-0.035, 0.53), (-0.035, 0.30), (0.035, 0.30), (0.035, 0.53)]) + (x, CY), fill=MIDDLE, color="ink", width=0.4)
    c.polygon(np.array([(-0.035, -0.53), (-0.035, -0.30), (0.035, -0.30), (0.035, -0.53)]) + (x, CY), fill=MIDDLE, color="ink", width=0.4)
    middle(c, oval(x, CY, 0.345), holes=[oval(x, CY, 0.275)], step=0.06)
    c.path([(x + 0.40, CY - 0.18), (x + 0.62, CY - 0.72)], color="ink", width=0.6)
    say(c, x + 0.86, CY - 0.80, "cavity", pos="left")
    for x in xs:
        inner(c, oval(x, CY, 0.27), oval(x, CY, 0.19))
        say(c, x, CY, "gut")
    legend(c, 0.55, 0.12, [("outer", "outer layer", 1.5), ("middle", "middle layer", 1.55), ("inner", "inner layer")])
