"""F7, Chapter 7, fig:f7-07-second-dimension. First by the isoelectric point, then by mass: a field of spots."""

import numpy as np
from _f7_07 import CODE, PALE, fall, inch, rows, say  # noqa: F401
from bhb.figlib import figure, tint


@figure(
    "f7-07-second-dimension",
    size=(5.3, 3.5),
    alt=(
        "A strip with a slope of pH from 4 to 7 lies above a square gel. Arrows lead from the strip down into the gel. The gel "
        "holds about 130 spots of different size. At the left the masses 100, 50, 25 and 15 thousand are marked. Two blue spots stand at the "
        "same height, one near pH 4.8 and one near pH 6.3. Three orange spots of the same height stand in a row close "
        "together near pH 5.4, and the one at the right is the largest."
    ))
def second(c):
    inch(c)
    wide, high = 3.5, 2.35

    def at(ph, mass):
        return wide * (ph - 4) / 3, -0.35 - high * (fall(mass) - 8) / 48

    rng = np.random.default_rng(11)
    c.rounded_rect(0, -0.35 - high, wide, -0.35, 0.03, fill=PALE, color="ink", width=0.9)
    c.rounded_rect(0, 0, wide, 0.2, 0.03, fill="white", color="ink", width=0.9)
    keep = [(4.8, 55.0), (6.3, 55.0), (5.3, 33.0), (5.42, 33.0), (5.54, 33.0)]
    placed = []
    while len(placed) < 130:
        ph, mass = 4 + 3 * rng.beta(2.4, 2.4), 10 ** rng.normal(1.62, 0.25)
        x, y = at(ph, mass)
        size = 0.018 + 0.03 * rng.exponential(0.6)
        size = min(size, 0.07)
        if not (0.08 < x < wide - 0.08 and -0.27 - high + 0.08 < y - 0.08 and y < -0.45):
            continue
        if any(abs(x - at(*k)[0]) < 0.2 and abs(y - at(*k)[1]) < 0.13 for k in keep):
            continue
        if any((x - u) ** 2 + (y - v) ** 2 < (size + r) ** 2 for u, v, r in placed):
            continue
        placed.append((x, y, size))
        c.circle((x, y), size, fill=tint("ink", 0.35), color=None)
        c.segment((x, 0.04), (x, 0.16), color=tint("ink", 0.7), width=0.5)
    for ph in (4.8, 6.3):
        c.circle(at(ph, 55), 0.07, fill="series1", color=None)
    for ph, r in ((5.3, 0.04), (5.42, 0.055), (5.54, 0.075)):
        c.circle(at(ph, 33), r, fill="series2", color=None)
    for ph in (4, 5, 6, 7):
        x = wide * (ph - 4) / 3
        c.segment((x, 0.2), (x, 0.25), width=0.7)
        c.text((x, 0.26), f"${ph}$", pos="above")
    for x in (0.4, 1.75, 3.1):
        c.arrow((x, -0.04), (x, -0.31), color="muted", width=1.2)
    for m in (100, 50, 25, 15):
        y = at(4, m)[1]
        c.segment((-0.05, y), (0, y), width=0.7)
        c.text((-0.06, y), f"${m}$", pos="left")
    say(c, wide + 0.1, 0.1, "1. pH", pos="right")
    say(c, wide + 0.1, -1.45, "2. mass", pos="right")
    c.arrow((wide + 0.35, -1.62), (wide + 0.35, -2.4), color="muted", width=1.2)
    rows(c, -0.4, -0.43 - high / 2, "mass|(1,000)", pos="left")
