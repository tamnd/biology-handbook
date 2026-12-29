"""L1, Chapter 2, fig:l1-02-rain-shadow. A section through the South Island of New Zealand from Hokitika to Christchurch,
152 km, with the rain of a year. Hokitika 2,731 and Christchurch 618 mm: WMO normals 1991 to 2020. Cropp River 11,400 mm:
Macara 2016, normals 1981 to 2010. The outline of the mountains is a drawing; the crest is set at 2 km and the height is
drawn 14 times too large."""

import numpy as np

from _l1_02 import AIR, CODE, SOIL, WATER, cloud, conifer, months, rect, tuft, w  # noqa: F401
from bhb.figlib import figure

HOK, CHC = (sum(months(k)[0]) for k in ("Hokitika", "Christchurch"))
assert (round(HOK), round(CHC)) == (2731, 618)
KM = 0.0268                      # inches for 1 km along the ground
UP = 14 * KM                     # inches for 1 km of height
G = 1.86                         # the ground at the height of the sea
X0 = 0.62


def x_of(km):
    return X0 + KM * km


@figure("l1-02-rain-shadow", size=(w(1), 3.45), aspect="equal",
        alt="A section from the sea in the west to the plain in the east. Wind from the sea climbs a mountain"
            " range, rains on the western slope, and goes down on the eastern side. Three columns show the rain of"
            " a year: Hokitika in the west 2,731 mm, the Cropp River on the western slope 11,400 mm, Christchurch"
            " in the east 618 mm.")
def shadow(c):
    W, H = w(1), 3.45
    c.view(0, W, 0, H)
    hill = [(0, 0.0), (12, 0.08), (22, 0.35), (30, 1.0), (36, 1.45), (42, 2.0), (47, 1.6), (54, 1.75), (62, 1.2), (72, 0.9),
            (84, 0.55), (100, 0.28), (125, 0.10), (152, 0.02), (168, 0.0)]
    top = [(x_of(a), G + UP * b) for a, b in hill]
    rect(c, 0.05, G - 0.09, x_of(0), G - 0.01, fill=WATER, color=None)
    c.polygon([(x_of(0), G - 0.1)] + top + [(x_of(168), G - 0.1)], fill=SOIL, color=None)
    c.polyline(top, color="ink", width=1.0)
    c.segment((0.05, G - 0.01), (x_of(0), G - 0.01), color="ink", width=0.8)
    c.spline([(0.10, 2.22), (0.60, 2.26), (0.95, 2.46), (1.22, 2.76)], color="accent", width=1.6, arrow="->")
    c.spline([(2.20, 2.86), (2.75, 2.66), (3.4, 2.36), (4.2, 2.20)], color="accent", width=1.6, arrow="->")
    c.text((0.06, 2.32), "wet wind", pos="above right", gap=0)
    c.text((3.30, 2.60), "dry, warmer wind", pos="right", gap=2)
    cloud(c, 1.62, 3.00, s=0.27, rain=5, fall=0.26)
    for q, b in ((14, 0.12), (20, 0.29)):
        conifer(c, x_of(q), G + UP * b, 0.2)
    for q, b in ((100, 0.28), (110, 0.21), (120, 0.14), (130, 0.08), (140, 0.05), (162, 0.01)):
        tuft(c, x_of(q), G + UP * b, s=0.09)
    # the rain of a year hangs under the ground: 1,000 mm is 0.09 inch
    for km, mm, amount, name in ((3, 2731, "2,731 mm", "Hokitika"), (33, 11400, "11,400 mm", "Cropp River"),
                                 (152, 618, "618 mm", "Christchurch")):
        x, y = x_of(km), 1.46
        c.text((x, G - 0.21), "\\strut " + name)
        rect(c, x - 0.09, y - mm * 0.00009, x + 0.09, y, fill="water", color="ink", width=0.6)
        c.text((x, y - mm * 0.00009), amount, pos="below", gap=3)
    c.text((x_of(80), 1.32), "rain in a year", color="mutedtext")
    c.segment((x_of(75), 0.52), (x_of(125), 0.52), color="ink", width=2.2)
    c.text((x_of(100), 0.52), "50 km", pos="below", gap=3)
    c.text((0.06, 0.26), "west", pos="right", gap=0, color="mutedtext")
    c.text((W - 0.04, 0.26), "east", pos="left", gap=0, color="mutedtext")
