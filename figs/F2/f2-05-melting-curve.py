"""F2, Chapter 5, fig:melting-curve. Two melting curves: relative ultraviolet light absorbed against temperature.
Each is an S-shaped rise whose midpoint is the melting temperature. The curve richer in G and C melts later."""

from _f2_05 import CODE, w
from _f2_kit import lines
from bhb.figlib import figure

import numpy as np

TM1, TM2 = 72.0, 84.0
WIDTH = 2.3


def X(T):
    """Inches along the axis, from 60 to 100 degrees Celsius."""
    return (T - 60) * 0.0875


def Y(a):
    """Inches up the axis, from 1.0 to 1.4 times the light absorbed by the closed helix."""
    return 0.1 + (a - 1.0) * 3.6


@figure("f2-05-melting-curve", size=(w(0.8), 2.6),
        alt="A graph. The horizontal axis is temperature in degrees Celsius from 60 to 100. The vertical axis is the"
            " relative ultraviolet light absorbed, from 1.0 to about 1.4. Two S-shaped curves rise from a low flat"
            " part to a high flat part. The left curve, labelled lower in G and C, rises earlier near 72 degrees. The"
            " right curve, labelled higher in G and C, rises later near 84 degrees. A dotted line marks the midpoint"
            " of each rise as its melting temperature.")
def melting_curve(c):
    c.arrow((0, 0), (3.65, 0), width=1.0)
    c.arrow((0, 0), (0, 1.85), width=1.0)
    c.text((-0.35, 1.86), "UV absorbed (relative)", pos="above right", gap=1)
    for a in (1.0, 1.2, 1.4):
        c.tick((0, Y(a)), (1, 0))
        c.text((-0.03, Y(a)), f"{a:.1f}", pos="left")
    for T in (60, 80, 100):
        c.tick((X(T), 0), (0, 1))
        c.text((X(T), -0.03), str(T), pos="below", gap=1.5)
    for tm, col in ((TM1, "accent"), (TM2, "ink")):
        c.curve([(X(T), Y(1.0 + 0.4 / (1 + np.exp(-(T - tm) / WIDTH)))) for T in np.linspace(60, 100, 160)],
                color=col, width=1.5)
        c.segment((X(tm), 0), (X(tm), Y(1.2)), color=col, width=0.9, dash="dotted")
        c.point((X(tm), Y(1.2)), color=col)
        c.text((X(tm), -0.03), str(int(tm)), pos="below", color=col, gap=1.5)
    lines(c, (X(70.2), Y(1.3)), r"lower in\\G and C", pos="left", color="accent")
    lines(c, (X(86), Y(1.12)), r"higher in\\G and C", pos="right")
    c.text((X(78), -0.2), "melting temperatures", pos="below", gap=1.5)
    c.label((X(80), -0.38), r"\text{temperature}/{}^\circ\mathrm{C}", pos="below", gap=1.5)
