"""L5, Chapter 10, fig:l5-10-summary (summary.md). From the lens to a group, the times of the wall, and the rule for mushrooms."""

import numpy as np

from _l5_10 import CODE, FAINT, SHADE, head, label, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.55
TIMES = [("1 minute", ["moss", "opens"]), ("1 night", ["spore", "print"]), ("10 years", ["lichen edge", "7 mm"]), ("100 years", ["lichens", "back in a city"])]


@figure("l5-10-summary", size=(W, H), aspect="equal",
        alt="Three rows of boxes. First row, the question leaves in the lens: yes leads to moss; no leads on. Second row, no leaves: grains are a green film, a "
            "plate with cups is a lichen, a cap with gills is a fungus. Below stands a time line with four marks: one minute, moss opens; one night, spore print; "
            "ten years, lichen edge 7 millimetres; a century, lichens return to a city. At the bottom a box says: look, photograph, leave.")
def summary(c):
    c.view(0, W, 0, H)
    label(c, 0.45, 2.35, H - 0.42, H - 0.04, r=0.07)
    say(c, 1.40, H - 0.23, "leaves in the lens?")
    label(c, 3.45, 4.85, H - 0.42, H - 0.04, r=0.07, fill=FAINT)
    head(c, 4.15, H - 0.23, "moss")
    c.arrow((2.38, H - 0.23), (3.42, H - 0.23), width=1.4)
    say(c, 2.88, H - 0.10, "yes")
    y1, y0 = H - 0.86, H - 1.44
    xs = [0.02, 1.86, 3.70]
    wide = W - 0.02 - 3.70
    for x, words, name in zip(xs, ("grains", "plate, cups", "cap, gills"), ("green film", "lichen", "fungus"), strict=True):
        label(c, x, x + wide, y0, y1, r=0.07, fill=FAINT)
        say(c, x + wide / 2, y1 - 0.17, words)
        head(c, x + wide / 2, y1 - 0.40, name)
    c.path([(1.40, H - 0.42), (1.40, H - 0.66)], color="ink", width=1.3)
    c.path([(xs[0] + wide / 2, H - 0.66), (xs[2] + wide / 2, H - 0.66)], color="ink", width=1.3)
    for x in xs:
        c.arrow((x + wide / 2, H - 0.66), (x + wide / 2, y1 + 0.015), width=1.3)
    say(c, 1.52, H - 0.54, "no", pos="right")
    y = 1.38
    c.arrow((0.10, y), (W - 0.05, y), color="ink", width=1.8)
    for i, (when, what) in enumerate(TIMES):
        x = 0.62 + 1.32 * i
        c.circle((x, y), 0.055, fill="ink", color=None)
        head(c, x, y + 0.20, when)
        for k, s in enumerate(what):
            say(c, x, y - 0.20 - 0.19 * k, s)
    label(c, 0.45, W - 0.45, 0.08, 0.60, r=0.08, fill=SHADE, color="accent", width=1.8)
    head(c, W / 2, 0.45, "a mushroom: look, photograph, leave")
    say(c, W / 2, 0.23, "somebody ate one: get help at once")
