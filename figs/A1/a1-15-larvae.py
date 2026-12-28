"""A1, Chapter 15, fig:a1-15-larvae (section 5). Three animals that sit still when grown and swim when young."""

import numpy as np

from _a1_15 import CODE, MUD, ROCK, SEA, barnacle, clam, nauplius, rect, say, sea, trochophore, tubeworm, veliger, lines, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.55
COLS = (0.95, 2.65, 4.35)


@figure("a1-15-larvae", size=(W, H), aspect="equal",
        alt="Three columns under the wavy surface of the sea, each with a larva above, an arrow and a grown animal below. Barnacle: a shield with three pairs of bristly limbs; a cone of plates on a rock. Clam: two tiny"
            " valves with a round sail of hairs; a clam in mud with a long tube. Bristle worm: a spinning top with a belt of hairs; a white tube with a fan on a stone.")
def larvae(c):
    c.view(0, W, 0, H)
    for x, name in zip(COLS, ("barnacle", "clam", "bristle worm"), strict=True):
        say(c, x, 3.40, "\\textbf{" + name + "}")
    for x in (1.80, 3.50):
        c.segment((x, 0.08), (x, 3.48), color="muted", width=0.5)
    nauplius(c, COLS[0], 2.60, 0.80)
    veliger(c, COLS[1], 2.58, 0.86)
    trochophore(c, COLS[2], 2.58, 0.68)
    for x, t in zip(COLS, (["1 to 2 months"], ["2 to 3 weeks"], ["2 to 3 weeks", "in summer"]), strict=True):
        lines(c, x, 2.05, t)
    for x in COLS:
        sea(c, x - 0.74, x + 0.74, 3.17, waves=5, color="water", width=1.4)
        c.path([(x, 1.92 if x < 4 else 1.76), (x, 1.54)], color="ink", width=1.2, arrow="->")
    # the grown animals
    t = np.linspace(-0.74, 0.74, 20)
    c.polygon(list(np.stack([COLS[0] + t, 0.62 - 0.10 * (t / 0.74) ** 6], axis=1)) + [(COLS[0] + 0.70, 0.30), (COLS[0] - 0.70, 0.30)], fill=ROCK, color="ink", width=0.7)
    barnacle(c, COLS[0], 0.62, 0.82, limb_width=1.2)
    rect(c, COLS[1] - 0.74, 0.28, COLS[1] + 0.74, 1.40, fill=MUD, color=None)
    c.segment((COLS[1] - 0.74, 1.40), (COLS[1] + 0.74, 1.40), color="ink", width=0.8)
    clam(c, COLS[1], 0.62, 0.60, siphon=0.68)
    c.spline([(COLS[2] - 0.72, 0.42), (COLS[2] - 0.60, 0.66), (COLS[2] - 0.2, 0.76), (COLS[2] + 0.3, 0.74), (COLS[2] + 0.66, 0.60), (COLS[2] + 0.72, 0.40), (COLS[2] + 0.4, 0.30), (COLS[2] - 0.4, 0.30)],
             closed=True, fill=ROCK, color="ink", width=0.7)
    tubeworm(c, COLS[2] - 0.10, 0.76, 1.0)
    for x, t in zip(COLS, ("sits on rock", "sits in mud", "sits on stone"), strict=True):
        say(c, x, 0.14, t)
