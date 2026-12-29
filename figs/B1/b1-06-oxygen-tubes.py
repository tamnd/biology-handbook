"""B1, Chapter 6, fig:b1-06-oxygen-tubes (section 5). Five microbes in five tubes of still broth: where does each of them grow?"""

import numpy as np

from _b1_06 import CODE, FAINT, SHADE, say, tube, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.3
Y0, Y1, R = 0.72, 3.0, 0.24
TOP = Y1 - 0.18
XS = [1.18 + 0.88 * k for k in range(5)]
WORDS = [("needs", "oxygen"), ("dies of", "oxygen"), ("with or", "without"), ("does not", "care"), ("needs", "a little")]


def density(k, d):
    """How likely a cell is at the depth d, from 0 at the surface to 1 at the bottom."""
    if k == 0:
        return 1.0 * (d < 0.07)
    if k == 1:
        return 0.55 * (d > 0.45) * min(1.0, (d - 0.45) / 0.15)
    if k == 2:
        return 1.0 if d < 0.08 else 0.30
    if k == 3:
        return 0.36
    return 0.9 * (0.13 < d < 0.22)


@figure("b1-06-oxygen-tubes", size=(W, H), aspect="equal",
        alt="Five test tubes side by side, open to the air at the top. Beside them a wedge shows the oxygen: much at the top, none at the bottom. Dots show where "
            "cells grow. Tube 1: only a dense layer at the top. Tube 2: only in the lower part. Tube 3: throughout, with a dense layer at the top. Tube 4: evenly "
            "throughout. Tube 5: a thin band a little below the top. Under the tubes stand the words: needs oxygen, dies of oxygen, grows with or without, does not "
            "care, needs a little.")
def tubes(c):
    c.view(0, W, 0, H)
    c.polygon([(0.12, TOP), (0.56, TOP), (0.13, TOP - 1.0)], fill=SHADE, color="accent", width=0.9)
    say(c, 0.34, TOP + 0.14, "oxygen")
    say(c, 0.34, Y0 + 0.55, "none")
    rng = np.random.default_rng(6)
    for k, x in enumerate(XS):
        tube(c, x, Y0, Y1, R, fill=FAINT)
        for y in np.arange(Y0 + 0.05, TOP - 0.02, 0.052):
            half = R - 0.045
            if y < Y0 + R:
                half = np.sqrt(max(0.0, R**2 - (Y0 + R - y) ** 2)) - 0.045
            if half <= 0.01:
                continue
            for u in np.arange(-half, half + 0.001, 0.052):
                if rng.random() < density(k, (TOP - y) / (TOP - Y0)):
                    c.circle((x + u + rng.uniform(-0.012, 0.012), y + rng.uniform(-0.012, 0.012)), 0.021, fill="ink", color=None)
        c.text((x, Y0 - 0.15), str(k + 1))
        for j, word in enumerate(WORDS[k]):
            say(c, x, Y0 - 0.37 - 0.18 * j, word)
