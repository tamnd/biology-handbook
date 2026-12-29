"""B1, Chapter 10, fig:b1-10-opening-plate (index.md). Two rods in two fields of view, and a film of RNA pieces under each."""

import math

import numpy as np

from _b1_10 import MID, head, rod, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
R = 1.12
UM = 0.115  # inches for one micrometre
MIDY = 2.02


def field(c, x, wide, long, bent, key):
    """Rods of the width and the length (in micrometres) scattered in a round field."""
    c.polygon([(x + R * math.cos(a), MIDY + R * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 100, endpoint=False)], fill=tint("muted", 0.90), color="ink", width=1.4)
    rs = sh.rng("b1-10", key)
    placed = []
    tries = 0
    while len(placed) < 19 and tries < 9000:
        tries += 1
        size = rs.uniform(*long) * UM
        a = rs.uniform(0, 180)
        r, t = R * math.sqrt(rs.uniform(0, 1)), rs.uniform(0, 2 * math.pi)
        p = np.array([x + r * math.cos(t), MIDY + r * math.sin(t)])
        d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        dots = [p + d * size * u for u in np.linspace(-0.5, 0.5, 9)]
        if any(np.hypot(*(q - (x, MIDY))) > R - 0.08 for q in dots) or any(abs(q[0] - x) < 0.45 and q[1] < MIDY - 0.68 for q in dots):
            continue
        if any(np.hypot(*(q - o)) < wide * UM + 0.045 for q in dots for o in placed_dots(placed)):
            continue
        placed.append(dots)
        rod(c, *p, size, wide * UM, a, bend=rs.uniform(-bent, bent), fill=MID, edge="ink", width=0.6)
    s = 5 * UM
    c.segment((x - s / 2, MIDY - 0.90), (x + s / 2, MIDY - 0.90), color="ink", width=2.2)
    say(c, x, MIDY - 0.79, r"$5\,\mu\mathrm{m}$")


def placed_dots(placed):
    return [o for q in placed for o in q]


SPOTS = [(0.12, 0.30, 0.05), (0.30, 0.42, 0.07), (0.36, 0.14, 0.045), (0.55, 0.34, 0.06), (0.62, 0.52, 0.04), (0.80, 0.18, 0.06), (0.98, 0.44, 0.07), (1.16, 0.26, 0.05),
         (1.30, 0.50, 0.045), (1.44, 0.16, 0.055), (1.86, 0.20, 0.045), (2.02, 0.48, 0.05), (2.12, 0.30, 0.04)]
ONLY = [(1.64, 0.40, 0.065), (1.10, 0.08, 0.05)]


def film(c, x, mine, other):
    x0 = x - 1.12
    c.rounded_rect(x0, 0.08, x0 + 2.24, 0.70, 0.03, fill=tint("muted", 0.82), color="ink", width=0.9)
    for u, v, r in [*SPOTS, mine]:
        c.circle((x0 + u, 0.09 + v), r, fill=tint("ink", 0.15), color=None)
    c.circle((x0 + other[0], 0.09 + other[1]), other[2] + 0.015, color="accent", width=1.8)


@figure("b1-10-opening-plate", size=(W, H), aspect="equal",
        alt="Two round fields of view of a microscope, side by side. Both show straight and slightly bent rods, in the left field about one micrometre wide and in the "
            "right field about half as wide. A scale bar of five micrometres stands in each. The left field is labelled hay, the right one sewage sludge. Under each "
            "field lies a strip of X-ray film with dark spots. Each film has an empty ring at a place where the other film has a spot.")
def plate(c):
    c.view(0, W, 0, H)
    a, b = 1.36, W - 1.36
    head(c, a, H - 0.14, "hay")
    head(c, b, H - 0.14, "sewage sludge")
    field(c, a, 1.0, (2.6, 4.2), 0.0, "hay-field")
    field(c, b, 0.5, (3.2, 6.8), 0.06, "sludge-field")
    film(c, a, ONLY[0], (1.32, 0.12, 0.05))
    film(c, b, (1.32, 0.12, 0.05), ONLY[0])
