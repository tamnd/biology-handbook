"""M2, Chapter 11, fig:m2-11-opening-plate. A bar-tailed godwit over the sea at dusk, and what its fat becomes.

The bar has the masses of the mean young male of Piersma and Gill (2021): 367 g, of which 201 g are fat."""

import numpy as np
from _m2_11 import dioxide, drop, inch
from bhb.figlib import BACK, figure, tint

BROWN, DARK, BUFF = "#A87B52", "#4A3828", "#E9D3B4"


def godwit(c, x, y, s):
    """A godwit that flies to the right, seen from the side; about 2.6 s wide."""
    def T(pts):
        return [(x + s * a, y + s * b) for a, b in pts]

    # the far wing, behind the body
    c.spline(T([(0.12, 0.1), (0.2, 0.45), (0.02, 0.86), (-0.3, 1.18), (-0.16, 0.8), (-0.14, 0.45), (-0.12, 0.1)]), closed=True, fill="#8A6545", color=DARK, width=0.8, layer=2)
    # legs behind the tail
    for d in (0.0, -0.035):
        c.path(T([(-0.62, -0.02 + d), (-1.02, 0.0 + d)]), color=DARK, width=1.1, layer=2)
    # tail with its bars
    tail = [(-0.55, 0.08), (-0.92, 0.12), (-0.94, 0.02), (-0.55, -0.05)]
    c.polygon(T(tail), fill="white", color=DARK, width=0.8, layer=3)
    for k in range(4):
        a = -0.64 - 0.075 * k
        c.segment(*T([(a, 0.085), (a, -0.03)]), color=DARK, width=1.0, layer=4)
    # body, neck and head
    body = [(-0.62, 0.02), (-0.4, 0.13), (0.0, 0.18), (0.35, 0.17), (0.58, 0.2), (0.74, 0.27), (0.89, 0.24), (0.93, 0.15),
            (0.82, 0.07), (0.62, 0.02), (0.38, -0.12), (0.05, -0.2), (-0.3, -0.14)]
    c.spline(T(body), closed=True, fill=BUFF, color=DARK, width=1.0, layer=4)
    # the long bill, bent up a little
    c.polygon(T([(0.91, 0.2), (1.2, 0.205), (1.46, 0.25), (1.2, 0.17), (0.92, 0.14)]), fill=DARK, color=DARK, width=0.4, layer=4)
    c.circle(T([(0.81, 0.19)])[0], 0.02 * s, n=16, fill=DARK, color=DARK, width=0.3, layer=6)
    c.path(T([(0.93, 0.18), (0.72, 0.2), (0.62, 0.17)]), color=BROWN, width=0.8, layer=5)
    # the near wing: long and pointed, with a dark hand
    wing = [(0.3, 0.12), (0.3, 0.5), (0.05, 0.95), (-0.38, 1.36), (-0.3, 0.96), (-0.3, 0.6), (-0.28, 0.14), (0.0, 0.05)]
    c.spline(T(wing), closed=True, fill=BROWN, color=DARK, width=1.0, layer=5)
    for k in range(6):
        u = k / 5
        p = (0.2 - 0.42 * u, 0.2 - 0.02 * u)
        q = (0.12 - 0.36 * u, 0.8 + 0.06 * u - 0.12 * u * u)
        c.path(T([p, ((p[0] + q[0]) / 2 + 0.03, (p[1] + q[1]) / 2), q]), color=DARK, width=0.6, layer=6)


@figure(
    "m2-11-opening-plate",
    size=(5.35, 3.0),
    alt=(
        "A brown bird with long pointed wings and a long thin bill flies to the right over the sea at dusk, with a low sun behind it. A trail"
        " runs back from it over the water: small carbon dioxide molecules, each a full disc between two open ones, and drops of"
        " water. Below stands a bar for the mass of the bird, 367 grams, and 201 grams of it are coloured and marked as fat."
    ))
def plate(c):
    inch(c)
    W = 5.3
    sky = ["#DCE3EE", "#E6E6EC", "#F1E8E3", "#F8EADB"]
    for k, col in enumerate(sky):
        c.polygon([(0, 2.4 - 0.35 * k), (W, 2.4 - 0.35 * k), (W, 2.05 - 0.35 * k), (0, 2.05 - 0.35 * k)], fill=col, color=col, width=0.3, layer=BACK)
    t = np.linspace(0, np.pi, 40)
    c.polygon([(0.75 + 0.3 * np.cos(v), 1.0 + 0.3 * np.sin(v)) for v in t], fill="#F6C98F", color="#F6C98F", width=0.3, layer=BACK)
    c.polygon([(0, 1.0), (W, 1.0), (W, 0.42), (0, 0.42)], fill=tint("water", 0.62), color=None, layer=BACK)
    rs = np.random.RandomState(5)
    for k in range(26):
        a, b = rs.uniform(0.1, W - 0.5), rs.uniform(0.48, 0.95)
        w = 0.12 + 0.3 * (1.0 - b)
        c.path([(a + w * v, b + 0.018 * np.sin(np.pi * v)) for v in np.linspace(0, 1, 9)], color="white", width=0.9, layer=1)
    godwit(c, 3.35, 1.3, 0.76)
    for k in range(17):
        a = 2.32 - 0.14 * k + rs.uniform(-0.03, 0.03)
        b = 1.38 + 0.08 * np.sin(1.7 * k) + rs.uniform(-0.05, 0.05) + 0.012 * k
        if k % 2:
            dioxide(c, (a, b), 0.95, angle=rs.uniform(-50, 50))
        else:
            drop(c, (a, b), 0.85, fill="white")
    c.text((1.25, 1.95), "carbon dioxide and water")
    k = 3.4 / 367
    c.polygon([(0.95, 0.06), (0.95 + 201 * k, 0.06), (0.95 + 201 * k, 0.3), (0.95, 0.3)], fill="accent", color="accent", width=0.8)
    c.polygon([(0.95 + 201 * k, 0.06), (4.35, 0.06), (4.35, 0.3), (0.95 + 201 * k, 0.3)], fill="white", color="ink", width=0.8)
    c.text((0.95 + 100 * k, 0.18), "201 g of fat", color="white")
    c.text((0.95 + 284 * k, 0.18), "all the rest")
    c.text((0.88, 0.18), "the bird", pos="left")
    c.text((4.42, 0.18), "367 g", pos="right")
