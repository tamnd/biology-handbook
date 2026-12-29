"""A2, Chapter 14, fig:a2-14-opening-plate (opening). A frog under a microscope with a glass needle at its kidney, and the view in the microscope.

Drawn from the description of the method in ref wearn1924 and ref jamison2014, not from a photograph."""

import numpy as np
from _a2_14 import BLOOD, FLUID, WALL, ball, box, lead, mix, oval, pipe, say, smooth, w

from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.30
BRASS, BRASSD, DARK = "#D9A93C", "#7A5A14", "#3A4250"
SKIN, SKINB, SKIND = "#8FA25A", "#E6E3BE", "#4C5A27"
WOOD, WOODD = "#C79A6B", "#7B5631"
GLASS = "#BFE3EE"


def brass(c, x0, y0, x1, y1, k=8, cross=True):
    """A round part of brass seen from the side: light in the middle, dark at the borders."""
    for i in range(k):
        t = abs((i + 0.5) / k - 0.36) * 1.5
        a, b = x0 + (x1 - x0) * i / k, x0 + (x1 - x0) * (i + 1) / k
        box(c, a, y0, b + (0.004 if i < k - 1 else 0), y1, mix("#F3D588", "#A97C1E", min(1, t)), None)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], color=BRASSD, width=0.9)


@figure("a2-14-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing in two parts. On the left a frog lies on its back on a small board under a brass microscope, and a thin glass tube on a stand points at its belly. "
            "On the right a round window shows what the eye sees through the microscope: a ball of looped blood vessels inside a thin round capsule, a coiled tube that leaves the capsule at the bottom, and the fine tip of the glass tube in the space between the ball and the capsule wall.")
