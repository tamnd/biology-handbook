"""E1, Chapter 3, fig:e1-03-opening-plate. Tiktaalik roseae from above, a drawing after the descriptions of the fossils
(daeschler2006, shubin2006). Above the animal the features that it shares with animals with four limbs, below it those
that it shares with fishes. The end of the tail is dashed, because it is not drawn from a fossil.

Scale: the known animals are 1.25 to 2.75 metres long; the drawing takes one of about 2.2 metres, so 1 metre is 2.2 in.
"""

import numpy as np

from _e1_03 import RADIUS, ULNA, UPPER, WRIST, bone, pebble, w
from bhb.figlib import figure, tint

W, H = w(1), 3.5
Y = 1.78          # the midline of the animal


def half(x):
    """Half the width of the body at x, in inches."""
    xs = [0.10, 0.16, 0.30, 0.55, 0.85, 1.10, 1.22, 1.45, 1.9, 2.5, 3.1, 3.6, 4.1, 4.5]
    hs = [0.03, 0.10, 0.17, 0.25, 0.33, 0.35, 0.27, 0.36, 0.42, 0.40, 0.32, 0.22, 0.13, 0.08]
    return float(np.mean([np.interp(x + d, xs, hs) for d in np.linspace(-0.07, 0.07, 9)]))


def fin(c, x, y, s, k):
    """A fin at the side s (1 up, -1 down) of the body, size k, pointing outwards and back."""
    pts = [(0, 0), (0.02, 0.16), (0.10, 0.34), (0.20, 0.50), (0.36, 0.62), (0.52, 0.66), (0.60, 0.58), (0.56, 0.42),
           (0.44, 0.24), (0.32, 0.10), (0.28, 0)]
    q = [(x + k * a, y + s * k * b) for a, b in pts]
    c.spline(q, color="ink", width=1.0, closed=True, fill=tint("muted", 0.82))
    for a0, b0, a1, b1 in ((0.17, 0.36, 0.24, 0.50), (0.22, 0.35, 0.33, 0.57), (0.27, 0.34, 0.43, 0.61),
                           (0.31, 0.31, 0.52, 0.61), (0.34, 0.27, 0.55, 0.52), (0.34, 0.22, 0.51, 0.41)):
        c.segment((x + k * a0, y + s * k * b0), (x + k * a1, y + s * k * b1), color="muted", width=0.7)


@figure("e1-03-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of Tiktaalik seen from above, with its head to the left. The head is flat and three-cornered like that "
            "of a crocodile, with two eyes close together on top, and a narrow neck stands between the head and the "
            "shoulders. The body is covered with scales. Two front fins and two smaller hind fins stand out at the sides, "
            "each with a fan of fin rays. Labels above point to the eyes on top of a flat head, the neck, and the shoulder, "
            "elbow and wrist inside the fin, as in animals with four limbs. Labels below point to the fin rays and the "
            "scales, as in fishes. A bar shows one metre, and the end of the tail is dashed.")
def opening_plate(c):
    c.view(0, W, 0.05, 3.45)
    # fins first, the body over them
    for s in (1, -1):
        fin(c, 1.42, Y + s * 0.26, s, 1.0)
        fin(c, 3.02, Y + s * 0.24, s, 0.62)
    xs = np.linspace(0.10, 4.15, 60)
    top = [(x, Y + half(x)) for x in xs]
    bot = [(x, Y - half(x)) for x in reversed(xs)]
    c.polygon(top + bot, fill=tint("muted", 0.86), color=None, width=0)
    c.path(top, color="ink", width=1.2)
    c.path(list(reversed(bot)), color="ink", width=1.2)
    c.path([(0.10, Y + half(0.10)), (0.075, Y), (0.10, Y - half(0.10))], color="ink", width=1.2)
    tail = [(4.15, Y + half(4.15)), (4.6, Y + 0.08), (5.05, Y)]
    c.polygon(tail + [(a, 2 * Y - b) for a, b in reversed(tail)], fill=tint("muted", 0.94), color=None, width=0)
    c.path(tail, color="muted", width=0.9, dash="dashed")
    c.path([(a, 2 * Y - b) for a, b in tail], color="muted", width=0.9, dash="dashed")
    # scales: rows of small arcs behind the neck
    for i, x in enumerate(np.arange(1.50, 4.05, 0.125)):
        h = half(x) - 0.05
        n = max(int(2 * h / 0.10), 1)
        for j in range(n + 1):
            y = Y - h + (j + (0.5 if i % 2 else 0.0)) * 0.10
            if abs(y - Y) < h:
                c.arc((x, y), 0.045, 100, 260, color="muted", width=0.5)
    # the head: eyes on top, a line of the skull roof
    c.path([(1.16, Y - half(1.16) * 0.8), (1.13, Y), (1.16, Y + half(1.16) * 0.8)], color="muted", width=0.9)
    for s in (1, -1):
        c.circle((0.74, Y + s * 0.085), 0.058, color="ink", width=1.0, fill="white")
        c.circle((0.74, Y + s * 0.085), 0.026, color="ink", width=0.6, fill="ink")
        c.circle((0.24, Y + s * 0.06), 0.013, color="ink", width=0.5, fill="ink")
    # the bones inside the upper front fin
    fx, fy = 1.42, Y + 0.26
    bone(c, (fx + 0.11, fy + 0.02), (fx + 0.12, fy + 0.15), 0.035, 0.028, UPPER, end2=0.045)
    bone(c, (fx + 0.09, fy + 0.17), (fx + 0.115, fy + 0.29), 0.018, 0.014, RADIUS)
    bone(c, (fx + 0.155, fy + 0.17), (fx + 0.19, fy + 0.27), 0.018, 0.014, ULNA)
    for a, b in ((0.135, 0.325), (0.185, 0.315), (0.235, 0.29)):
        pebble(c, fx + a, fy + b, 0.020, 0.018)

    c.text((0.10, 3.33), r"\textbf{as in animals with four limbs}", pos="right")
    c.segment((0.72, Y + 0.15), (0.45, 2.62), color="ink", width=0.7)
    c.text((0.10, 2.86), "flat head,", pos="right")
    c.text((0.10, 2.70), "eyes on top", pos="right")
    c.segment((1.21, Y + 0.28), (1.21, 2.62), color="ink", width=0.7)
    c.text((1.21, 2.70), "neck", pos="center")
    c.segment((fx + 0.17, fy + 0.31), (2.35, 2.72), color="ink", width=0.7)
    c.text((2.38, 2.78), "shoulder, elbow and wrist", pos="right")

    c.text((0.10, 0.20), r"\textbf{as in fishes}", pos="right")
    c.segment((1.80, Y - 0.82), (1.62, 0.62), color="ink", width=0.7)
    c.text((1.62, 0.52), "fins with fin rays", pos="center")
    c.segment((2.62, Y - 0.25), (2.95, 0.62), color="ink", width=0.7)
    c.text((2.98, 0.52), "scales", pos="center")
    # the scale
    c.segment((2.95 - 0.35, 0.22), (2.95 - 0.35 + 2.2, 0.22), color="ink", width=1.4)
    for x in (2.60, 4.80):
        c.segment((x, 0.17), (x, 0.27), color="ink", width=1.0)
    c.text((5.0, 0.22), "1 m", pos="center")
