"""F2, Chapter 5, fig:opening-plate. DNA held as a double helix (left), then heated and parted into two strands
(right), with a bracket marked heat between them. A key notes 2 or 3 hydrogen bonds per rung."""

import numpy as np

from _f2_05 import CODE, DNA, w  # noqa: F401
from bhb.figlib import bio, figure, tint
from bhb.figlib.mol import nucleic

SEQ = "CGCGAATTCGCG"
NM = bio.shape.NM                      # the kit draws in micrometres, so the page of this figure does too


@figure("f2-05-opening-plate", size=(w(1), 2.9), aspect="equal",
        alt="Two pictures side by side, joined by a bracket marked heat. On the left, a DNA double helix: two"
            " backbones that wind around each other, joined by many short rungs across the middle, like the steps of"
            " a twisted ladder. On the right, the same molecule after heating: the two strands have come apart and"
            " drift as separate threads, and the rungs are gone. A small key shows that each rung is a set of two or"
            " three hydrogen bonds.")
def opening_plate(c):
    # Left: the held double helix, drawn vertically.
    top = len(SEQ) * nucleic.screw("DNA")[1]
    axis = [(0.0, y) for y in np.linspace(0.0, top, 40)]
    nucleic.dna(c, form="helix", seq=SEQ, level=1, path=axis)
    c.text((0.0, -0.3 * NM), "held", pos="below", color="mutedtext", size="footnotesize")

    # The bracket marked heat.
    c.brace((0.0, top + 0.3 * NM), (3.6 * NM, top + 0.3 * NM), label=r"\text{heat}", color="accent")

    # Right: two parted strands, loose wavy threads drifting apart.
    t = np.linspace(0, 1, 60)
    for x0, sign in ((3.0, -1), (4.2, +1)):
        xs = (x0 + sign * 0.35 * np.sin(2 * np.pi * 2.2 * t) * t) * NM
        c.spline(list(zip(xs, top * t)), color=DNA, width=1.4)
    c.text((3.6 * NM, -0.3 * NM), "parted", pos="below", color="mutedtext", size="footnotesize")

    # Key: a rung is 2 or 3 hydrogen bonds.
    c.rounded_rect(5.4 * NM, 1.1 * NM, 8.7 * NM, 3.3 * NM, 0.12 * NM, color="muted", width=0.6, fill=tint("ink", 0.95))
    c.text((7.05 * NM, 2.95 * NM), "each rung:", pos="center", size="footnotesize", color="mutedtext")
    for i, (lab, n) in enumerate((("A\u2013T: 2 bonds", 2), ("G\u2013C: 3 bonds", 3))):
        y = 2.25 - i * 0.7
        for k in range(n):
            yy = (y + (k - (n - 1) / 2) * 0.14) * NM
            c.segment((5.65 * NM, yy), (6.25 * NM, yy), color="ink", width=0.9, dash="dotted")
        c.text((6.4 * NM, y * NM), lab, pos="right", size="footnotesize")
