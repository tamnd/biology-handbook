"""M2, Chapter 13, fig:m2-13-toad-and-frog. The share of ammonia in the waste of two amphibians that grow up."""

import numpy as np
from _m2_13 import inch, lines
from bhb.figlib import bio, figure
from bhb.figlib.bio import shape as sh

TOAD = ((0, 80), (1, 85), (2, 65), (3, 50), (4, 36), (5, 20), (6, 15))
FROG = ((0, 85), (1, 83), (3, 81), (5, 77), (6, 81))
STAGES = ("hind legs|form", "hind legs|work", "front legs|hidden", "front legs|out", "tail|shrinks", "tail|gone", "grown")
DX, UP = 0.62, 2.1 / 100


def at(k, v):
    return 0.3 + DX * k, v * UP


def tadpole(c, p, s=1.0):
    body = sh.spline([(0.0, 0.0), (0.05, 0.10), (0.18, 0.14), (0.32, 0.10), (0.42, 0.03), (0.42, -0.03), (0.32, -0.10), (0.16, -0.12), (0.04, -0.09)][::-1], 8, True)
    tail = sh.spline([(0.34, 0.06), (0.52, 0.13), (0.74, 0.09), (0.96, 0.0), (0.74, -0.09), (0.52, -0.12), (0.34, -0.06)][::-1], 8, True)
    for q, f in ((tail, "#A39A86"), (body, "#5C5446")):
        c.path(sh.place(q, p, 0, s), closed=True, fill=f, color="#3B352B", width=0.8, layer=4)
    c.circle(np.array(p) + s * np.array([0.10, 0.05]), 0.018, n=12, fill="white", color="ink", width=0.6, layer=6)


def toad(c, p, s=1.0):
    """A toad that sits, from the side; it looks to the left."""
    body = sh.spline([(0.0, 0.30), (0.02, 0.38), (0.10, 0.44), (0.17, 0.50), (0.24, 0.46), (0.42, 0.42), (0.60, 0.28), (0.70, 0.12), (0.66, 0.02),
                      (0.40, 0.02), (0.22, 0.10), (0.10, 0.22)][::-1], 8, True)
    thigh = sh.spline([(0.40, 0.03), (0.38, 0.16), (0.48, 0.25), (0.62, 0.20), (0.72, 0.06), (0.66, 0.0)][::-1], 8, True)
    foot = sh.tube(sh.spline([(0.66, 0.02), (0.48, 0.01), (0.34, 0.0)], 8), 0.05)
    arm = sh.tube(sh.spline([(0.24, 0.20), (0.26, 0.09), (0.18, 0.0), (0.10, 0.0)], 8), 0.06)
    for q, f in ((body, "#8D7B5B"), (thigh, "#7A694B"), (foot, "#7A694B"), (arm, "#7A694B")):
        c.path(sh.place(q, p, 0, s), closed=True, fill=f, color="#4A3F2B", width=0.8, layer=4)
    for a, b in ((0.34, 0.36), (0.44, 0.30), (0.52, 0.29), (0.38, 0.27)):
        c.circle(np.array(p) + s * np.array([a, b]), 0.016 * s, n=10, fill="#5F5138", color="#5F5138", width=0.2, layer=5)
    c.circle(np.array(p) + s * np.array([0.13, 0.42]), 0.032 * s, n=16, fill="#D8A93A", color="ink", width=0.7, layer=6)


@figure(
    "m2-13-toad-and-frog",
    size=(5.35, 3.4),
    alt=(
        "Share of ammonia against the stage of growth. The common toad, full points: 80, 85, 65, 50, 36, 20 and 15"
        " percent when grown. The clawed frog, open points: 85, 83, 81, 77 and 81 when grown. At the start a tadpole, at"
        " the end a toad and a frog."
    ))
def grow(c):
    inch(c)
    right = 0.3 + 6 * DX + 0.14
    for v in range(0, 101, 25):
        c.segment((0, v * UP), (right, v * UP), color="light" if v else "ink", width=0.6 if v else 1.0, layer=0)
        c.label((-0.07, v * UP), f"{v}", pos="left", gap=0)
    c.text((-0.34, 2.36), "ammonia, percent", pos="right", gap=0)
    for k, w in enumerate(STAGES):
        c.segment((at(k, 0)[0], 0), (at(k, 0)[0], -0.05), width=0.8)
        lines(c, (at(k, 0)[0], -0.24 if "|" in w else -0.17), w)
    c.path([at(*p) for p in FROG], color="ink", width=1.2, dash="densely dashed")
    c.path([at(*p) for p in TOAD], color="series4", width=1.8)
    for p in FROG:
        c.circle(at(*p), 0.055, n=28, fill="white", color="ink", width=1.2, layer=7)
    for p in TOAD:
        c.circle(at(*p), 0.055, n=28, fill="series4", color="series4", width=1.0, layer=6)
    lines(c, (0.86, 0.80), "common toad,|goes on land", pos="right", align="left", color="series4")
    lines(c, (1.62, 1.95), "clawed frog, stays in the water", pos="right", align="left")
    tadpole(c, (0.30, 1.32), 0.62)
    toad(c, (4.22, 0.14), 0.75)
    bio.frog(c, at=(4.52, 1.50), long=0.42)
