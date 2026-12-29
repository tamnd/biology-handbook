"""E4, Chapter 1, fig:e4-01-opening-plate (index.md). The zircon 01JH36-69 from the Jack Hills. Our own outline, after
the photographs of the grain in Valley and others (2015), American Mineralogist 100, figure 8 (a) and (c): long 0.43 mm,
wide 0.23 mm, broken at the right end, with a core of straight bands and a narrow bright rim. The ages are the
206Pb/238U ages of table 2 of that paper; the places of the spots are read from figure 8 (c) and are approximate."""

import numpy as np

from _e4_01 import CODE, lead, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.3
K = 4.45 / 0.43                 # inches of the drawing for one millimetre
X0, Y0 = 0.42, 1.72             # the left tip of the grain, and its middle line

# the outline in millimetres from the left tip; the right end is a break
EDGE = [(0.0, 0.004), (0.004, 0.03), (0.022, 0.062), (0.052, 0.09), (0.088, 0.108), (0.135, 0.114), (0.2, 0.115), (0.27, 0.113), (0.335, 0.109), (0.382, 0.106)]
BREAK = [(0.389, 0.093), (0.381, 0.078), (0.398, 0.071), (0.413, 0.074), (0.42, 0.056), (0.412, 0.041), (0.424, 0.028), (0.43, 0.006), (0.417, -0.01), (0.423, -0.034), (0.409, -0.045), (0.399, -0.041), (0.392, -0.06), (0.401, -0.079), (0.385, -0.09), (0.388, -0.105)]
FOOT = [(0.34, -0.11), (0.27, -0.114), (0.2, -0.115), (0.13, -0.112), (0.085, -0.103), (0.045, -0.083), (0.018, -0.055), (0.004, -0.026)]


def at(p):
    p = np.atleast_2d(np.asarray(p, float))
    return np.stack([X0 + K * p[:, 0], Y0 + K * p[:, 1]], axis=1)


def hexagon(x0, x1, half, roof_l, roof_r, soft=0):
    """A band of growth: a crystal outline from x0 to x1, in millimetres. It may run past the break."""
    p = np.array([(x0, 0.0), (x0 + 0.35 * roof_l, 0.5 * half), (x0 + roof_l, half), (x1 - roof_r, half), (x1, 0.0),
                  (x1 - roof_r, -half), (x0 + roof_l, -half), (x0 + 0.35 * roof_l, -0.5 * half)])
    return sh.soften(sh.resample(p, 90, closed=True), soft) if soft else p


@figure("e4-01-opening-plate", size=(W, H), aspect="equal",
        alt="A long broken crystal with a blunt point on the left and a ragged end on the right, with thin bands around a core. Three ovals in and near the core are marked 4,412,"
            " 4,349 and 4,391, and one on the rim 3,436.")
def plate(c):
    c.view(0, W, 0, H)
    smooth = np.concatenate([sh.spline(np.array(FOOT[-1:] + EDGE, float), n=8), np.array(BREAK, float), sh.spline(np.array(FOOT, float), n=8)])
    grain = at(smooth)
    c.shapes([grain], color=None, width=0, fill="white", spline=False)
    # the bands, from the rim inwards; each is cut by the edge of the grain
    bands = [
        (0.012, 0.475, 0.103, 0.075, 0.09, 6, 0.5), (0.026, 0.465, 0.096, 0.072, 0.09, 5, 0.66), (0.043, 0.455, 0.09, 0.07, 0.09, 5, 0.58),
        (0.056, 0.448, 0.084, 0.068, 0.09, 4, 0.74), (0.078, 0.44, 0.078, 0.066, 0.085, 4, 0.64), (0.094, 0.432, 0.071, 0.062, 0.08, 3, 0.8),
        (0.118, 0.42, 0.064, 0.058, 0.075, 3, 0.7), (0.136, 0.408, 0.057, 0.052, 0.07, 2, 0.84),
    ]
    for x0, x1, half, rl, rr, soft, k in bands:
        c.shapes([at(hexagon(x0, x1, half, rl, rr, soft))], color=tint("water", 0.35), width=0.5, fill=tint("water", k), spline=False, clip=grain)
    # the core, right of the middle, with straight edges
    for x0, x1, half, r, k in ((0.158, 0.388, 0.049, 0.042, 0.62), (0.172, 0.374, 0.041, 0.036, 0.88), (0.186, 0.36, 0.033, 0.03, 0.72), (0.202, 0.344, 0.0245, 0.023, 0.92),
                               (0.222, 0.326, 0.015, 0.015, 0.8)):
        c.shapes([at(hexagon(x0, x1, half, r, r) + np.array([0.0, 0.008]))], color=tint("water", 0.25), width=0.5, fill=tint("water", k), spline=False, clip=grain)
    # two old cracks
    for line in ([(0.118, 0.115), (0.124, 0.08), (0.117, 0.05), (0.128, 0.02), (0.121, -0.01)], [(0.345, -0.11), (0.351, -0.085), (0.344, -0.066), (0.356, -0.04)]):
        c.path(at(line), color="ink", width=0.5)
    c.polygon(grain, fill=None, color="ink", width=1.1)
    # the spots of the beam, 0.02 mm wide
    spots = [((0.253, -0.004), "4,412", (0.217, -0.004), "left"), ((0.287, 0.012), "4,349", (0.323, 0.012), "right"),
             ((0.249, 0.052), "4,391", (0.213, 0.052), "left"), ((0.019, -0.0065), "3,436", (0.055, -0.0065), "right")]
    for p, t, q, side in spots:
        ring = sh.place(sh.blob(0.0118 * K, 0.0092 * K, rough=0, n=40), at(p)[0], 0.0, 1.0, False)
        c.polygon(ring, fill="white", color="accent", width=1.6)
        x, y = at(p)[0]
        d = 0.0118 * K + 0.03
        half = 0.42
        x0, x1 = (x - d - half, x - d) if side == "left" else (x + d, x + d + half)
        c.rounded_rect(x0, y - 0.095, x1, y + 0.095, 0.05, color=None, width=0, fill="white", opacity=0.9)
        say(c, (x0 + x1) / 2, y, t)
    # the scale
    x, y = X0 + 0.02, 0.24
    c.path([(x, y), (x + 0.1 * K, y)], color="ink", width=2.4)
    say(c, x + 0.05 * K, y - 0.13, "0.1 mm")
    say(c, W - 0.1, 0.3, "ages in millions of years", pos="left", color="mutedtext")
