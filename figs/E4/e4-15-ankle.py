"""E4, Chapter 15, fig:e4-15-ankle (03-whales-that-walked.md). The ankle bone (astragalus) of a cat, a pronghorn and the early whale
Artiocetus, from the front, with the sizes made equal. The pronghorn and Artiocetus are redrawn in outline after Figure 10 of Gingerich
(2012); the cat is our own simple shape. The pulleys have the accent."""

import numpy as np

from _e4_15 import BONE, curve, put, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.75
ROLL = tint("accent", 0.55)
S = 1.42


def pulley(c, q, left, right, top, low, dip, up=1, width=0.9):
    """A pulley between x = left and right: two ridges with a groove between them. up = -1 turns it to the lower end."""
    mid, wide = (left + right) / 2, right - left
    f = lambda pts: [(u, v if up > 0 else top + low - v) for u, v in pts]  # noqa: E731
    edge = curve([(left, low + 0.10), (left - 0.015, top - 0.13), (left + 0.10 * wide, top - 0.015), (left + 0.26 * wide, top), (mid - 0.02, top - dip), (right - 0.28 * wide, top - 0.005), (right - 0.10 * wide, top - 0.025),
                  (right + 0.01, top - 0.14), (right, low + 0.10)], 8)
    under = curve([(right, low + 0.10), (right - 0.16 * wide, low + 0.02), (mid, low + 0.09), (left + 0.16 * wide, low), (left, low + 0.10)], 8)
    c.polygon(q(f(np.vstack([edge, under]))), fill=ROLL, color="ink", width=width)
    for k, h in ((-0.34, 0.012), (-0.2, 0.02), (0.0, dip), (0.2, 0.025), (0.34, 0.02)):
        u = mid + k * wide
        c.spline(q(f([(u, top - h - 0.02), (u + 0.012, (top + low) / 2 + 0.03), (u, low + 0.10)])), color="ink" if k == 0 else tint("accent", 0.1), width=0.8 if k == 0 else 0.45)


@figure("e4-15-ankle", size=(W, H), aspect="equal",
        alt="Three ankle bones side by side from the front. Left, a cat: a grooved pulley at the top and a round knob at the bottom. Middle, a pronghorn: a grooved pulley at both ends. Right,"
            " Artiocetus, an early whale: a pulley at both ends, in a wider bone made of two halves with a thin line where they fit. The pulleys have one strong colour.")
def ankle(c):
    c.view(0, W, 0, H)
    y = 1.72
    # the cat
    q = lambda pts: put(pts, 0.86, y, S)  # noqa: E731
    c.polygon(q(curve([(-0.29, 0.20), (-0.28, 0.05), (-0.26, -0.10), (-0.27, -0.22), (-0.10, -0.30), (0.02, -0.20), (0.10, -0.06), (0.27, 0.02), (0.30, 0.20), (0.0, 0.35)], 8, closed=True)), fill=BONE, color="ink", width=0.9)
    c.polygon(q(curve([(-0.33, -0.31), (-0.30, -0.18), (-0.15, -0.14), (0.01, -0.20), (0.06, -0.33), (0.01, -0.46), (-0.14, -0.52), (-0.28, -0.45)], 8, closed=True)), fill=tint("muted", 0.70), color="ink", width=0.9)
    c.spline(q([(-0.24, -0.27), (-0.19, -0.21), (-0.11, -0.20)]), color="white", width=2.0, cap="round")
    pulley(c, q, -0.33, 0.33, 0.52, 0.08, 0.13)
    # the pronghorn
    q = lambda pts: put(pts, 2.64, y, S)  # noqa: E731
    c.polygon(q(curve([(-0.28, 0.24), (-0.265, 0.02), (-0.28, -0.24), (0.0, -0.32), (0.28, -0.24), (0.255, 0.0), (0.28, 0.24), (0.0, 0.32)], 8, closed=True)), fill=BONE, color="ink", width=0.9)
    c.spline(q([(-0.13, 0.02), (0.0, -0.045), (0.13, 0.0)]), color="muted", width=0.7)
    pulley(c, q, -0.32, 0.32, 0.52, 0.10, 0.14)
    pulley(c, q, -0.32, 0.32, -0.14, -0.50, 0.075, up=-1)
    # Artiocetus: wider, found in two halves
    q = lambda pts: put(pts, 4.42, y, S)  # noqa: E731
    c.polygon(q(curve([(-0.35, 0.24), (-0.33, 0.02), (-0.34, -0.24), (0.0, -0.32), (0.35, -0.24), (0.32, 0.0), (0.35, 0.24), (0.0, 0.32)], 8, closed=True)), fill=BONE, color="ink", width=0.9)
    pulley(c, q, -0.40, 0.40, 0.50, 0.10, 0.12)
    pulley(c, q, -0.38, 0.39, -0.14, -0.48, 0.06, up=-1)
    c.path(q([(0.13, 0.485), (0.10, 0.33), (0.14, 0.17), (0.08, 0.02), (0.11, -0.12), (0.06, -0.27), (0.09, -0.455)]), color="white", width=2.2)
    c.path(q([(0.13, 0.485), (0.10, 0.33), (0.14, 0.17), (0.08, 0.02), (0.11, -0.12), (0.06, -0.27), (0.09, -0.455)]), color="ink", width=0.7)
    for x, name, words in ((0.86, "cat", "one pulley"), (2.64, "pronghorn", "two pulleys"), (4.42, "early whale", "two pulleys")):
        say(c, x, 0.68, name)
        say(c, x, 0.48, words, color="mutedtext")
    say(c, 4.42, 0.28, r"\textit{Artiocetus}", color="mutedtext")
    say(c, 1.62, 1.12, ["round", "knob"])
    c.path([(1.38, 1.10), (0.98, 1.20)], color="ink", width=0.6)
