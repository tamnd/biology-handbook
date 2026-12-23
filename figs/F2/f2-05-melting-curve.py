"""F2, Chapter 5, fig:melting-curve. Two melting curves: relative ultraviolet light absorbed against temperature.
Each is an S-shaped rise whose midpoint is the melting temperature. The curve richer in G and C melts later."""

import numpy as np

from _f2_05 import CODE, w  # noqa: F401
from bhb.figlib import figure

TM1, TM2 = 72.0, 84.0
WIDTH = 2.3
LO, HI = 1.0, 1.4


def curve(tm):
    def f(T):
        return LO + (HI - LO) / (1 + np.exp(-(T - tm) / WIDTH))
    return f


@figure("f2-05-melting-curve", size=(w(0.8), 2.6), aspect="auto",
        alt="A graph. The horizontal axis is temperature in degrees Celsius from 60 to 100. The vertical axis is the"
            " relative ultraviolet light absorbed, from 1.0 to about 1.4. Two S-shaped curves rise from a low flat"
            " part to a high flat part. The left curve, labelled lower in G and C, rises earlier near 72 degrees. The"
            " right curve, labelled higher in G and C, rises later near 84 degrees. A dotted line marks the midpoint"
            " of each rise as its melting temperature.")
def melting_curve(c):
    c.axes(60, 100, 1.0, 1.45, xlabel=r"\text{temperature}/{}^\circ\mathrm{C}",
           ylabel=r"\text{UV absorbed (relative)}")
    for tm, col, lab, up in ((TM1, "accent", "lower in G and C", True), (TM2, "ink", "higher in G and C", False)):
        f = curve(tm)
        c.function(f, 60, 100, n=160, color=col, width=1.4)
        mid = (LO + HI) / 2
        c.segment((60, mid), (tm, mid), color=col, width=0.6, dash="dotted")
        c.segment((tm, 1.0), (tm, mid), color=col, width=0.6, dash="dotted")
        c.text((tm, 0.99), f"{int(tm)}", pos="below", size="footnotesize", color=col)
        ly = 1.38 if up else 1.12
        c.text((tm + (-1 if up else 1), ly), lab, pos="left" if up else "right", size="footnotesize", color=col)
    c.text((80, 0.9), "melting temperature at the midpoint", pos="below", size="footnotesize", color="mutedtext")
