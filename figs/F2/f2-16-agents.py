"""F2, Chapter 16, fig:agents. The reducing agent gives electrons and is itself oxidised; the oxidising agent takes
them and is itself reduced. The example is zinc and a copper ion."""

import random

from _f2_16 import CODE, COPPER, ZINC, beaker, w  # noqa: F401
from _f2_kit import lines
from bhb.figlib import figure


@figure("f2-16-agents", size=(w(0.98), 2.7),
        alt="Two boxes joined by an arrow of electrons running left to right. The left box holds zinc metal, labelled"
            " the reducing agent: it gives electrons, so it is itself oxidised to a zinc ion. The right box holds a"
            " copper ion, labelled the oxidising agent: it takes electrons, so it is itself reduced to copper metal."
            " The electron arrow carries two electrons from the zinc to the copper ion. A line below reads an agent is"
            " named for what it does to its partner, not for what happens to itself.")
def agents(c):
    beaker(c, 0, 0, 2.1, 1.75, full=0.78)
    # the zinc strip: whole above the liquid, eaten away in it
    c.polygon([(-0.78, 2.1), (-0.5, 2.1), (-0.5, 1.3), (-0.55, 1.15), (-0.53, 1.0), (-0.59, 0.85), (-0.57, 0.65),
               (-0.61, 0.45), (-0.66, 0.4), (-0.7, 0.5), (-0.7, 0.7), (-0.73, 0.9), (-0.72, 1.1), (-0.78, 1.3)],
              fill=ZINC, width=1.0)
    rng = random.Random(3)
    for i in range(22):
        y = 0.42 + 0.036 * i
        x = (-0.6 + 0.085 * (y - 0.42)) if i % 2 else (-0.7 - 0.05 * (y - 0.42))
        c.circle((x + rng.uniform(-0.015, 0.015), y), rng.uniform(0.028, 0.045), fill=COPPER, width=0.4)
    for i in range(46):
        x = rng.gauss(-0.35, 0.3)
        if -0.98 < x < 0.95:
            c.circle((x, 0.045 + rng.uniform(0, 0.09) * max(0.0, 1 - abs(x + 0.35) / 0.6)), 0.04, fill=COPPER, width=0.4)
    # the electrons go to the copper ions
    c.text((0.16, 1.02), "electrons", pos="above", color="accent")
    c.arrow((-0.44, 0.94), (0.55, 0.94), color="accent", width=1.6)
    for x, y in ((0.76, 0.94), (0.2, 0.55), (0.78, 0.4)):
        c.circle((x, y), 0.17, fill="#7fb2e3", width=0.9)
        c.label((x, y), r"\mathrm{Cu^{2+}}", pos="center")
    lines(c, (-1.25, 1.5), r"zinc loses\\electrons:\\reducing agent,\\oxidised", pos="left", align="right")
    c.segment((-1.22, 1.65), (-0.8, 1.65), color="muted", width=0.8)
    lines(c, (1.25, 0.55), r"copper gains\\electrons:\\oxidising agent,\\reduced", pos="right", align="left")
    c.path([(1.22, 0.2), (1.12, 0.09), (0.2, 0.09)], color="muted", width=0.8)
    lines(c, (1.25, 1.5), r"the blue fades as\\copper ions leave\\the solution", pos="right", align="left",
          color="water")
