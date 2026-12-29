"""F7, Chapter 6, fig:f7-06-opening-plate. Three colours leave a glass column one by one, computed from bell curves."""

import numpy as np
from _f7_06 import BLUE, CODE, GREEN, RED, WET, band, bed, bell, inch, say, tube  # noqa: F401
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 3.5
DYES = ((BLUE, 8.0, 0.25), (GREEN, 11.1, 0.32), (RED, 13.3, 0.38))  # the volume (mL) at which each leaves, and its spread
NOW = 9.0
FIRST = 6  # the first glass holds the volume from 6 mL to 7 mL


def glass(c, x, y, k, full=True, w=0.115, h=0.42):
    """One small glass, with the colour of the volume from k to k + 1 mL."""
    if full:
        v = np.linspace(k, k + 1, 41)
        load = [(float(np.mean(bell(v, m, s))) * s * 3.4, col) for col, m, s in DYES]
        q, col = max(load)
        q = min(1, q)
        c.polygon([(x - w + 0.012, y), (x + w - 0.012, y), (x + w - 0.012, y + 0.72 * h), (x - w + 0.012, y + 0.72 * h)], fill=tint(col, 1 - 0.85 * q) if q > 0.04 else WET, color=None, layer=BACK)
    c.path([(x - w, y + h), (x - w, y), (x + w, y), (x + w, y + h)], width=1.0)


@figure(
    "f7-06-opening-plate",
    size=(W, H),
    alt=(
        "Left, a tall glass column full of beads. A green band stands low in it and a red band above the green one. "
        "The blue band has left. Below the tap stands the fourth of ten small glasses, and the second and the third hold blue liquid. "
        "Right, the ten glasses at the end: the second and third are blue, the fifth and sixth are green, the seventh and eighth are red, and the others are clear."
    ))
def plate(c):
    inch(c, W, H)
    x, w, y0, y1 = 0.75, 0.24, 1.2, 3.2
    tube(c, x, y0, y1, w, tap=0.16)
    bed(c, x, y0, y1, w, r=0.047)
    ys = np.linspace(y0, y1, 121)
    for col, m, s in DYES[1:]:
        z = NOW / m
        band(c, x, w, ys, np.exp(-0.5 * (((y1 - ys) / (y1 - y0) - z) / (s / m)) ** 2), col)
    c.circle((x, y0 - 0.38), 0.03, fill=WET, color="water", width=0.8)
    for i in range(10):
        glass(c, 0.16 + 0.196 * i, 0.12, FIRST + i, full=i < 3, w=0.085)
    c.arrow((1.5, 2.3), (2.45, 2.3), width=1.2, color="muted")
    say(c, 1.25, 3.1, "9 mL have run", pos="right")
    say(c, 1.25, 1.0, "the next glass fills", pos="right")
    # the end
    for i in range(10):
        glass(c, 2.75 + 0.265 * i, 1.75, FIRST + i, w=0.115, h=0.62)
        c.label((2.75 + 0.265 * i, 1.7), f"{FIRST + i + 1}", pos="below", tick=True)
    say(c, 3.94, 1.38, "volume that has run out (mL)")
    say(c, 3.94, 2.62, "after 16 mL")
