"""C1, Chapter 12, fig:across-signals. One plan, many messengers and many speeds. Five cells, each with the same four
parts marked: a signal molecule outside, a receptor in the skin, a relay inside and a response. 1, a bacterium feels
food and turns its tail motor. 2, a taste cell meets a bitter molecule at a G protein coupled receptor. 3, a rod cell
of the eye takes light as its signal through a G protein relay. 4, a liver cell meets insulin at an enzyme linked
receptor. 5, a muscle cell meets the nerve's molecule at an ion channel receptor. A drawing of our own, not to scale.

Numbers: speeds range from about a thousandth of a second (nerve to muscle) to hours (insulin)."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib import tint
from _c1_12 import CELL, RECEPTOR, RESPONSE, SIGNAL, SKIN, bilayer, box, dot, fibres, gate, seven, twin


CODE = "C1"


@figure("c1-12-across-signals", size=(5.3, 2.75), alt="Five cells in a row, each marked with the same four parts: a rust-red signal outside, a plum receptor in "
            "the skin, a relay arrow inside and a response. One, a bacterium with a tail motor feels a food molecule "
            "and swims toward food. Two, a taste cell meets a bitter molecule and sends a taste signal. Three, a rod "
            "cell takes light, drawn as accent rays, and sends a sight signal. Four, a liver cell meets insulin and "
            "takes up sugar. Five, a muscle cell meets the nerve's molecule and contracts.")
def across_signals(c):
    inches(c, 5.3, 2.75)
    wide = 1.0
    mid = [0.51 + 1.04 * k for k in range(5)]
    words = (r"a bacterium\\swims to food", r"a taste cell\\tells of bitter", r"a rod cell\\tells of light", r"a liver cell\\stores sugar", r"a muscle cell\\contracts")
    for m, w in zip(mid, words):
        lines(c, (m, 0.42), w, pos="below", gap=0)
    y = 1.75
    for m, w in zip(mid, ("food", "bitter", "light", "insulin", r"nerve\\molecule")):
        lines(c, (m, 2.24), w, pos="above", color=SIGNAL, gap=0)
    # The bacterium: receptor, relay, and the motor of its tail.
    m = mid[0]
    c.polygon(shape.place(shape.capsule(0.78, 0.42, 60), (m + 0.06, y - 0.26)), fill=CELL, color=SKIN, width=1.4)
    t = np.linspace(0, 1, 60)
    c.polyline(np.stack([m - 0.34 - 0.16 * t, y - 0.3 - 0.62 * t + 0.05 * np.sin(18 * t)], axis=1), color=RESPONSE, width=1.3)
    c.circle((m - 0.33, y - 0.3), 0.045, fill=tint(RESPONSE, 0.5), color=RESPONSE, width=1.0)
    c.arrow((m + 0.18, y - 0.18), (m - 0.24, y - 0.29), color="ink", width=1.3)
    # The taste cell: long, with a tuft at the pore.
    m = mid[1]
    line = np.array([(m, y - 1.2), (m, y - 0.95), (m, y - 0.6), (m, y - 0.25), (m, y - 0.02)])
    body = shape.tube(shape.resample(shape.spline(line), n=40), np.interp(np.linspace(0, 1, 40), [0, 0.2, 0.5, 0.8, 1], [0.24, 0.36, 0.5, 0.42, 0.36]))
    c.polygon(body, fill=CELL, color=SKIN, width=1.4)
    # The rod cell: its outer part is full of discs.
    r = mid[2]
    c.rounded_rect(r - 0.2, y - 0.62, r + 0.2, y, 0.05, fill=CELL, color=SKIN, width=1.4)
    c.polygon(shape.place(shape.blob(0.24, 0.24), (r, y - 0.95)), fill=CELL, color=SKIN, width=1.4)
    box(c, r - 0.05, y - 0.74, r + 0.05, y - 0.6, fill=CELL, color=None)
    for s in (-1, 1):
        c.segment((r + s * 0.05, y - 0.74), (r + s * 0.05, y - 0.62), color=SKIN, width=1.2)
    for k in range(5):
        c.segment((r - 0.14, y - 0.56 + 0.055 * k), (r + 0.14, y - 0.56 + 0.055 * k), color=SKIN, width=0.9)
    # The liver cell, a block with a kernel; the muscle cell, a long block with stripes.
    a = mid[3]
    c.rounded_rect(a - 0.42, y - 1.1, a + 0.42, y, 0.1, fill=CELL, color=SKIN, width=1.4)
    b = mid[4]
    c.rounded_rect(b - 0.44, y - 1.1, b + 0.44, y, 0.05, fill=CELL, color=SKIN, width=1.4)
    for s in (mid[0] + 0.2, m, r):
        seven(c, s, y - (0.03 if s < 1 else 0.0), high=0.32, step=0.042, wide=0.034, lit=True)
        if s != r:
            dot(c, (s, y + 0.19 - (0.03 if s < 1 else 0)), 0.045)
    for u in (-0.09, 0.0, 0.09):
        c.arrow((r + u + 0.14, y + 0.46), (r + u, y + 0.2), color=SIGNAL)
    twin(c, a, y, half=0.075, high=0.16, outer=0.18)
    dot(c, (a, y + 0.28), 0.045)
    gate(c, b, y, high=0.28, half=0.11, gap=0.08)
    dot(c, (b - 0.1, y + 0.2), 0.045)
    c.arrow((b, y + 0.2), (b, y - 0.28), color=RESPONSE)
    # The relay in each cell and what it ends in.
    c.arrow((m, y - 0.22), (m, y - 0.6), color="ink", width=1.3)
    c.arrow((r - 0.02, y - 0.2), (r - 0.02, y - 0.78), color="ink", width=1.3)
    c.arrow((a, y - 0.4), (a, y - 0.64), color="ink", width=1.3)
    c.arrow((b, y - 0.36), (b, y - 0.6), color="ink", width=1.3)
    for x, v in ((m, y - 0.74), (r, y - 0.95)):
        c.path([(x - 0.13, v - 0.06), (x - 0.05, v - 0.06), (x - 0.01, v + 0.09), (x + 0.03, v - 0.11), (x + 0.06, v - 0.06), (x + 0.14, v - 0.06)], color=RESPONSE, width=1.3)
    for k in range(9):
        u, v = (k % 5 - 2) * 0.11 + (0.055 if k > 4 else 0), y - 0.82 - 0.12 * (k // 5)
        c.polygon(shape.place(shape.blob(0.042, 0.042, n=6), (a + u, v)), fill=tint(RESPONSE, 0.3), color=RESPONSE, width=0.6)
    fibres(c, b, y - 0.74, long=0.36, n=4)
