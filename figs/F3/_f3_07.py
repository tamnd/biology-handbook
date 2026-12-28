"""Helpers of the figures of F3, Chapter 7, "The curved arrow"."""

import numpy as np
from _f3_kit import Mol, f, hill, push
from bhb.figlib import tint


def amine(c, at, left="H3C", b=0.42, proton=True, arrow=True):
    """An amine with its lone pair and a proton, and the curved arrow between them."""
    m = Mol(c, at, f"N 0,0; R:{left} N 195; H1:H N -78 >; H2:H N -35 /", b=b, width=1.2)
    q = m.lone("N", 65, color="accent")
    if proton:
        p = m["N"] + (0.85, 0.42)
        c.circle(p, 0.14, color="ink", width=1.0, fill=tint("accent", 0.85))
        c.label(p, f("H+"), pos="center")
        push(c, q + (0.03, 0.05), p + (-0.16, 0.05), bend=0.12)
    return m


def ammonium(c, at, left="H3C", b=0.42):
    """The amine with the new hydrogen, and the positive charge on the nitrogen."""
    m = Mol(c, at, f"N:N+ 0,0; R:{left} N 195; H1:H N -78 >; H2:H N -35 /; H3:H N 75", b=b, width=1.2, hi="H3 N-H3")
    return m


def two_peaks(c, wide, high, dip=0.45):
    """The energy of a mechanism of two steps; gives back the place of the dip."""
    hill(c, [0, 0.33 * wide, 0.55 * wide, 0.74 * wide, wide], [0.18 * high, high, dip * high, 0.78 * high, 0.05 * high])
    return np.array([0.55 * wide, dip * high])
