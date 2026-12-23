"""F2, Chapter 5, fig:opening-plate. DNA held as a double helix (left), then heated and parted into two strands
(right), with a bracket marked heat between them. A key notes 2 or 3 hydrogen bonds per rung."""

import numpy as np

from _f2_05 import CODE, DNA, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.mol import nucleic


@figure("f2-05-opening-plate", size=(w(1), 2.6), aspect="auto",
        alt="Two pictures side by side, joined by a bracket marked heat. On the left a DNA double helix: two backbones"
            " winding around each other, joined by many short rungs. On the right the same molecule after heating: the"
            " two strands have come apart and drift as separate threads, and the rungs are gone. A key shows each rung"
            " is a set of two or three hydrogen bonds.")
def opening_plate(c):
    # Left: the held double helix, drawn vertically.
    axis = [(2.2, y) for y in np.linspace(0.4, 4.6, 40)]
    nucleic.dna(c, form="helix", seq="CGCGAATTCGCG", level=1, path=axis)
    c.text((2.2, -0.1), "held", pos="below", color="mutedtext", size="footnotesize")

    # The bracket marked heat.
    c.brace((3.3, 4.7), (6.9, 4.7), label=r"\text{heat}", color="accent")

    # Right: two parted strands, loose wavy threads drifting apart.
    t = np.linspace(0, 1, 60)
    for x0, sign in ((5.6, -1), (6.8, +1)):
        xs = x0 + sign * 0.35 * np.sin(2 * np.pi * 2.2 * t) * t
        ys = 0.4 + 4.2 * t
        c.spline(list(zip(xs, ys)), color=DNA, width=1.4)
    c.text((6.2, -0.1), "parted", pos="below", color="mutedtext", size="footnotesize")

    # Key: a rung is 2 or 3 hydrogen bonds.
    c.rounded_rect(8.4, 2.1, 11.6, 4.25, 0.12, color="muted", width=0.6, fill=tint("ink", 0.95))
    c.text((9.9, 3.9), "each rung:", pos="center", size="footnotesize", color="mutedtext")
    for i, (lab, n) in enumerate((("A\u2013T: 2 bonds", 2), ("G\u2013C: 3 bonds", 3))):
        y = 3.2 - i * 0.7
        for k in range(n):
            yy = y + (k - (n - 1) / 2) * 0.14
            c.segment((8.7, yy), (9.3, yy), color="ink", width=0.9, dash="dotted")
        c.text((9.5, y), lab, pos="right", size="footnotesize")