def plate(c):
    c.view(0, W, 0, H)
    # the table
    box(c, 0.03, 0.14, 2.88, 0.30, WOOD, WOODD, 1.0)
    # the microscope: foot, pillar, arm
    c.polygon([(1.62, 0.30), (2.72, 0.30), (2.62, 0.42), (2.44, 0.46), (1.80, 0.42)], fill=DARK, color="ink", width=0.9)
    brass(c, 2.22, 0.46, 2.40, 2.12)
    # the board with the frog
    box(c, 0.46, 0.80, 2.34, 0.88, WOOD, WOODD, 1.0)
    box(c, 0.56, 0.30, 0.64, 0.80, WOOD, WOODD, 0.9)
    # the frog on its back, head to the left
    far = sh.tube(smooth([(1.66, 1.06), (1.86, 1.34), (1.98, 1.30), (2.02, 1.00), (2.20, 0.94)]), np.interp(np.linspace(0, 1, 57), [0, 0.3, 0.5, 0.8, 1], [0.17, 0.13, 0.08, 0.06, 0.04]))
    body = sh.spline([(0.66, 1.04), (0.80, 1.15), (1.02, 1.20), (1.28, 1.27), (1.50, 1.25), (1.70, 1.14), (1.74, 1.00), (1.62, 0.90), (1.30, 0.885), (1.00, 0.89), (0.80, 0.885), (0.68, 0.94), (0.66, 1.04)], 10)[:-1]
    c.polygon(far, fill=SKIN, color=SKIND, width=1.0)
    c.polygon(body, fill=SKIN, color=None)
    belly = np.vstack([smooth([(0.66, 1.04), (0.80, 1.15), (1.02, 1.20), (1.28, 1.27), (1.50, 1.25), (1.70, 1.14)], 10), smooth([(1.70, 1.12), (1.50, 1.09), (1.25, 1.08), (1.00, 1.05), (0.66, 1.03)], 10)])
    c.polygon(belly, fill=SKINB, color=None)
    c.path([*map(tuple, body), tuple(body[0])], color=SKIND, width=1.0)
    c.path(smooth([(0.67, 1.03), (0.78, 1.045), (0.88, 1.03)]), color=SKIND, width=0.8)
    c.circle((0.84, 0.955), 0.05, fill="#E9C04A", color=SKIND, width=0.8)
    c.circle((0.845, 0.955), 0.022, fill="ink", color=None)
    arm = sh.tube(smooth([(1.06, 1.08), (0.98, 1.26), (0.86, 1.30), (0.76, 1.26)]), np.linspace(0.10, 0.04, 43))
    c.polygon(arm, fill=SKIN, color=SKIND, width=0.9)
    for k in (-1, 0, 1):
        c.path([(0.77, 1.262), (0.70, 1.245 + 0.035 * k)], color=SKIND, width=1.3)
        c.path([(2.19, 0.94), (2.29, 0.925 + 0.035 * k)], color=SKIND, width=1.3)
    c.polygon(oval(1.42, 1.245, 0.085, 0.025, angle=0), fill=BLOOD, color=SKIND, width=0.7)
    # tube, lens and eyepiece over the belly
    x = 1.42
    box(c, x, 1.86, 2.40, 2.00, BRASS, BRASSD, 0.9)
    c.polygon([(x - 0.07, 1.36), (x + 0.07, 1.36), (x + 0.10, 1.52), (x - 0.10, 1.52)], fill=DARK, color="ink", width=0.8)
    brass(c, x - 0.12, 1.52, x + 0.12, 1.66)
    brass(c, x - 0.15, 1.66, x + 0.15, 2.72)
    brass(c, x - 0.18, 2.08, x + 0.18, 2.18)
    brass(c, x - 0.10, 2.72, x + 0.10, 2.90)
    box(c, x - 0.15, 2.90, x + 0.15, 2.97, DARK, "ink", 0.8)
    c.circle((2.31, 1.93), 0.10, fill=BRASS, color=BRASSD, width=1.0)
    c.circle((2.31, 1.93), 0.035, fill=BRASSD, color=None)
    # the stand with the glass needle
    box(c, 0.05, 0.30, 0.42, 0.38, DARK, "ink", 0.8)
    box(c, 0.19, 0.38, 0.25, 2.12, "#8A93A0", "ink", 0.8)
    a, b = np.array([0.10, 1.86]), np.array([1.38, 1.27])
    u = (b - a) / np.hypot(*(b - a))
    o = np.array([-u[1], u[0]])
    c.polygon([a + 0.035 * o, a + 0.75 * u + 0.035 * o, b, a + 0.75 * u - 0.035 * o, a - 0.035 * o], fill=GLASS, color="#1B5E77", width=0.9)
    box(c, 0.14, 1.74, 0.30, 1.86, DARK, "ink", 0.8)
    # the way of the light to the round window
    m, r = np.array([4.12, 1.66]), 1.10
    for v in (126, 180):
        q = m + r * np.array([np.cos(np.radians(v)), np.sin(np.radians(v))])
        c.path([(x + 0.17, 2.94), tuple(q)], color="muted", width=0.8, dash="dashed")
    # the view
    c.circle(tuple(m), r, fill="#F3DCCB", color=None)
    g = m + [0.02, 0.24]
    q = np.array([[0, -0.30], [0.0, -0.44], [-0.06, -0.55], [-0.20, -0.59], [-0.38, -0.55], [-0.52, -0.57], [-0.57, -0.69], [-0.48, -0.80], [-0.30, -0.81], [-0.08, -0.77], [0.10, -0.70],
                  [0.24, -0.58], [0.36, -0.47], [0.52, -0.42], [0.66, -0.47], [0.69, -0.60], [0.59, -0.69], [0.45, -0.73], [0.36, -0.83], [0.34, -1.04]])
    tube = smooth([m + v for v in q], 8)
    pipe(c, tube, 0.125, rim=1.2)
    c.spline([m + [-0.42, 0.99], m + [-0.22, 0.90], m + [-0.04, 0.72]], color="#4F0A12", width=7.4)
    c.spline([m + [0.60, 0.90], m + [0.32, 0.86], m + [0.08, 0.72]], color="#4F0A12", width=5.4)
    c.spline([m + [-0.42, 0.99], m + [-0.22, 0.90], m + [-0.04, 0.72]], color="#B8434A", width=5.8)
    c.spline([m + [0.60, 0.90], m + [0.32, 0.86], m + [0.08, 0.72]], color="#B8434A", width=3.8)
    c.circle(tuple(g), 0.56, fill=FLUID, color=WALL, width=2.0)
    ball(c, *g, 0.56, loops=9, thick=5.0, edge=1.6, cup=False)
    c.path([g + [0, -0.48], g + [0, -0.68]], color=FLUID, width=0.125 * 72 - 2.4)
    # the needle tip in the space inside the capsule
    tip, back = g + [-0.40, -0.31], m + [-1.02, -0.38]
    u = (tip - back) / np.hypot(*(tip - back))
    o = np.array([-u[1], u[0]])
    c.polygon([back + 0.085 * o, tip + 0.012 * o, tip - 0.012 * o, back - 0.085 * o], fill=GLASS, color="#1B5E77", width=1.0)
    c.circle(tuple(m), r, fill=None, color=DARK, width=4.5)
    # words
    say(c, float(m[0]), 2.98, "in the microscope")
    say(c, 0.50, 2.36, "needle")
    lead(c, (0.56, 2.24), (0.66, 1.63))
    say(c, 1.02, 0.60, "frog")
    lead(c, (1.02, 0.70), (1.10, 0.94))
