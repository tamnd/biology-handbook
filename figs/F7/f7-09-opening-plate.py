"""F7, Chapter 9, fig:f7-09-opening-plate. One needle in the hay, and the same stack after thirty rounds."""

import numpy as np
from _f7_09 import CODE, HAY, NEW, heap, inch, needle, say  # noqa: F401
from bhb.figlib import BACK, figure


@figure(
    "f7-09-opening-plate",
    size=(5.25, 2.55),
    alt=(
        "On the left a haystack of thin yellow straws with one orange needle in it. An arrow with the words 30 rounds leads "
        "to the right, where the same haystack is buried under orange needles. Below, a row of numbers: 1, 2, 4, 8, 16, "
        "and at the end about a thousand million."
    ))
def opening(c):
    inch(c)
    a, h = 1.0, 1.45
    for x in (0, 2.95):
        c.segment((x - 1.06, 0), (x + 1.06, 0), color="muted", width=0.8)
        c.path([(x + a * u, 0.02 + (h + 0.05) * (1 - abs(u) ** 2.6) ** 0.8) for u in np.linspace(-1, 1, 80)], closed=True, fill="#F1E2B4", color=None, layer=BACK)
        for p, q, k in heap(x, 0, a, h, 560, 4):
            c.segment(p, q, color=HAY[k], width=1.1)
    needle(c, 0.24, 0.66, 0.46, 28, width=1.6)
    rng = np.random.default_rng(8)
    for p, q, _ in heap(2.95, 0, a * 1.02, h * 1.06, 330, 12, long=(0.24, 0.34)):
        m, d = (p + q) / 2, q - p
        needle(c, *m, float(np.hypot(*d)), float(np.degrees(np.arctan2(d[1], d[0]))) + (180 if rng.random() < 0.5 else 0), width=1.1)
    c.arrow((1.16, 0.62), (1.78, 0.62), width=1.6)
    say(c, 1.47, 0.8, "30 rounds")
    for x, n in zip((-0.6, -0.2, 0.2, 0.6, 1.02), ("1", "2", "4", "8", "16"), strict=True):
        c.text((x, -0.3), f"${n}$")
    for k in range(3):
        c.point((1.42 + 0.2 * k, -0.3), color="muted", r=1.2)
    say(c, 2.95, -0.3, "about a thousand million")
