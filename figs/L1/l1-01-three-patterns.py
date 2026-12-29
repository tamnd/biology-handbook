"""L1, Chapter 1, fig:l1-01-three-patterns. Three made-up fields with 32 plants in 16 squares: even, random and in clumps.
The random field is random.Random(7047); its counts have the variance 2.0. The clumps have the variance 12."""

import math
import random

from _l1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

EVEN = [(i + q, j + q) for i in range(4) for j in range(4) for q in (0.27, 0.73)]
_R = random.Random(7047)
RANDOM = [(_R.random() * 4, _R.random() * 4) for _ in range(32)]
CLUMPED = {(0, 2): 9, (1, 2): 5, (2, 1): 6, (3, 1): 10, (0, 1): 1, (3, 0): 1}       # column, row from below: plants
MIDDLE = {(0, 2): (0.62, 2.42), (1, 2): (1.36, 2.46), (2, 1): (2.62, 1.52), (3, 1): (3.42, 1.5), (0, 1): (0.7, 1.85),
          (3, 0): (3.3, 0.84)}


def clumps():
    """Points in the squares of CLUMPED, as sunflower seeds around the middles, all inside their squares."""
    out = []
    for (i, j), n in CLUMPED.items():
        mx, my = MIDDLE[i, j]
        for k in range(n):
            r, a = 0.1 * math.sqrt(k), 2.39996 * k + i
            x, y = mx + r * math.cos(a), my + r * math.sin(a)
            assert i < x < i + 1 and j < y < j + 1, (i, j, x, y)
            out.append((x, y))
    return out


def variance(pts):
    n = [0] * 16
    for x, y in pts:
        n[int(x) + 4 * int(y)] += 1
    return sum((k - 2) ** 2 for k in n) / 15


@figure("l1-01-three-patterns", size=(w(1), 2.0), panels=3, cols=3, aspect="equal",
        alt="Three square fields, each cut into 16 equal squares by thin lines, with 32 dots for plants in each. Panel a,"
            " even: two dots in each small square, in regular rows. Panel b, random: the dots are scattered, one small"
            " square has 6 dots, one has none, and the others have 1 to 3. Panel c, clumped: the dots stand in two dense"
            " groups, four small squares hold 10, 9, 6 and 5 dots, two hold 1, and ten are empty.")
def three_patterns(a, b, c):
    assert (len(EVEN), len(RANDOM), len(clumps())) == (32, 32, 32)
    assert (variance(EVEN), variance(RANDOM), variance(clumps())) == (0, 2, 12)
    for p, pts, name in ((a, EVEN, "even"), (b, RANDOM, "random"), (c, clumps(), "clumped")):
        p.view(-0.1, 4.1, -0.1, 4.1)
        p.polygon([(0, 0), (4, 0), (4, 4), (0, 4)], fill=tint("plastid", 0.9), color="ink", width=1.0)
        for k in (1, 2, 3):
            p.segment((k, 0), (k, 4), color="muted", width=0.6)
            p.segment((0, k), (4, k), color="muted", width=0.6)
        for x, y in pts:
            p.circle((x, y), 0.055, fill="ink", color=None)
        p.caption = name
