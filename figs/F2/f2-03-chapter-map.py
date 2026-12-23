"""F2, Chapter 3, fig:chapter-map. The path of the chapter: five stops, from why a bond forms to the energy it holds."""

import math

from _f2_03 import CODE, w  # noqa: F401
from bhb.figlib import figure


def dip(c, x, y):
    pts = [(x - 0.26 + 0.52 * i / 20, y - 0.2 * math.exp(-((i / 20 - 0.5) * 4) ** 2) + 0.12) for i in range(21)]
    c.spline(pts, color="ink", width=0.9)
    c.point((x - 0.16, y + 0.12), color="ink", r=1.6)
    c.point((x + 0.16, y + 0.12), color="ink", r=1.6)


def give(c, x, y):
    c.circle((x - 0.18, y), 0.1, color="ink", width=0.8)
    c.circle((x + 0.18, y), 0.1, color="ink", width=0.8)
    c.arc((x, y + 0.02), 0.18, 160, 20, color="ink", width=0.7)
    c.point((x, y + 0.2), color="ink", r=1.5)


def share(c, x, y):
    c.circle((x - 0.16, y), 0.12, color="ink", width=0.8)
    c.circle((x + 0.16, y), 0.12, color="ink", width=0.8)
    c.point((x - 0.03, y), color="ink", r=1.5)
    c.point((x + 0.03, y), color="ink", r=1.5)


def unequal(c, x, y):
    c.circle((x - 0.16, y), 0.1, color="ink", width=0.8)
    c.circle((x + 0.18, y), 0.14, color="ink", width=0.8)
    c.point((x + 0.06, y), color="ink", r=1.5)
    c.point((x + 0.12, y), color="ink", r=1.5)


def cost(c, x, y):
    c.circle((x - 0.2, y - 0.05), 0.1, color="ink", width=0.8)
    c.circle((x + 0.2, y - 0.05), 0.1, color="accent", width=0.9)
    c.arrow((x, y - 0.18), (x, y + 0.28), color="accent", width=0.9)


STOPS = [
    (0.0, dip, ["Why atoms", "join"], False),
    (2.1, give, ["Giving and", "taking"], False),
    (4.2, share, ["Sharing"], False),
    (6.3, unequal, ["Sharing that", "is not equal"], False),
    (8.6, cost, ["The cost of", "breaking"], True),
]


@figure("f2-03-chapter-map", size=(w(0.9), 2.2), aspect="auto",
        alt="A path with five stops, left to right. Why atoms join, two atoms moving together into a dip. Giving and"
            " taking, one atom handing a dot to another. Sharing, two atoms with a shared pair of dots between them."
            " Sharing that is not equal, a shared pair pulled closer to one atom. The cost of breaking, a bond being"
            " pulled apart with an upward energy arrow. The last stop is drawn a little larger.")
def chapter_map(c):
    c.path([(-0.5, 0), (9.2, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title, big in STOPS:
        c.point((x, 0), color="accent" if big else "ink", r=2.6 if big else 2.0)
        icon(c, x, 0.78)
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="center", size="footnotesize",
                   color="accent" if big else "ink")
