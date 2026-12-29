"""F7, Chapter 8, fig:f7-08-opening-plate. Five cups of blue water from the side and from above."""

import numpy as np
from _f7_08 import CODE, GLASS, PAPER, cup, inch, say, water  # noqa: F401
from bhb.figlib import BACK, figure

STEP = 0.17  # the absorbance of one drop for red light, from side to side


def eye(c, x, y, down=False):
    """A small eye that looks to the right, or downward."""
    t = np.linspace(-1, 1, 20)
    lid = np.stack([0.15 * t, 0.075 * (1 - t**2)], axis=1)
    pts = np.vstack([lid, lid[::-1] * (1, -1)])
    if down:
        pts = pts[:, ::-1] * (1, 1)
    c.polygon(pts + (x, y), fill="white", color="ink", width=0.9)
    c.circle((x, y), 0.045, fill="ink", color="ink", width=0.4)


@figure(
    "f7-08-opening-plate",
    size=(5.29, 3.0),
    alt=(
        "Two rows of five cups on white paper. Upper row, from the side: the water goes from clear on the left to "
        "blue on the right. Lower row, the same cups from above, as five discs. Each disc is darker than the cup "
        "over it. Under the discs stand the numbers of drops, 0 to 4."
    ))
def opening_plate(c):
    inch(c)
    c.rounded_rect(0.62, -0.2, 5.25, 2.72, 0.04, fill=PAPER, color="light", width=0.6, layer=BACK)
    for k in range(5):
        x = 1.15 + 0.89 * k
        c.polygon([(x - 0.33, 1.62), (x + 0.33, 1.62), (x + 0.42, 1.52), (x - 0.2, 1.52)], fill="#E2DCCD", color="#E2DCCD", width=0.2)
        cup(c, x, 1.6, STEP * k, wide=0.72, high=0.95)
        c.circle((x + 0.03, 0.61), 0.39, fill="#E2DCCD", color="#E2DCCD", width=0.2)
        c.circle((x, 0.65), 0.38, fill="white", color=GLASS, width=1.0)
        c.circle((x, 0.65), 0.33, fill=water(1.9 * STEP * k), color=GLASS, width=0.5)
        say(c, x, 0.05, str(k))
    eye(c, 0.3, 2.05)
    c.arrow((0.48, 2.05), (0.72, 2.05), color="muted", width=1.0)
    eye(c, 0.3, 0.72, down=False)
    c.arrow((0.3, 0.6), (0.3, 0.36), color="muted", width=1.0)
    say(c, 0.3, 2.3, "side")
    say(c, 0.3, 0.97, "above")
    say(c, 0.3, 0.05, "drops")
