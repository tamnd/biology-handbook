"""A1, Chapter 15, fig:a1-15-same-swimmer (section 6). One trochophore, and the two ways to a bristle worm and to a snail."""

import numpy as np

from _a1_08 import ragworm
from _a1_15 import CLEAR, CODE, GUEST, SHELL, SKIN, at, belt, lead, lines, oval, say, trochophore, veliger, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55


def late_worm(c, x, y, s):
    """A worm larva with a growing row of segments between the mouth and the rear belt."""
    for u in (-0.03, 0.0, 0.03):
        c.segment((x + u * s, y + 0.60 * s), (x + 2.2 * u * s, y + 0.76 * s), color="ink", width=0.8)
    for k in range(5):
        a, b = 0.17 - 0.02 * k, 0.15 - 0.02 * k
        top = y + (0.05 - 0.12 * k) * s
        for m in (-1, 1):
            c.segment((x + m * a * s, top - 0.06 * s), (x + m * (a + 0.12) * s, top - 0.12 * s), color="ink", width=0.7)
        c.polygon([(x - a * s, top), (x + a * s, top), (x + b * s, top - 0.12 * s), (x - b * s, top - 0.12 * s)], fill=SKIN, color="ink", width=0.8)
    c.polygon(oval(x, y - 0.60 * s, 0.065 * s, 0.06 * s), fill=CLEAR, color="ink", width=0.8)
    c.spline([(x, y + 0.62 * s), (x + 0.20 * s, y + 0.52 * s), (x + 0.33 * s, y + 0.28 * s), (x + 0.20 * s, y + 0.06 * s), (x, y + 0.03 * s), (x - 0.20 * s, y + 0.06 * s), (x - 0.33 * s, y + 0.28 * s), (x - 0.20 * s, y + 0.52 * s)],
             closed=True, fill=CLEAR, color="ink", width=0.9)
    belt(c, x, y + 0.28 * s, 0.33 * s, 0.05 * s, 0.11 * s)
    belt(c, x, y - 0.55 * s, 0.075 * s, 0.015 * s, 0.07 * s, n=6, width=0.7)


def creeper(c, x, y, s):
    """A snail that creeps to the right."""
    c.spline(at([(-0.62, 0.0), (0.50, 0.0), (0.62, 0.10), (0.56, 0.24), (0.40, 0.24), (0.15, 0.14), (-0.3, 0.10)], x, y, s), closed=True, fill=SKIN, color="ink", width=0.9)
    for u in (0.48, 0.56):
        c.segment(*at([(u, 0.22), (u + 0.07, 0.38)], x, y, s), color="ink", width=0.9)
    c.polygon(oval(x - 0.06 * s, y + 0.38 * s, 0.33 * s, 0.30 * s), fill=SHELL, color="ink", width=0.9)
    t = np.linspace(0, 4.6 * np.pi, 80)
    r = 0.27 * (1 - t / (5.0 * np.pi))
    c.path(at(np.stack([-0.06 + r * np.cos(t - 0.9), 0.37 + r * np.sin(t - 0.9)], axis=1), x, y, s), color="ink", width=0.8)


@figure("a1-15-same-swimmer", size=(W, H), aspect="equal",
        alt="Left: a larva like a spinning top with a tuft of hairs, three belts of hairs, a mouth at the side and a gut. An arrow leads up by way of a larva with a row of segments to a"
            " bristle worm, and another leads down by way of a larva with a small shell and a wide sail to a snail.")
def swimmer(c):
    c.view(0, W, 0, H)
    x, y, s = 1.18, 1.78, 1.62
    trochophore(c, x, y, s, hair=1.3, width=1.1)
    say(c, x, 3.10, "tuft")
    say(c, 0.05, 2.46, "belt 1", pos="right")
    lead(c, (0.30, 2.36), (0.50, 2.02))
    say(c, 0.05, 1.18, "belt 2", pos="right")
    lead(c, (0.36, 1.27), (0.70, 1.50))
    say(c, 0.05, 0.86, "belt 3", pos="right")
    lead(c, (0.52, 0.90), (0.95, 1.12))
    say(c, 2.12, 1.40, "mouth", pos="right")
    lead(c, (2.10, 1.44), (1.79, 1.65))
    say(c, 1.72, 0.86, "gut", pos="right")
    lead(c, (1.70, 0.90), (1.24, 1.33))
    c.path([(2.02, 2.20), (2.52, 2.56)], color="ink", width=1.4, arrow="->")
    c.path([(2.02, 1.02), (2.52, 0.82)], color="ink", width=1.4, arrow="->")
    late_worm(c, 3.00, 2.66, 0.92)
    c.path([(3.42, 2.62), (3.72, 2.62)], color="ink", width=1.4, arrow="->")
    ragworm(c, 4.52, 2.62, 1.42, color=tint("ink", 0.35))
    veliger(c, 3.00, 0.92, 0.95, coil=True)
    c.path([(3.52, 0.88), (3.82, 0.88)], color="ink", width=1.4, arrow="->")
    creeper(c, 4.54, 0.66, 0.95)
    say(c, 3.00, 1.85, "a trunk grows")
    say(c, 4.52, 1.85, "bristle worm")
    say(c, 3.00, 0.24, "a sail, a shell")
    say(c, 4.52, 0.24, "snail")
