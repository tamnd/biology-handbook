"""F6, Chapter 4, fig:f6-04-chamber (03-one-job-for-each-function.md). Two made-up counts in the middle square, and the
chamber from the side. The cells of each count are placed by chance with a fixed seed, and none lies on a line."""

import numpy as np

from _f6_04 import CASE, head, lead, rect, say, w, yeast
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.40
SIDE = 1.80
Y0 = 1.10
MORNING, NOON = 52, 21


def places(n, seed):
    """n places in the 5 by 5 squares: clear of each other and of the lines."""
    rs, out, s = sh.rng("chamber", seed), [], SIDE / 5
    for p in rs.uniform(0.07, SIDE - 0.07, (4000, 2)):
        if len(out) == n:
            break
        if min(p % s) > 0.062 and max(p % s) < s - 0.062 and all(np.hypot(*(p - q)) > 0.125 for q in out):
            out.append(p)
    assert len(out) == n
    return out


@figure("f6-04-chamber", size=(W, H), aspect="equal",
        alt="Two square grids of five by five squares, seen through a microscope, with round yeast cells on them. The left grid, nine o'clock, holds 52 cells and carries the words not diluted. The right grid, twelve o'clock, holds 21 cells "
            "and carries the words diluted ten times. A side view below shows the grid, the cover glass and the gap of 0.1 mm between them.")
def chamber(c):
    c.view(0, W, 0, H)
    for x0, n, title, words, seed in ((0.42, MORNING, "9:00", "not diluted", 3), (3.07, NOON, "12:00", "diluted ten times", 8)):
        rect(c, x0, Y0, x0 + SIDE, Y0 + SIDE, tint("water", 0.88), width=1.2)
        for i in range(1, 5):
            v = i * SIDE / 5
            c.segment((x0 + v, Y0), (x0 + v, Y0 + SIDE), color="mutedtext", width=0.6)
            c.segment((x0, Y0 + v), (x0 + SIDE, Y0 + v), color="mutedtext", width=0.6)
        spots = places(n, seed)
        assert len(spots) == n
        for i, (u, v) in enumerate(spots):
            yeast(c, x0 + u, Y0 + v, 0.046, angle=70 * i, k=0.6)
        head(c, x0 + SIDE / 2, Y0 + SIDE + 0.35, title)
        say(c, x0 + SIDE / 2, Y0 + SIDE + 0.13, words)
    # the chamber from the side
    m, y = 2.55, 0.10
    c.polygon([(m - 1.25, y), (m + 1.25, y), (m + 1.25, y + 0.42), (m + 0.86, y + 0.42), (m + 0.86, y + 0.16), (m + 0.62, y + 0.16), (m + 0.62, y + 0.32), (m - 0.62, y + 0.32), (m - 0.62, y + 0.16), (m - 0.86, y + 0.16), (m - 0.86, y + 0.42), (m - 1.25, y + 0.42)],
              fill=tint("ink", 0.86), color="ink", width=1.0)
    rect(c, m - 0.62, y + 0.32, m + 0.62, y + 0.42, tint("water", 0.70), None)
    c.segment((m - 0.62, y + 0.32), (m + 0.62, y + 0.32), width=1.0)
    rect(c, m - 1.05, y + 0.42, m + 1.05, y + 0.50, "white", width=1.0)
    for v in (-0.45, -0.20, 0.08, 0.40):
        yeast(c, m + v, y + 0.352, 0.026, k=0.5)
    say(c, 0.10, 0.70, "cover glass", pos="right")
    lead(c, (0.86, 0.70), (1.62, 0.57))
    say(c, 0.10, 0.22, "grid", pos="right")
    lead(c, (0.44, 0.22), (1.20, 0.22), (1.99, 0.40))
    say(c, W - 0.10, 0.70, "gap, 0.1 mm", pos="left")
    lead(c, (W - 0.92, 0.70), (3.72, 0.62), (3.10, 0.475))
