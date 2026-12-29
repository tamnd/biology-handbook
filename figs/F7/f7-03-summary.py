"""F7, Chapter 3, fig:f7-03-summary. Four questions to one bottle."""

import numpy as np
from _f7_03 import CODE, GLOW, NIGHT, SHADE, around, bottle, dish, inch, oval, say  # noqa: F401
from bhb.figlib import figure


@figure(
    "f7-03-summary",
    size=(5.29, 3.0),
    alt=(
        "A bottle with a label in the middle, and four arrows to four small pictures with a question each. Who are "
        "you? Bars. Are you two? A dish with pale and dark cells. Who else is here? A nucleus with fine points around "
        "it. Are you still the same? A line that forks."
    ))
def summary(c):
    inch(c)
    bottle(c, 0, -0.12, 1.1)
    c.rounded_rect(-0.34, -0.34, 0.34, 0.0, 0.03, fill="white", color="ink", width=0.8)
    c.text((0, -0.17), r"\strut\textbf{T24}")
    x, y = 1.72, 0.72
    for sx, sy, word in ((-1, 1, "Who are you?"), (1, 1, "Are you two?"), (-1, -1, "Who else is here?"), (1, -1, "Are you still the same?")):
        c.arrow((sx * 0.62, 0.02 + sy * 0.26), (sx * 1.1, sy * 0.54), color="muted", width=1.2)
        say(c, sx * x, sy * y - 0.5, word)
    # bars
    c.segment((-x - 0.5, y - 0.32), (-x + 0.5, y - 0.32), width=0.9)
    for dx, h in ((-0.4, 0.3), (-0.27, 0.36), (-0.06, 0.6), (0.15, 0.25), (0.28, 0.44), (0.41, 0.33)):
        c.rounded_rect(-x + dx - 0.05, y - 0.32, -x + dx + 0.05, y - 0.32 + h, 0.01, fill=SHADE, color="ink", width=0.8)
    # a mixture
    dish(c, x, y, 0.34, 30)
    # a guest
    c.rounded_rect(-x - 0.52, -y - 0.32, -x + 0.52, -y + 0.36, 0.05, fill=NIGHT, color="ink", width=0.8)
    o = (-x, -y + 0.02, 0.25, 0.16, 0.3)
    c.polygon(oval(*o), fill=GLOW, color=GLOW, width=0.4)
    for p in around(np.random.default_rng(5), o, 60, 1.18, 1.8):
        c.circle(p, 0.013, n=12, fill=GLOW, color=GLOW, width=0.1)
    # a drift
    c.segment((x - 0.52, -y), (x - 0.12, -y), width=1.8)
    for s in (1, -1):
        c.polyline([(x - 0.12, -y), (x + 0.02, -y + 0.22 * s), (x + 0.5, -y + 0.22 * s)], width=1.8)
    c.point((x + 0.26, -y + 0.22), color="accent", r=3.2)
