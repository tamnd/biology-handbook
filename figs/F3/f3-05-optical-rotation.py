"""F3, Chapter 5, fig:f3-05-optical-rotation. A polarimeter: light, polariser, a tube of one enantiomer, and the
plane turned by alpha."""

import math

import numpy as np
from _f3_kit import CODE, both, inch, lines, turned  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-05-optical-rotation",
    size=(5.29, 1.9),
    alt="A polarimeter drawn left to right along a beam. A light source, then a polariser that leaves the"
    " light vibrating in one vertical plane, shown as a vertical double arrow. Then a tube holding one"
    " enantiomer. After the tube the plane of vibration has turned, shown as a tilted double arrow next to"
    " a faint vertical reference line, with the turn angle marked alpha. A detector sits at the end.")
def optical_rotation(c):
    inch(c)
    c.segment((0.42, 0), (4.62, 0), color="energy", width=1.6)
    c.circle((0.25, 0), 0.17, fill=tint("energy", 0.5), color="ink", width=1.0)
    for x in (1.2,):
        c.path(
            [(x + 0.09 * math.cos(t), 0.34 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)],
            closed=True,
            color="ink",
            width=1.0,
            fill=tint("ink", 0.85),
        )
    c.arrow((1.62, -0.27), (1.62, 0.27), color="ink", width=1.2, both=True)
    c.rounded_rect(2.0, -0.17, 3.2, 0.17, 0.05, fill=tint("dna", 0.75), color="ink", width=1.0)
    c.segment((3.7, -0.3), (3.7, 0.34), color="muted", width=1.0, dash="dashed")
    a = math.radians(62)
    c.arrow(
        (3.7 - 0.31 * math.cos(a), -0.31 * math.sin(a)),
        (3.7 + 0.31 * math.cos(a), 0.31 * math.sin(a)),
        color="accent",
        width=1.5,
        both=True,
    )
    c.arc((3.7, 0), 0.36, 64, 90, color="accent", width=1.0)
    c.label((3.81, 0.38), r"\alpha", pos="above", color="accent")
    c.rounded_rect(4.62, -0.2, 5.0, 0.2, 0.05, fill=tint("ink", 0.8), color="ink", width=1.0)
    for x, words in (
        (0.25, "light"),
        (1.3, "polariser"),
        (2.6, "one enantiomer|in the tube"),
        (3.75, "the plane|has turned"),
        (4.81, "detector"),
    ):
        lines(c, (x, -0.42), words, pos="below", gap=0)
