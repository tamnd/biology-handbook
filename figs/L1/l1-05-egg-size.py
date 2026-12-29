"""L1, Chapter 5, fig:l1-05-egg-size. The model of Smith and Fretwell (1974) with made-up numbers: 1,000 units of energy,
and a chance to live p(s) = 0.6 (1 - exp(-(s - 8)/13)) for a young of s > 8 units."""

import math

from _l1_05 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure


def p(s):
    return 0.6 * (1 - math.exp(-(s - 8) / 13)) if s > 8 else 0.0


BEST = max((k / 100 for k in range(801, 4000)), key=lambda s: p(s) / s)


@figure("l1-05-egg-size", size=(w(1), 2.75), panels=2, cols=2, aspect="auto",
        alt="Two panels over the energy in one young, from 0 to 40 units. Panel a: the curve of the chance to"
            " live is zero up to 8 units, then rises and bends over towards 0.6. A dashed line from the origin"
            " touches it near 20 units. Panel b: the number of young that live out of 1,000 units rises from zero"
            " at 8 units to a top of 18 at 20 units and falls slowly to about 14 at 40 units.")
def egg_size(a, b):
    grid = [8 + 0.4 * k for k in range(81)]
    top = p(BEST) / BEST
    frame(a, (0, 40), (0, 0.6), "units in one young", "chance to live", xticks=(0, 10, 20, 30, 40),
          yticks=(0, 0.2, 0.4, 0.6))
    a.path([(0, 0), (0.58 / top, 0.58)], color="ink", width=0.9, dash="dashed")
    a.path([(0, 0), (8, 0)] + [(s, p(s)) for s in grid], color="accent", width=1.7)
    a.path([(BEST, 0), (BEST, p(BEST))], color="muted", width=0.9, dash="dotted")
    a.point((BEST, p(BEST)), color="ink", r=2.8)
    a.caption = "one young"
    frame(b, (0, 40), (0, 20), "units in one young", "young that live", xticks=(0, 10, 20, 30, 40),
          yticks=(0, 5, 10, 15, 20))
    b.path([(0, 0), (8, 0)] + [(s, 1000 * p(s) / s) for s in grid], color="accent", width=1.7)
    b.path([(BEST, 0), (BEST, 1000 * top)], color="muted", width=0.9, dash="dotted")
    b.point((BEST, 1000 * top), color="ink", r=2.8)
    b.caption = "1,000 units"
