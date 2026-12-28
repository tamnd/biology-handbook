"""L5, Chapter 5, fig:l5-05-opening-plate (index.md). A visitor on a flower, and the page of a notebook with its marks and no name yet."""

import numpy as np

from _l5_05 import CODE, FAINT, SHADE, flower, hoverfly, put, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.3
LINES = ["10.05, garden, sun", "One pair of wings", "Feelers: two stubs", "Eyes: large", "Bands, no waist", "Name: not yet"]


@figure("l5-05-opening-plate", size=(W, H), aspect="equal",
        alt="A flower head with many narrow petals stands on the left. A striped insect sits on its middle, seen from above. It has one pair of clear wings held out to the "
            "sides, two large eyes that meet on top of the head, and two short stubs for feelers. On the right lies an open page of a notebook with the lines: 10.05, "
            "garden, sun. One pair of wings. Feelers: two stubs. Eyes: large. Bands, no waist. Name: not yet.")
def opening_plate(c):
    c.view(0, W, 0, H)
    flower(c, 1.62, 1.65, 1.58, 0.60, n=23)
    hoverfly(c, put(1.62, 1.66, 1.30, 14), 1.4)
    x0, x1, y0, y1 = 3.45, W - 0.04, 0.42, 2.92
    c.polygon([(x0 + 0.05, y0 - 0.06), (x1 + 0.04, y0 - 0.06), (x1 + 0.04, y1 - 0.06), (x0 + 0.05, y1 - 0.06)], fill=FAINT, color="muted", width=0.7)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="white", color="ink", width=1.1)
    for x in np.linspace(x0 + 0.14, x1 - 0.14, 12):
        c.path([(x, y1 - 0.05), (x, y1 + 0.06)], color="ink", width=1.3)
    for k, words in enumerate(LINES):
        y = y1 - 0.36 - 0.36 * k
        c.segment((x0 + 0.10, y - 0.115), (x1 - 0.10, y - 0.115), color="muted", width=0.5)
        say(c, x0 + 0.14, y, words, pos="right", color="accent" if k == 5 else "ink")
