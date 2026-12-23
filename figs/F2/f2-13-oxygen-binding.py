"""F2, Chapter 13, fig:oxygen-binding. A schematic S-shaped binding curve, with the tissue and lung bands marked."""

import math

from _f2_13 import CODE, w  # noqa: F401
from bhb.figlib import figure

P50 = 4.0        # the half-saturation pressure on the schematic axis
N = 2.8          # the Hill steepness


def frac(p):
    """A schematic Hill curve rising from empty to full."""
    return (p ** N) / (P50 ** N + p ** N)


@figure("f2-13-oxygen-binding", size=(w(0.85), 2.9), aspect="auto",
        alt="A schematic S-shaped curve. The horizontal axis is the partial pressure of oxygen, low on the left and"
            " high on the right. The vertical axis is the fraction of haemoglobin carrying oxygen, from empty to"
            " full. The curve rises steeply in the middle and flattens near full on the right. A shaded band on the"
            " left, at low partial pressure, is marked tissues, where the curve is low and haemoglobin gives oxygen"
            " up. A shaded band on the right, at high partial pressure, is marked lungs, where the curve is high and"
            " haemoglobin fills. An arrow between the two bands marks the oxygen handed over on each trip.")
def oxygen_binding(c):
    xmax = 14.0
    c.axes(0, xmax, 0, 1.08, xlabel=r"p_{\mathrm{O}_2}", ylabel=r"\text{fraction bound}",
           xticks=(), yticks=(0, 1), yticklabels=("empty", "full"))
    # the tissue and lung bands
    pt, pl = 2.6, 11.0
    c.region([(1.4, 0), (3.8, 0), (3.8, 1.08), (1.4, 1.08)], color="muted", k=0.5)
    c.region([(9.5, 0), (12.5, 0), (12.5, 1.08), (9.5, 1.08)], color="accent", k=0.4)
    c.function(frac, 0.1, xmax, n=200, color="accent", width=1.5)
    for p, lab, col in ((pt, "tissues", "mutedtext"), (pl, "lungs", "accent")):
        f = frac(p)
        c.segment((p, 0), (p, f), color="ink", width=0.5, dash="dotted")
        c.point((p, f), color="ink", r=1.9)
        c.text((p, 1.12), lab, pos="above", size="footnotesize", color=col)
    # the oxygen handed over
    c.arrow((pl - 0.2, frac(pl)), (pt + 0.2, frac(pt)), color="ink", width=0.9, dash="dashed")
    c.text((7.0, frac(7.0) + 0.14), "oxygen handed over", pos="above", size="footnotesize", color="ink")
