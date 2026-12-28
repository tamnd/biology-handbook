"""L5, Chapter 16, fig:l5-16-flight-distance (01-how-near-is-too-near.md). The distance at which birds of six species fly from
a person who walks straight at them, in towns and in the country of the open tropics. Medians and the middle half, worked out from
the open file of Mikula et al. 2023 (doi 10.17605/OSF.IO/BSPQX), all rows of a species with an adult or an unknown age."""

from _l5_16 import DARK, SOFT, lines, put, w
from bhb.figlib import figure

ROWS = [   # name, drawing, its length in inches, town (first quarter, median, third quarter, birds), country (the same)
    ("rock pigeon", "dove", 0.42, (2, 4.0, 6, 118), (3, 5.0, 15.8, 22)),
    ("house sparrow", "sparrow", 0.24, (4, 5.2, 8.1, 206), (4, 7.0, 9.3, 69)),
    ("common bulbul", "bulbul", 0.31, (5, 5.9, 7.1, 66), (10, 14.1, 18.4, 311)),
    ("pied crow", "blackbird", 0.52, (4.5, 5.1, 7, 71), (11.1, 16.0, 29.5, 32)),
    ("cattle egret", "egret", 0.46, (6.5, 15.0, 21.5, 13), (13.5, 34.0, 55.2, 101)),
    ("great egret", "egret", 0.62, (3.1, 5.6, 10.5, 23), (50, 80.0, 105, 35)),
]
for _, _, _, a, b in ROWS:
    assert a[0] < a[1] < a[2] and b[0] < b[1] < b[2] and a[1] < b[1]


@figure("l5-16-flight-distance", size=(w(1), 3.5), aspect="auto",
        alt="A chart with six birds, one under the other, and the distance in metres from 0 to 110 across. Each bird has a grey"
            " dot for the town and a red dot for the country, with a bar for the middle half of the birds. Town and country:"
            " rock pigeon 4 and 5, house sparrow 5.2 and 7, common bulbul 5.9 and 14.1, pied crow 5.1 and 16, cattle egret 15"
            " and 34, great egret 5.6 and 80. In each row the red dot lies to the right of the grey one.")
def chart(c):
    # one unit across is one metre, one unit up is one row
    sx = 151 / w(1)               # metres in one inch of paper
    sy = 7.35 / 3.5
    c.view(-41, 110, -1.05, 6.3)
    c.axes(0, 108, 0, 6, "", "", xticks=[0, 20, 40, 60, 80, 100], yticks=(), origin=(0, 0), over=0.0, zero="0")
    c.text((54, -0.80), r"\strut distance at which the bird leaves (m)", color="mutedtext")
    for k, (name, bird, long, town, land) in enumerate(ROWS):
        y = 5.5 - k
        if k:
            c.segment((-41, y + 0.5), (108, y + 0.5), color="light", width=0.5)
        c.text((-1.8, y), r"\strut " + name, pos="left")
        for z, (a, m, b, n), col in ((0.17, town, DARK), (-0.17, land, "accent")):
            c.segment((a, y + z), (b, y + z), color=col, width=1.6)
            c.polygon([(m + 0.75 * dx, y + z + 0.75 / sx * sy * dy) for dx, dy in RING], fill=col, color="white", width=0.4)
    c.text((22.5, 5.5 + 0.17), r"\strut in town", pos="right", color="ink")
    c.text((22.5, 5.5 - 0.20), r"\strut in the country", pos="right", color="accent")


import numpy as np  # noqa: E402

RING = [(np.cos(t), np.sin(t)) for t in np.linspace(0, 2 * np.pi, 24, endpoint=False)]
