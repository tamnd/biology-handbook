"""L1, Chapter 4, fig:l1-04-shrimp-grid (03-a-space-with-many-axes.md). The share of 18 larvae of the marsh grass shrimp that
became postlarvae in 18 kinds of water, from data/L1/shrimp-larvae (refs/sandifer1973.yaml)."""

import math

from _l1_04 import CODE, SHRIMPS, rows, w, words  # noqa: F401
from bhb.figlib import figure, tint

SALT, WARMTH = (5, 10, 15, 20, 25, 30), (20, 25, 30)
R = 0.33


@figure("l1-04-shrimp-grid", size=(w(0.9), 3.0), aspect="equal",
        alt="A grid of 18 circles. The horizontal axis is the salt of the water from 5 to 30 per mille, the vertical axis"
            " the temperature with rows at 20, 25 and 30 degrees Celsius. The filled part of each circle is the share of"
            " larvae that became postlarvae. A thick line runs round the twelve circles that are at least half full: 10"
            " to 30 per mille at 20 and 25 degrees, and 20 and 30 per mille at 30 degrees. A dashed box round 10 to 30"
            " per mille and all three rows holds these twelve and three circles that are less than half full, at 30"
            " degrees with 10, 15 and 25 per mille.")
def shrimp_grid(c):
    c.view(-1.55, 5.75, -1.45, 3.0)
    good = set()
    for r in rows(SHRIMPS, "survivors.csv"):
        i, j = SALT.index(int(r["salinity_per_mille"])), WARMTH.index(int(r["temperature_c"]))
        n, k = int(r["larvae"]), int(r["postlarvae"])
        if 2 * k >= n:
            good.add((i, j))
        c.circle((i, j), R, fill="white", color="ink", width=0.8)
        if k:
            pts = [(i, j)] + [(i + R * math.sin(t), j + R * math.cos(t))
                              for t in (2 * math.pi * k / n * m / 60 for m in range(61))]
            c.polygon(pts, fill=tint("accent", 0.35), color="ink", width=0.6)
    line = [(0.5, -0.45), (5.45, -0.45), (5.45, 2.45), (4.5, 2.45), (4.5, 1.5), (3.5, 1.5), (3.5, 2.45), (2.5, 2.45),
            (2.5, 1.5), (0.5, 1.5)]
    assert good == {(i, j) for i in range(1, 6) for j in (0, 1)} | {(3, 2), (5, 2)}
    c.polygon(line, fill=None, color="ink", width=2.2)
    c.polygon([(0.4, -0.55), (5.55, -0.55), (5.55, 2.55), (0.4, 2.55)], fill=None, color="muted", width=1.1, dash="dashed")
    c.arrow((-0.6, -0.75), (5.75, -0.75), color="ink", width=0.8)
    c.arrow((-0.6, -0.75), (-0.6, 2.75), color="ink", width=0.8)
    for i, v in enumerate(SALT):
        c.tick((i, -0.75))
        c.text((i, -0.98), str(v), size="footnotesize")
    for j, v in enumerate(WARMTH):
        c.tick((-0.6, j), direction=(1, 0))
        c.text((-0.86, j), str(v), size="footnotesize")
    words(c, 2.5, -1.3, "salt in the water (‰)", color="mutedtext")
    words(c, -1.5, 2.85, "temperature (°C)", pos="right", color="mutedtext")
