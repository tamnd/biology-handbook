"""L5, Chapter 11, fig:l5-11-dip-strip (01-a-white-tray.md). The steps from the dip to the return."""

import numpy as np

from _l5_11 import CODE, FAINT, GREY, LEAF, MUD, STEM, WATER, closed, dragonfly, mayfly, net, oval, plant, put, say, snail, tray, w  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:l5-11-dip-to-return


def bank(p, x0=0.42, top=0.74):
    """Water on the right, the bank on the left."""
    p.polygon([(x0, top), (1.0, top), (1.0, 0.04), (x0 + 0.16, 0.04)], fill=WATER, color=None)
    p.polygon([(0.0, top + 0.06), (x0 - 0.02, top + 0.06), (x0 + 0.05, top - 0.14), (x0 + 0.17, 0.04), (0.0, 0.04)], fill=MUD, color="ink", width=0.8)
    p.path([(x0 + 0.01, top), (1.0, top)], color="water", width=1.8)


@figure("l5-11-dip-strip", size=(w(1), 1.75), panels=4,
        alt="Four panels. Panel 1, fill: a white tray with shallow water stands in the shade of a tree. Panel 2, sweep: a net moves through water plants at the bank. Panel 3,"
            " watch: a clock with five minutes marked, above the tray with small animals in it. Panel 4, return: the tray is tipped at the edge of the water and the animals swim"
            " out.")
def dip_strip(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        p.view(0, 1, 0, 1.2)
    p1.polygon(oval(0.50, 0.14, 0.47, 0.09), fill=GREY, color=None)
    p1.polygon([(0.115, 0.16), (0.185, 0.16), (0.17, 0.86), (0.13, 0.86)], fill=MUD, color="ink", width=0.8)
    p1.polygon(closed((0.03, 0.78), (0.02, 0.98), (0.20, 1.14), (0.55, 1.17), (0.86, 1.09), (0.97, 0.90), (0.80, 0.76), (0.55, 0.80), (0.30, 0.73), n=8), fill=LEAF, color=STEM, width=1.0)
    tray(p1, 0.58, 0.17, 0.66, 0.13)
    p1.caption = "fill"
    bank(p2)
    for x, lean in ((0.70, -0.02), (0.90, 0.02)):
        plant(p2, x, 0.06, 0.70, lean, n=6, size=0.13, k=0.8)
    net(p2, 0.62, 0.42, 0.62, 0, True)
    p2.arrow((0.60, 0.12), (0.92, 0.12), color="accent", width=1.8)
    p2.caption = "sweep"
    p3.circle((0.50, 0.90), 0.235, fill="white", color="ink", width=1.6)
    t = np.radians(90 - np.linspace(0, 30, 12))
    p3.polygon(np.vstack([[(0.50, 0.90)], np.stack([0.50 + 0.21 * np.cos(t), 0.90 + 0.21 * np.sin(t)], axis=1)]), fill="accent", color=None)
    for i in range(12):
        a = np.pi * i / 6
        p3.path([(0.50 + 0.19 * np.cos(a), 0.90 + 0.19 * np.sin(a)), (0.50 + 0.225 * np.cos(a), 0.90 + 0.225 * np.sin(a))], color="ink", width=0.9)
    p3.path([(0.50, 0.90), (0.50, 1.09)], color="ink", width=1.4)
    p3.path([(0.50, 0.90), (0.595, 1.065)], color="ink", width=1.4)
    p3.rounded_rect(0.06, 0.06, 0.94, 0.58, 0.06, color="ink", width=1.2, fill="white")
    p3.rounded_rect(0.10, 0.10, 0.90, 0.54, 0.04, color="muted", width=0.6, fill=WATER)
    dragonfly(p3, put(0.29, 0.32, 0.36, 40), 0.7)
    mayfly(p3, put(0.57, 0.34, 0.33, -50), 0.6)
    snail(p3, put(0.77, 0.22, 0.20), 0.6)
    p3.caption = "watch"
    bank(p4)
    q = put(0.36, 0.90, 0.52, -28)
    top = np.array([(-0.5, 0.10), (0.5, 0.10), (0.42, 0.30), (-0.42, 0.30)])
    p4.polygon(q([(-0.5, 0.10), (0.5, 0.10), (0.45, -0.10), (-0.45, -0.10)]), fill="white", color="ink", width=1.1)
    p4.polygon(q(top), fill="white", color="ink", width=1.1)
    p4.polygon(q([(0.02, 0.13), (0.46, 0.13), (0.40, 0.27), (0.10, 0.27)]), fill=WATER, color="muted", width=0.6)
    dragonfly(p4, put(0.76, 0.52, 0.25, -115), 0.55)
    mayfly(p4, put(0.86, 0.30, 0.24, -140), 0.5)
    p4.spline([(0.63, 0.80), (0.70, 0.74), (0.72, 0.66)], color="water", width=2.4, cap="round")
    p4.caption = "return"
