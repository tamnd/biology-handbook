"""F7, Chapter 10, fig:f7-10-label. One protein of a bacterium, seen with two labels and with an antibody."""

import math

import numpy as np
from _f7_10 import BLUE, CELL, CODE, GREEN, PALE, antibody, barrel, card, inch, lines, rays, rod, say, spread  # noqa: F401
from bhb.figlib import figure, tint


def six(c, x, y, r=0.15):
    """A ring of six equal chains."""
    for k in range(6):
        b = math.radians(60 * k)
        c.circle((x + r * math.cos(b), y + r * math.sin(b)), 0.5 * r, fill=tint(BLUE, 0.45), color=BLUE, width=0.9)


def labelled(c, x, y, off=0):
    six(c, x, y, 0.115)
    for k in range(6):
        b = math.radians(60 * k + off)
        barrel(c, x + 0.255 * math.cos(b), y + 0.255 * math.sin(b), 0.14, turn=60 * k + off - 90)


@figure(
    "f7-10-label",
    size=(5.29, 3.5),
    alt=(
        "Four columns. Above, what is in the cell; below, what the microscope shows in a rod-shaped cell. Sticky label: rings of six blue chains hang together through their green barrels, and the cell has one bright spot. "
        "Single label: the rings stay apart, and the light is spread through the cell. Antibody: rings with no barrel and Y-shaped antibodies on them, and small spots are spread through the cell. Gene taken out: free antibodies and no ring, and the cell stays dark."
    ))
def label(c):
    inch(c, 5.29, 3.5)
    cols = ("sticky|label", "single|label", "antibody,|no label", "gene|taken out")
    for k, word in enumerate(cols):
        x0 = 0.04 + k * 1.31
        x = x0 + 0.63
        card(c, x0, 1.36, x0 + 1.26, 2.98)
        lines(c, (x, 3.24), word)
        y = 0.62
        rod(c, x, y, 1.18, 0.56, fill="#17251F", color="ink", width=1.2)
        if k == 0:
            for px, py in ((-0.225, 2.62), (0.225, 2.62), (0, 2.18), (-0.225, 1.74), (0.225, 1.74)):
                labelled(c, x + px, py, 30)
            c.circle((x - 0.28, y), 0.1, fill="#5BE38C", color=None)
        elif k == 1:
            labelled(c, x - 0.24, 2.6, 30)
            labelled(c, x + 0.24, 1.75, 30)
        elif k == 2:
            for px, py in ((x - 0.24, 2.42), (x + 0.24, 1.62)):
                six(c, px, py, 0.115)
                antibody(c, px + 0.02, py + 0.19, 0.28, turn=-12)
        else:
            antibody(c, x - 0.2, 2.35, 0.28, turn=25)
            antibody(c, x + 0.22, 1.75, 0.28, turn=-60)
        if k in (1, 2):
            for p in spread(230 if k == 1 else 30, 0.56, 3 + k, 0.022 if k == 1 else 0.07):
                u, v = p[0], p[1]
                if abs(v) < 0.2 and abs(u) < 0.32 + math.sqrt(max(0, 0.2**2 - v * v)):
                    c.circle((x + u, y + v), 0.013 if k == 1 else 0.022, fill="#5BE38C", color=None)
    say(c, 0.04, 1.16, "under the microscope", pos="right")
