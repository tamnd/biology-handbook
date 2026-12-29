"""L1, Chapter 10, fig:l1-10-coral-strip (section 5). One coral that changes its algae in a hot summer, in four steps."""

import numpy as np

from _l1_10 import BROWN, CODE, GUEST, SEA, coral, rect, tint, w, window  # noqa: F401
from bhb.figlib import figure

STEPS = [("before", 13, 2, BROWN, 0.50, 0.30), ("the heat", 0, 2, "white", 0.50, 0.85), ("after", 1, 9, tint("membrane", 0.70), 0.50, 0.45), ("a year later", 0, 15, BROWN, 0.56, 0.45)]
#         name, dots of type C, dots of type D, colour of the coral, its size, height in the thermometer
PANELS = 4


def dots(c, x, y, r, pale, dark):
    """Dots in rings inside the window, the dark ones spread between the pale ones."""
    q = [(x, y)] + [(x + 0.50 * r * np.cos(a), y + 0.50 * r * np.sin(a)) for a in np.arange(5) * 2 * np.pi / 5 + 0.3]
    q += [(x + 0.80 * r * np.cos(a), y + 0.80 * r * np.sin(a)) for a in np.arange(9) * 2 * np.pi / 9]
    order = [3, 10, 0, 7, 12, 5, 14, 1, 8, 2, 11, 6, 13, 4, 9]
    for k, j in enumerate(order[:pale + dark]):
        c.circle(q[j], 0.105 * r / 0.36 * 0.42, fill=GUEST if k < dark else tint("plastid", 0.60), color="ink", width=0.6, n=18)


@figure("l1-10-coral-strip", size=(w(1), 2.45), panels=PANELS, cols=PANELS, aspect="equal",
        alt="Four pictures of one coral with a round window into its flesh and a thermometer. a: many pale algae and two dark ones. b: the thermometer is high, the coral white, two dark algae are left. c: the window"
            " fills with dark algae. d: it is full of dark algae, and a dashed outline shows a larger coral.")
def strip(*panels):
    for c, (name, pale, dark, fill, s, temp) in zip(panels, STEPS, strict=True):
        c.view(0, 1.24, 0, 1.82)
        rect(c, 0.02, 0.90, 1.22, 1.80, fill=SEA, color="muted", width=0.6)
        c.path([(0.02, 0.97), (1.22, 0.97)], color="muted", width=0.8)
        if name == "a year later":
            coral(c, 0.50, 1.04, 0.64, fill=SEA, dash=True, edge=0.8)
            coral(c, 0.50, 1.04, 0.46, fill=fill, edge=0.6)
        else:
            coral(c, 0.50, 1.04, 0.46, fill=fill, edge=0.6)
        # thermometer
        rect(c, 1.055, 1.17, 1.115, 1.74, fill="white", color="ink", width=0.7)
        rect(c, 1.066, 1.12, 1.104, 1.17 + 0.55 * temp, fill="ink", color=None)
        c.circle((1.085, 1.11), 0.055, fill="ink", color="ink", width=0.7, n=20)
        c.segment((0.50, 1.15), (0.62, 0.80), color="ink", width=0.6)
        window(c, 0.62, 0.43, 0.38)
        dots(c, 0.62, 0.43, 0.38, pale, dark)
        c.caption = name
