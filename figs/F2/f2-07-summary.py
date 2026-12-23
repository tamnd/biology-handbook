"""F2, Chapter 7, fig:summary. The chapter in one picture: the mole bridge, concentration, and dilution."""

import numpy as np

from _f2_07 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f2-07-summary", size=(w(0.95), 2.5), panels=3,
        alt="Three panels. The first, three small boxes joined by arrows, mass in grams, amount in moles and number"
            " of entities, with the molar mass M and the Avogadro constant as the two links. The second, a beaker"
            " with a few particles, above the line concentration equals amount over volume, c equals n over V. The"
            " third, a small beaker of close particles and a larger beaker of the same particles spread out, above"
            " the words dilution keeps the particles and adds volume.")
def summary(a, b, c):
    # panel 1: the bridge
    labels = ["mass\n(g)", "moles", "number"]
    for i, lab in enumerate(labels):
        x = i * 2.0
        a.rounded_rect(x, 0, x + 1.5, 0.9, 0.15, fill=tint("water", 0.5), color="ink", width=0.8)
        a.text((x + 0.75, 0.45), lab.replace("\n", " "), pos="center", size="footnotesize")
        if i:
            a.arrow(((i - 1) * 2.0 + 1.55, 0.45), (x - 0.05, 0.45), width=0.7)
    a.text((1.75, 1.35), "$\\times M$", pos="center", size="footnotesize")
    a.text((3.75, 1.35), "$\\times N_\\mathrm{A}$", pos="center", size="footnotesize")
    a.text((2.0, -0.75), "the mole bridge", pos="center", size="footnotesize")

    # panel 2: concentration n/V
    b.polygon([(0, 0), (2.0, 0), (2.0, 2.2), (0, 2.2)], fill=tint("water", 0.8), color="ink", width=0.9)
    rng = np.random.default_rng(2)
    for _ in range(7):
        p = (0.3 + rng.uniform() * 1.4, 0.3 + rng.uniform() * 1.6)
        b.circle(p, 0.12, fill=tint("signal", 0.3), color="ink", width=0.6)
    b.text((1.0, -0.65), "$c = n / V$", pos="center", size="footnotesize")

    # panel 3: dilution
    c.polygon([(0, 0), (1.1, 0), (1.1, 1.7), (0, 1.7)], fill=tint("water", 0.8), color="ink", width=0.9)
    rng = np.random.default_rng(5)
    small = [(0.2 + rng.uniform() * 0.7, 0.2 + rng.uniform() * 1.3) for _ in range(6)]
    for p in small:
        c.circle(p, 0.1, fill=tint("signal", 0.3), color="ink", width=0.6)
    c.arrow((1.3, 0.85), (2.0, 0.85), width=0.8)
    c.polygon([(2.2, 0), (4.0, 0), (4.0, 1.7), (2.2, 1.7)], fill=tint("water", 0.85), color="ink", width=0.9)
    rng = np.random.default_rng(5)
    for _ in range(6):
        p = (2.4 + rng.uniform() * 1.4, 0.2 + rng.uniform() * 1.3)
        c.circle(p, 0.1, fill=tint("signal", 0.3), color="ink", width=0.6)
    c.text((2.0, -0.65), "dilution: same particles, more volume", pos="center", size="footnotesize")
