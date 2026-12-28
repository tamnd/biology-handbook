"""C1, Chapter 15, fig:two-deaths. Two rows of four frames, each a film of one cell over time. The top row is ordered
death (apoptosis): the cell shrinks, forms blebs, breaks into sealed parcels, and a neighbour swallows them. The
bottom row is death by injury (necrosis): the cell swells, its membrane tears, and its contents spill. Our own
schematic, not to scale."""

import math


from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape

from _c1_15 import DNA, KEY, alive, blebbing, burst, eater, parcels, w


@figure("c1-15-two-deaths", size=(w(1), 3.2), alt="Two rows of four frames, each row a film of one cell over time. The top row, apoptosis, shows the cell "
            "shrink, form rounded blebs, break into several small sealed parcels, and then be swallowed by a "
            "neighbour. The bottom row, necrosis, shows the cell swell, its membrane tear, and its contents spill "
            "out as a ragged mess.")
def two_deaths(c):
    inches(c, w(1), 3.2)
    xs = [0.52 + 1.36 * k for k in range(4)]
    for y, title, words in ((2.34, "apoptosis, ordered death", ("healthy", "shrinks, blebs", "sealed parcels", "eaten whole")),
                            (0.7, "necrosis, death by injury", ("healthy", "swells", "tears, spills", "defence cells come"))):
        c.text((0.0, y + 0.66), title, pos="right", gap=0, color="accent")
        for k in range(4):
            c.text((xs[k], y - 0.6), words[k], pos="center")
            if k < 3:
                c.arrow((xs[k] + 0.6, y), (xs[k] + 0.78, y), width=1.1)
    y = 2.34
    alive(c, (xs[0], y), 0.36, "same")
    blebbing(c, (xs[1], y), 0.29, "film")
    parcels(c, (xs[2], y), 0.38, "film")
    eater(c, (xs[3], y), 0.45, "film")
    y = 0.7
    alive(c, (xs[0], y), 0.36, "same")
    alive(c, (xs[1], y), 0.45, "swollen", k=0.9)
    burst(c, (xs[2], y), 0.37, "film")
    burst(c, (xs[3], y), 0.33, "film")
    for dx, dy in ((-0.52, 0.24), (0.44, -0.04), (-0.4, -0.32), (0.3, 0.43)):
        p = (xs[3] + dx, y + dy)
        c.spline(shape.place(shape.blob(0.11, 0.1, 0.12, shape.rng("defence", dx)), p), color=KEY, width=0.9, closed=True,
                 fill=tint(KEY, 0.85))
        for t in (90, 210, 330):
            c.circle((p[0] + 0.035 * math.cos(math.radians(t)), p[1] + 0.035 * math.sin(math.radians(t))), 0.028,
                     fill=tint(DNA, 0.45), color=DNA, width=0.4)
