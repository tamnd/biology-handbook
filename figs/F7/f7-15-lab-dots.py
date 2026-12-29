"""F7, Chapter 15, fig:f7-15-lab-dots. Printed dots for three readers, a control and a sample without any line."""

import numpy as np
from _f7_15 import CODE, axes, card, head, inch, say  # noqa: F401
from bhb.figlib import figure

rng = np.random.default_rng(4)


def cloud(n, u, v, su, sv):
    return [(float(np.clip(a, 1, 99)), float(np.clip(b, 1, 99))) for a, b in zip(rng.normal(u, su, n), rng.normal(v, sv, n), strict=True)]


CONTROL = cloud(5, 13, 12, 6, 5) + cloud(40, 50, 29, 13, 8)
SAMPLE = cloud(10, 13, 13, 7, 6) + cloud(48, 48, 29, 13, 8) + cloud(32, 56, 60, 14, 14)
assert len(CONTROL) == 45 and len(SAMPLE) == 90


@figure(
    "f7-15-lab-dots",
    size=(5.33, 3.0),
    alt=(
        "Two plots of dots, green light against forward light, without any line. On the left the control with 45 dots, a few in the "
        "lower left corner and one cloud in the lower half. On the right the sample with 90 dots, a few in the corner, a cloud in "
        "the lower half and a loose cloud above it that runs into the first."
    ))
def lab(c):
    inch(c)
    for x, data, words in ((0.28, CONTROL, "control: no gene for GFP"), (2.98, SAMPLE, "sample")):
        a = axes(c, x, 0.36, 2.3, 2.3, (0, 100), (0, 100))
        c.points([a(*p) for p in data], r=1.9)
        head(c, x + 1.15, 2.8, words)
        say(c, x + 1.15, 0.2, "forward light")
        c.text((x - 0.14, 1.5), r"\rotatebox{90}{\strut green light}", box=(0.45, 2.2))
