"""C1, Chapter 12, fig:fight-or-flight. One signal, many organs. The brain sends an order to the adrenal gland on top
of a kidney; the gland pours the signal molecule into the blood, which carries it to many organs at once, and each
answers in its own way. A clock reads about one second. The body is our own schematic drawing, not to scale.

Numbers: about one second, from ev:heart-rate-timing."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import bio, figure, tint
from bhb.figlib.bio import shape
from bhb.figlib import bio
from bhb.figlib import tint
from _c1_12 import ENERGY, SIGNAL, clock, lead


CODE = "C1"

# Each organ: its spot name on the body, the label of its answer, and the y to anchor the label on the right.
ANSWERS = (
    ("lung", "lungs: airways widen", 7.8),
    ("heart", "heart: beats faster", 6.7),
    ("liver", "liver: releases sugar", 5.6),
    ("large intestine", "gut: slows, loses blood", 4.3),
)


@figure("c1-12-fight-or-flight", size=(4.77, 3.4),
        alt="A schematic person seen from the front. An arrow runs from the brain down to a small adrenal gland on top "
            "of a kidney. From the gland, rust-red signal molecules spread through the blood to five labelled organs: "
            "lungs whose airways widen, a heart that beats faster, a liver that releases sugar, a gut that slows and "
            "loses blood, and leg muscles that gain blood. A clock beside the body reads about one second.")
def fight_or_flight(c):
    inches(c, 4.77, 3.4)
    mid = 2.3
    at = lambda p: (mid + float(p[0]), 0.02 + float(p[1]))
    body = bio.person(c, at=(mid, 0.02), level=3, long=3.2)
    s = 0.032
    # The gland is a small cap on the top of the kidney at the right side of the picture.
    gland = at((5.75 * s, 64.4 * s))
    cap = np.array([(-0.075, -0.02), (0.0, 0.055), (0.075, -0.01), (0.03, -0.035), (-0.03, -0.035)])
    c.polygon(cap + gland, fill=ENERGY, color="ink", width=0.7)
    c.path(shape.spline(np.array([at((0.6 * s, 92 * s)), at((0.9 * s, 84 * s)), at((8.0 * s, 76 * s)), (gland[0] + 0.06, gland[1] + 0.07)])),
           color="ink", width=1.0, dash="dashed", arrow="->")
    rs = shape.rng("adrenaline")
    for p in ((5.0, 78), (-4.4, 73.5), (1.6, 72), (-3.6, 66), (-1.6, 54), (3.2, 53.5), (6.6, 69.5), (0.4, 62.6), (-0.2, 70.4), (0, 60), (3.8, 36), (3.6, 42), (-3.8, 37), (-3.6, 43), (2.0, 47.5), (-2.0, 47.5)):
        c.circle(at((p[0] * s, p[1] * s)), 0.03, fill=tint(SIGNAL, 0.1), color="white", width=0.4)
    for y, words, q in ((2.62, r"lungs:\\airways widen", (-5.8, 77)), (2.02, r"liver:\\releases sugar", (-6.6, 65.5)), (1.2, r"leg muscles:\\gain blood", (-5.0, 38))):
        lead(c, (1.3, y), at((q[0] * s, q[1] * s)))
        lines(c, (1.27, y), words, pos="left", align="right", gap=0)
    lead(c, (3.24, 2.5), at((2.6 * s, 73 * s)))
    lines(c, (3.27, 2.5), r"heart:\\beats faster", pos="right", align="left", gap=0)
    lead(c, (3.24, 2.08), (gland[0] + 0.07, gland[1]))
    c.text((3.27, 2.08), "adrenal gland", pos="right", color=ENERGY, gap=0)
    lead(c, (3.24, 1.62), at((6.0 * s, 54 * s)))
    lines(c, (3.27, 1.62), r"gut: slows,\\loses blood", pos="right", align="left", gap=0)
    clock(c, (3.55, 3.02), 0.22)
    c.text((3.84, 3.02), "about 1 s", pos="right", gap=0)
