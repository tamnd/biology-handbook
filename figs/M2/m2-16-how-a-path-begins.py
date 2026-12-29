"""M2, Chapter 16, fig:m2-16-how-a-path-begins. Two ideas on the birth of a path."""

import math

import numpy as np
from _m2_16 import inch, lines
from bhb.figlib import figure


def enzyme(c, x, y, r=0.16, mouth=28, new=False, angle=0):
    """An enzyme as a disc with a mouth; a wide mouth takes many substances."""
    t = np.radians(np.linspace(mouth + angle, 360 - mouth + angle, 50))
    pts = np.vstack([np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1), [(x + 0.2 * r * math.cos(math.radians(angle)), y)]])
    c.path(pts, closed=True, fill="accent" if new else "protein", color="accent" if new else "protein", width=0.8)


def thing(c, x, y, word, there=True):
    c.circle((x, y), 0.13, n=32, fill="white" if there else "#F4F5F7", color="ink" if there else "#B3B9C2", width=1.0)
    c.label((x, y), r"\mathrm{" + word + "}", pos="center", color="ink" if there else "muted")


def backwards(c, x):
    lines(c, (x + 0.9, 3.2), "(a)~backwards from|the product")
    at = [x, x + 0.6, x + 1.2, x + 1.8]
    for row, first in enumerate((3, 2, 1)):
        y = 2.55 - 0.72 * row
        for k, w in enumerate("ABCD"):
            thing(c, at[k], y, w, k >= first)
            if k >= first and k < 3:
                c.arrow((at[k] + 0.15, y), (at[k + 1] - 0.15, y), width=1.1)
                enzyme(c, (at[k] + at[k + 1]) / 2, y + 0.24, r=0.11, mouth=20, new=k == first)
    c.arrow((x - 0.32, 2.6), (x - 0.32, 1.05), color="muted", width=1.0)
    lines(c, (x + 0.9, 0.42), "D runs short, then C:|the last step is the oldest")


def patchwork(c, x):
    lines(c, (x + 0.82, 3.2), "(b)~borrowed|from other paths")
    for k in range(3):
        u = x + 0.82 * k
        c.segment((u, 2.72), (u, 1.98), color="#B3B9C2", width=1.0)
        for y in (2.7, 2.36, 2.0):
            c.circle((u, y), 0.035, n=16, fill="#B3B9C2", color="#B3B9C2", width=0.4)
        enzyme(c, u + 0.2, 2.36, mouth=42, angle=180)
        c.arrow((u + 0.2, 2.14), (u + 0.2, 1.48), color="accent", width=1.0, dash="densely dashed")
        enzyme(c, u + 0.2, 1.24, mouth=42, new=True, angle=180)
    for k, w in enumerate("ABCD"):
        thing(c, x - 0.25 + 0.82 * k, 0.88, w)
        if k < 3:
            c.arrow((x - 0.1 + 0.82 * k, 0.88), (x + 0.44 + 0.82 * k, 0.88), width=1.1)
    lines(c, (x + 0.92, 0.42), "copies of loose enzymes|are used again")


@figure(
    "m2-16-how-a-path-begins",
    size=(5.0, 3.45),
    alt=(
        "(a) Backwards from the product: three rows under each other. First only D is there. Then an enzyme makes D from C. Then a"
        " second enzyme makes C from B. The newest enzyme is in colour, and the last step of the path is the oldest. (b) Borrowed"
        " from other paths: three grey paths, each with an enzyme with a wide mouth. A dashed arrow leads from each enzyme to a copy in"
        " colour, and the three copies stand over the steps of a new path from A to D."
    ))
def begins(c):
    inch(c)
    backwards(c, 0.4)
    patchwork(c, 2.9)
