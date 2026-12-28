"""A1, Chapter 7, fig:a1-07-mantle-edge (04). Left: a cut through the edge of a shell and its mantle. Right: a flat shell of the model with a ray through its axis."""

import math

import numpy as np

from _a1_07 import CODE, OUT, OUTER, PALE, SHELL, lead, say, smooth, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.65
A, B = 0.905, 0.4525


def flat(c, x, y, s, turns=3.4, w0=2.0, start=0.0, rays=True):
    """The flat coil of out/shells.csv (W 2, D 0.4): the outer line of the tube, s times as large as in the model."""
    t = np.linspace(-turns * 2 * math.pi, 0, 260)
    r = s * 2.0 ** (t / (2 * math.pi))
    c.polygon(np.vstack([np.stack([x + r[-77:] * np.cos(t[-77:]), y + r[-77:] * np.sin(t[-77:])], axis=1)]), fill=PALE, color=None)
    c.path(np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1), color="ink", width=1.4)
    c.segment((x + s / 2, y), (x + s, y), color="ink", width=1.4)


@figure("a1-07-mantle-edge", size=(W, H - 0.22), aspect="equal",
        alt="Left, a cut through the edge of a shell. The shell has three layers: a thin dark skin outside, a thick layer of upright prisms, and a layer of thin flat plates "
            "inside. The mantle lies under it and ends in a folded edge. New shell appears at the edge, and the inner layer becomes thicker over the whole mantle. Right, a flat "
            "coiled shell from the model with its axis as a dot. A straight line from the axis crosses the outer line of the shell at two marks, A at the outer turn and B one turn before.")
def edge(c):
    c.view(0, W, 0.18, H - 0.04)
    # the cut: the edge of the shell is at the right
    top = np.array([(0.10, 2.02), (0.9, 2.03), (1.7, 1.94), (2.30, 1.70), (2.52, 1.52)])
    p = sh.resample(sh.spline(top, 14), 80)
    n = sh.normals(p)
    n = n * np.sign(n[:, 1].mean())
    k = np.linspace(0, 1, 80)
    prism = 0.26 * np.clip((1 - k) * 3.2, 0.10, 1)
    pearl = 0.20 * np.clip((0.80 - k) * 2.2, 0.0, 1)
    lo1 = p - n * prism[:, None]
    lo2 = lo1 - n * pearl[:, None]
    c.polygon(np.vstack([p, lo1[::-1]]), fill="white", color="ink", width=0.7)
    for j in range(1, 79, 2):
        c.segment(p[j], lo1[j], color="ink", width=0.4)
    c.polygon(np.vstack([lo1, lo2[::-1]]), fill=PALE, color="ink", width=0.6)
    for f in (0.25, 0.5, 0.75):
        q = lo1 - n * pearl[:, None] * f
        c.path(q[:62], color="ink", width=0.35)
    c.path(p, color="ink", width=2.6)
    body = np.vstack([(lo2 - n * 0.045)[:79], [(2.62, 1.44), (2.67, 1.33), (2.56, 1.27), (2.49, 1.33), (2.46, 1.20), (2.33, 1.16), (2.25, 1.26), (2.05, 1.27), (1.5, 1.38), (0.8, 1.42), (0.10, 1.40)]])
    c.polygon(body, fill=OUTER, color="ink", width=0.8)
    q = lo2 - n * 0.045 - n * 0.09
    for j in range(2, 74, 3):
        a = lo2[j] - n[j] * 0.045
        c.segment(a, q[j], color="series1", width=0.6)
    c.path(q[:75], color="series1", width=0.6)
    say(c, 0.10, 2.50, "horny skin", pos="right")
    lead(c, (0.62, 2.40), p[16])
    say(c, 1.02, 2.50, "prisms", pos="right")
    lead(c, (1.28, 2.40), (p[34] + lo1[34]) / 2)
    say(c, 1.68, 2.50, "nacre", pos="right")
    lead(c, (1.90, 2.40), (lo1[46] + lo2[46]) / 2)
    say(c, 2.60, 2.02, "new shell")
    c.arrow((2.60, 1.92), (2.55, 1.60), width=1.2)
    say(c, 1.10, 1.10, "mantle")
    say(c, 1.35, 0.78, "the edge makes the shell longer,")
    say(c, 1.35, 0.60, "the whole mantle makes it thicker")
    # the shell to measure
    x, y, s = 4.02, 1.42, 1.02
    flat(c, x, y, s)
    c.path([(x, y), (x + 1.20, y)], color="ink", width=0.7, dash="dashed")
    c.circle((x, y), 0.032, fill="ink", color=None)
    for u, name in ((s, "A"), (s / 2, "B")):
        c.circle((x + u, y), 0.032, fill="white", color="ink", width=1.0)
        c.text((x + u + 0.09, y + 0.11), r"\textbf{" + name + "}")
    say(c, x, 0.30, "axis: the dot in the middle")
