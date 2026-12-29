"""M1, Chapter 5, fig:m1-05-opening-plate (index.md). A sperm whale and one molecule of the myoglobin of its muscles (entry 1MBN)."""

import numpy as np

from _m1_05 import atoms, chain, haem, inch, myo_turn, ribbon, w
from bhb.figlib import figure, tint
from bhb.figlib.tikz import MAIN

W, H = w(1), 3.55
S = 0.0390          # inches for 0.1 nm: 0.99 mm for 0.1 nm, about ten million times
SEA, SKIN, LIGHT = "water!45!ink", tint("ink", 0.36), tint("ink", 0.56)
X, Y, L = 0.38, 2.66, 4.50


def put(pts):
    """Points of the whale, whose length is 1, on the page."""
    return np.array([X, Y]) + L * np.asarray(pts, float)


@figure("m1-05-opening-plate", size=(W, H), aspect="equal",
        alt="A sperm whale swims in dark water, seen from the side, with its square head at the left and its tail at the right. A small mark sits on the muscle of "
            "its back. A line leads from the mark to a large white circle. In the circle lies one myoglobin molecule: eight red helices joined by short loops, "
            "wrapped round a flat dark plate with an iron atom in its middle.")
def plate(c):
    inch(c, W, H)
    assert abs(S * 25.4e-3 / 1e-10 / 1e7 - 1) < 0.02
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], fill=SEA, color=None)
    for k in range(5):          # light from above
        x = 0.7 + 1.05 * k
        c.polygon([(x, H), (x + 0.26, H), (x - 0.35, 2.15 - 0.1 * k), (x - 0.75, 2.15 - 0.1 * k)], fill="white", color=None, opacity=0.05)
    jaw = put([(0.045, -0.048), (0.10, -0.050), (0.20, -0.060), (0.27, -0.066), (0.265, -0.080), (0.19, -0.077), (0.10, -0.066), (0.045, -0.058)])
    c.spline(jaw, closed=True, fill=LIGHT, color="ink", width=0.6)
    fluke = put([(0.955, 0.028), (0.985, 0.075), (1.035, 0.112), (1.045, 0.100), (1.020, 0.045), (1.005, 0.018), (1.030, -0.010), (1.050, -0.040), (1.035, -0.046),
                 (0.990, -0.020), (0.955, 0.010)])
    c.spline(fluke, closed=True, fill=SKIN, color="ink", width=0.7)
    body = put([(0.0, 0.030), (0.004, 0.066), (0.022, 0.092), (0.08, 0.103), (0.18, 0.105), (0.28, 0.104), (0.40, 0.112), (0.52, 0.106), (0.60, 0.096), (0.635, 0.104),
                (0.66, 0.086), (0.70, 0.079), (0.72, 0.070), (0.75, 0.069), (0.77, 0.060), (0.80, 0.060), (0.83, 0.050), (0.90, 0.036), (0.97, 0.026), (0.985, 0.016),
                (0.97, 0.008), (0.90, 0.000), (0.80, -0.022), (0.70, -0.050), (0.60, -0.074), (0.48, -0.092), (0.36, -0.092), (0.28, -0.078), (0.20, -0.054),
                (0.12, -0.044), (0.05, -0.040), (0.012, -0.024), (0.002, 0.000)])
    c.spline(body, closed=True, fill=SKIN, color="ink", width=0.9)
    fin = put([(0.315, -0.050), (0.365, -0.046), (0.385, -0.080), (0.392, -0.118), (0.372, -0.126), (0.340, -0.104), (0.318, -0.076)])
    c.spline(fin, closed=True, fill=tint("ink", 0.28), color="ink", width=0.6, layer=MAIN)
    c.spline(put([(0.05, -0.043), (0.12, -0.047), (0.20, -0.056), (0.262, -0.069)]), color="ink", width=0.8, layer=MAIN)
    c.circle(put([(0.268, -0.040)])[0], 0.022, fill="ink", color="white", width=0.4, layer=MAIN)
    for a, b in ((0.44, 0.02), (0.50, -0.01), (0.56, 0.015), (0.62, -0.005), (0.68, 0.01), (0.47, -0.045), (0.55, -0.045)):
        c.spline(put([(a, b), (a + 0.03, b + 0.004), (a + 0.06, b)]), color=tint("ink", 0.12), width=0.5, layer=MAIN)
    mark = put([(0.52, 0.070)])[0]
    centre, r = np.array([3.72, 1.19]), 1.12
    # two lines from the mark to the circle
    d = centre - mark
    a = np.arctan2(d[1], d[0])
    b = np.arccos(r / np.hypot(*d))
    for m in (1, -1):
        c.path([mark, centre - r * np.array([np.cos(a + m * b), np.sin(a + m * b)])], color="white", width=0.8, layer=MAIN)
    c.circle(mark, 0.035, fill="white", color="ink", width=0.6, layer=MAIN)
    c.circle(centre, r, fill="white", color="ink", width=1.0, layer=MAIN)
    ribbon(c, [(chain("1MBN"), "accent", 0.36)], myo_turn(), centre + (0.0, 0.0), S, small=[haem("1MBN", half=0.42), (*atoms("1MBN", "HIS 93"), "ink", 0.28)], edge=0.35)
