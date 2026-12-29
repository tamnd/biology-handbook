"""E4, Chapter 10, fig:e4-10-prop-strip (02-a-fin-that-props.md). A fin with rays becomes a prop, in three panels, one for each step."""

import numpy as np

from _e4_10 import CODE, GREY, MANY, MUD, ONE, PALE, TWO, bone, curve, flat_head, frame, rod, w  # noqa: F401
from bhb.figlib import figure

PANELS = 3
W, H = w(1), 1.95


def scene(p, words, y, tilt, joints, tip, plant):
    """joints: shoulder, elbow, wrist and the end of the small bones, on the page. tip: the end of the rays."""
    p.view(0, 1.72, 0, 1.55)
    p.polygon([(0, 0), (1.72, 0), (1.72, 0.16), (0, 0.16)], fill=MUD, color=None)
    p.segment((0, 0.16), (1.72, 0.16), color="ink", width=0.8)
    here = frame(0, 0, 1)
    flat_head(p, frame(0.76, y, 1.0, tilt), width=0.9)
    a, b, d, e = (np.array(q, float) for q in joints)
    tip = np.array(tip, float)
    m = np.array([-(tip - d)[1], (tip - d)[0]])
    m = m / np.hypot(*m)
    up, down = (0.09, 0.015) if plant else (0.13, 0.13)
    blade = curve([d + 0.05 * m, (d + tip) / 2 + up * m * -1, tip, (d + tip) / 2 + down * m, d - 0.05 * m], n=8)
    if plant:
        blade = np.array([d + (0.04, 0.03), e + (0.0, 0.05), tip + (0.0, 0.012), tip + (0.0, -0.006), (d[0] + 0.05, 0.166)])
    p.polygon(blade, fill=PALE, color="ink", width=0.5)
    for k in np.linspace(-0.8, 0.8, 7):
        if plant:
            p.path([d + (0.0, 0.012 + 0.012 * k), tip + (0.05 * abs(k), 0.004 + 0.004 * k)], color=GREY, width=0.35)
        else:
            p.path([d + 0.05 * k * m, tip - 0.1 * abs(k) * (tip - d) + 0.09 * k * m], color=GREY, width=0.35)
    bone(p, here, rod(d, e, 0.07, 0.06), MANY, 0.6)
    bone(p, here, rod(b, d, 0.085, 0.075), TWO, 0.6)
    bone(p, here, rod(a, b, 0.12, 0.1), ONE, 0.7)
    p.circle(a, 0.032, fill="ink", color=None, n=24)
    p.caption = words


@figure("e4-10-prop-strip", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="Three panels, each with the head and chest of a flat-headed fish from the side over a line of ground, with the bones of one front fin drawn in it. Panel a: the fin hangs back,"
            " nearly straight, above the ground. Panel b: the shoulder and the elbow are bent, and the end of the fin lies flat on the ground. Panel c: the chest is lifted, an arrow points up"
            " below it, and the head is held higher.")
def strip(a, b, c):
    scene(a, "at rest", 0.72, 0, [(0.76, 0.7), (0.56, 0.58), (0.38, 0.5), (0.24, 0.45)], (0.04, 0.38), False)
    scene(b, "the end lies flat", 0.6, 0, [(0.76, 0.58), (0.92, 0.42), (0.7, 0.235), (0.55, 0.205)], (0.3, 0.172), True)
    scene(c, "the chest rises", 0.9, 9, [(0.76, 0.86), (0.9, 0.58), (0.72, 0.245), (0.56, 0.205)], (0.31, 0.172), True)
    c.arrow((0.42, 0.3), (0.42, 0.68), width=1.5, color="ink")
