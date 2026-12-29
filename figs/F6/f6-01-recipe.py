"""F6, Chapter 1, fig:f6-01-recipe (01-a-recipe-for-a-machine.md). One recipe, three drawings."""

import numpy as np

from _f6_01 import say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import MAIN

W, H = w(1), 2.00


def ring(c, x, y, r, seed):
    """A circle drawn by hand: it does not close with care."""
    rs = sh.rng("hand", seed)
    t = np.linspace(0.4, 0.4 + 2 * np.pi + 0.22, 70)
    rr = r * (1 + 0.018 * np.sin(2 * t + rs.uniform(0, 6)) + 0.012 * np.sin(3 * t + rs.uniform(0, 6)) + 0.03 * (t - 0.4) / 6)
    c.path(np.stack([x + rr * np.cos(t), y + rr * np.sin(t)], axis=1), color="ink", width=1.7)


@figure("f6-01-recipe", size=(W, H), aspect="equal",
        alt="Three drawings side by side made from one recipe with a large circle, a small circle and a dot. In drawing a, what you meant, the small circle sits on top of the large one like a bud and the dot is in the middle of the "
            "large circle. In drawing b, the small circle is inside the large one, and the dot is in the small circle. In drawing c, the two circles stand far apart, and the dot lies in the empty space halfway between them.")
def recipe(c):
    c.view(0, W, 0, H)
    wide, gap = 1.66, 0.155
    for i, words in enumerate(("(a)~what you meant", "(b)~by the same words", "(c)~by the same words")):
        x = i * (wide + gap)
        c.polygon([(x + 0.03, 0.31), (x + wide + 0.03, 0.27), (x + wide + 0.03, 1.93), (x + 0.03, 1.97)], fill=tint("ink", 0.80), color=None)
        c.polygon([(x, 0.34), (x + wide, 0.34), (x + wide, 1.98), (x, 1.98)], fill="white", color="ink", width=0.8)
        say(c, x + wide / 2, 0.13, words)
    dot = dict(color="ink", layer=MAIN)
    x = wide / 2
    ring(c, x, 0.93, 0.44, 1)
    ring(c, x + 0.02, 1.63, 0.22, 2)
    c.stipple([(x, 0.93)], 0.085, **dot)
    x += wide + gap
    ring(c, x, 1.14, 0.58, 3)
    ring(c, x + 0.16, 1.22, 0.23, 4)
    c.stipple([(x + 0.17, 1.22)], 0.085, **dot)
    x += wide + gap
    ring(c, x - 0.36, 0.83, 0.38, 5)
    ring(c, x + 0.54, 1.68, 0.19, 6)
    c.stipple([(x + 0.15, 1.32)], 0.085, **dot)
