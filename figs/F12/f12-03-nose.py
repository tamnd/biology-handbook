"""F12, Chapter 3, fig:f12-03-nose (02-a-nose-is-no-test.md). The nose meets two bowls: one with spoilers, one with makers of illness."""

import numpy as np

from _f12_03 import PALE, bowl, dot, head, nose, oval, put, rod, say, scatter, view, w, waves
from bhb.figlib import figure

W, H = w(1), 3.10


@figure("f12-03-nose", size=(W, H), aspect="equal",
        alt="Two bowls of soup side by side, each with a nose above it and a round view of the bacteria in it. Left: many spoilers, drawn as rods, and wavy lines of smell that "
            "reach the nose. The words say: smells bad, throw it away. Right: many makers of illness, drawn as round cells, and no wavy lines. The words say: smells fine, "
            "and can make you ill.")
def two(c):
    c.view(0, W, 0, H)
    rng = np.random.default_rng(4)
    for i in range(2):
        x0, x1 = (0.02, W / 2 - 0.05) if i == 0 else (W / 2 + 0.05, W - 0.02)
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        x = x0 + 0.76
        head(c, (x0 + x1) / 2, H - 0.18, ["The spoilers", "The makers of illness"][i])
        nose(c, put(x + 0.36, 2.26, 0.92), 1.0)
        y = 1.22
        bowl(c, x, y, 1.12, 0.46)
        c.polygon(oval(x, y, 0.555, 0.09), fill=PALE, color="ink", width=1.2)
        if i == 0:
            waves(c, x - 0.10, y + 0.16, 0.44, 0.58, 3)
        vx = x1 - 0.52
        view(c, vx, 1.20, 0.42)
        c.path([(x + 0.30, y - 0.10), (vx - 0.40, 1.32)], color="ink", width=0.6)
        c.path([(x + 0.30, y - 0.10), (vx - 0.40, 1.08)], color="ink", width=0.6)
        for u, v in scatter(16, 0.34, seed=9 + i):
            if i == 0:
                rod(c, vx + u, 1.20 + v, 0.115, rng.uniform(0, 180))
            else:
                dot(c, vx + u, 1.20 + v, 0.034)
        say(c, (x0 + x1) / 2, 0.48, ["smells bad:", "smells fine,"][i])
        say(c, (x0 + x1) / 2, 0.26, ["throw it away", "and can make you ill"][i])
