"""A2, Chapter 14, fig:a2-14-one-nephron (section 2). One nephron with five stations, and the litres of a day that are left after each.

Litres left: 180, 60, 33, 18, 1.5 (ref openstaxreabsorption: 67, 15 and 8 percent taken back at the first three)."""

import numpy as np
from _a2_14 import BLOOD, CORTEX, FLUID, MEDULLA, STRONG, WALL, ball, box, mix, number, pipe, say, smooth, w, winding

from bhb.figlib import figure

W, H = w(1), 3.42
LEFT = [180, 60, 33, 18, 1.5]
assert [180 - 120, 60 - 27, 33 - 15, 18 - 16.5] == LEFT[1:]


@figure("a2-14-one-nephron", size=(W, H), aspect="equal",
        alt="On the left, one nephron: a small artery that forms a ball in a cup, a first coil, a hairpin that dips into the darker medulla, a second coil, and a collecting duct that runs down. Numbers 1 to 5 mark the stations. "
            "On the right, five bars, one for each station, show the litres left in a day: 180 after the filter, 60 after the first coil, 33 after the hairpin, 18 after the second coil, and about 1.5 at the end of the drain.")
def nephron(c):
    c.view(0, W, 0, H)
    x1, mid = 2.92, 1.62
    box(c, 0.03, mid, x1, H - 0.04, CORTEX, None)
    box(c, 0.03, 0.04, x1, mid, MEDULLA, None)
    c.path([(0.03, 0.04), (x1, 0.04), (x1, H - 0.04), (0.03, H - 0.04), (0.03, 0.04)], color="ink", width=0.8)
    # the drain with the ends of two neighbours
    for y in (2.16, 1.80):
        pipe(c, smooth([(2.91, y + 0.10), (2.74, y + 0.06), (2.58, y - 0.08)]), 0.09)
    # tube: first coil, hairpin, second coil
    g = (0.60, 2.62)
    one = winding(0.93, 2.44, 0.17, 0.62, 4, down=False)
    two = winding(1.66, 2.82, 0.17, 0.50, 4, down=False)
    tube = np.vstack([smooth([(0.60, 2.40), (0.60, 2.20), (0.66, 2.09), (0.765, 2.05), (0.87, 2.09), (0.93, 2.20), (0.93, 2.44)]), one, [(1.44, 2.20), (1.44, 0.62)],
                      [(1.55 - 0.11 * np.cos(v), 0.62 - 0.11 * np.sin(v)) for v in np.linspace(0, np.pi, 16)], two,
                      smooth([(2.17, 2.82), (2.17, 2.66), (2.21, 2.56), (2.30, 2.51), (2.44, 2.50)])])
    pipe(c, tube, 0.105)
    c.path([(2.55, 2.66), (2.55, 0.05)], color=WALL, width=0.15 * 72)
    for k in range(40):
        a, b = 2.64 - 2.60 * k / 40, 2.64 - 2.60 * (k + 1) / 40
        box(c, 2.4875, max(b - 0.004, 0.045), 2.6125, a, mix(FLUID, STRONG, k / 39), None)
    c.path([(2.40, 2.50), (2.50, 2.50)], color=FLUID, width=0.105 * 72 - 1.8)
    # the filter
    c.spline([(0.06, 3.16), (0.36, 3.10), (0.50, 2.94), (0.56, 2.80)], color=BLOOD, width=3.2)
    c.spline([(0.64, 2.80), (0.74, 2.98), (0.98, 3.08), (1.20, 3.10)], color=BLOOD, width=2.2)
    ball(c, *g, 0.235, loops=7, thick=2.0)
    c.path([(0.60, 2.42), (0.60, 2.34)], color=FLUID, width=0.115 * 72 - 1.8)
    # names
    number(c, 0.20, 2.62, 1)
    say(c, 0.09, 2.30, "filter", pos="right", gap=0)
    number(c, 1.18, 2.88, 2)
    say(c, 0.81, 1.83, "first coil", pos="right", gap=0)
    number(c, 1.24, 0.92, 3)
    say(c, 0.30, 0.92, "hairpin", pos="right", gap=0)
    number(c, 2.36, 2.88, 4)
    say(c, 1.80, 2.28, "second", pos="right", gap=0)
    say(c, 1.80, 2.10, "coil", pos="right", gap=0)
    number(c, 2.77, 0.92, 5)
    say(c, 1.88, 0.92, "drain", pos="right", gap=0)
    say(c, 0.10, 3.28, "cortex", pos="right", gap=0)
    say(c, 0.10, 0.18, "medulla", pos="right", gap=0)
    # the bars
    x0, unit = 3.42, 1.42 / 180
    say(c, 3.08, 3.24, "litres left of one day", pos="right", gap=0)
    for k, v in enumerate(LEFT):
        y = 2.80 - 0.58 * k
        number(c, 3.20, y, k + 1)
        box(c, x0, y - 0.15, x0 + v * unit, y + 0.15, STRONG if k == 4 else FLUID, WALL, 0.9)
        say(c, x0 + v * unit + 0.06, y, ("about " if k == 4 else "") + f"{v}", pos="right", gap=0)
    c.path([(x0, 2.99), (x0, 0.29)], color="ink", width=1.2)
