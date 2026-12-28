"""F12, Chapter 7, fig:f12-07-balcony-water (05-fewer-mosquitoes.md). A balcony after rain with eight places of water and one covered jar."""

import numpy as np

from _f12_07 import CLEAR, DARK, FAINT, GREY, LIGHT, PALE, RED, SHADE, SOFT, box, closed, flower, leaf, line, oval, pail, pot, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
WET = RED


def number(c, x, y, n):
    c.circle((x, y), 0.105, fill="white", color="accent", width=1.0)
    c.text((x, y), r"\strut\textbf{" + str(n) + "}", color="accent")


@figure("f12-07-balcony-water", size=(W, H), aspect="equal",
        alt="A balcony with eight numbered places of water in colour. 1: a bucket. 2: the saucer of a flower pot. 3: an old tyre. 4: a watering can. "
            "5: a sagging plastic sheet over a box. 6: a blocked roof gutter. 7: the drinking bowl of a dog. 8: a vase. A covered water jar has no number.")
def balcony(c):
    c.view(0, W, 0, H)
    box(c, 0.02, 0.02, W - 0.02, H - 0.02, fill="white", width=0.7, color="muted")
    box(c, 0.03, 0.03, W - 0.03, 1.20, fill=FAINT, color=None)                       # the floor
    c.path([(0.03, 1.20), (W - 0.03, 1.20)], color="ink", width=1.0)
    # the railing at the back
    for x in np.arange(1.62, W - 0.05, 0.215):
        c.path([(x, 1.20), (x, 2.12)], color="muted", width=1.6)
    box(c, 1.48, 2.10, W - 0.03, 2.19, fill=PALE, width=0.9)
    # the wall of the house with a window at the left
    box(c, 0.03, 1.20, 1.48, 3.02, fill=PALE, width=0.9)
    box(c, 0.27, 1.72, 1.25, 2.80, fill="white", width=1.2)
    c.path([(0.76, 1.94), (0.76, 2.80)], color="ink", width=0.7)
    box(c, 0.20, 1.64, 1.32, 1.73, fill=LIGHT, width=0.9)
    # the roof and its gutter, cut open, with leaves
    c.polygon([(0.03, 3.20), (0.03, 3.52), (W - 0.03, 3.52), (W - 0.03, 3.36), (4.75, 3.20)], fill=LIGHT, color="ink", width=0.9)
    for x in np.arange(0.35, 4.9, 0.40):
        c.path([(x, 3.21), (x + 0.14, 3.51)], color="ink", width=0.4)
    c.polygon([(0.03, 3.13), (4.80, 3.13), (4.80, 3.02), (0.03, 3.02)], fill=WET, color=None)
    c.path([(0.03, 3.20), (0.03, 3.01), (4.82, 3.01), (4.82, 3.20)], color="ink", width=1.5)
    for x, a in ((3.55, 20), (3.72, -25), (3.88, 10), (4.02, 40), (3.63, 70)):
        u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]) * 0.10
        leaf(c, (x - u[0], 3.12 - u[1] * 0.4), (x + u[0], 3.13 + u[1] * 0.4), 0.08, fill=SOFT)
    number(c, 3.05, 2.82, 6)
    # 8: the vase on the sill
    c.polygon([(0.86, 1.73), (0.82, 1.90), (0.89, 2.06), (0.87, 2.14), (1.07, 2.14), (1.05, 2.06), (1.12, 1.90), (1.08, 1.73)], fill="white", color="ink", width=1.0)
    c.polygon([(0.865, 1.74), (0.835, 1.90), (0.875, 2.02), (1.065, 2.02), (1.105, 1.90), (1.075, 1.74)], fill=WET, color=None)
    for x, y in ((0.86, 2.48), (1.02, 2.60), (1.13, 2.40)):
        line(c, (0.97, 1.80), (0.97, 2.14), (x, y), width=1.0)
        flower(c, x, y, 0.10)
    number(c, 0.52, 1.93, 8)
    # 5: a box under a plastic sheet that sags
    box(c, 3.95, 1.05, 5.02, 1.58, fill=LIGHT, width=1.0)
    for y in (1.22, 1.40):
        c.path([(3.95, y), (5.02, y)], color="ink", width=0.5)
    dip = sh.spline([(3.98, 1.68), (4.22, 1.56), (4.48, 1.51), (4.74, 1.56), (4.99, 1.68)], 8)
    sheet = np.vstack([[(3.86, 1.34), (3.90, 1.66)], dip, [(5.07, 1.66), (5.11, 1.34)], [(5.03, 1.40), (4.99, 1.60)], (dip - [0, 0.05])[::-1], [(3.98, 1.60), (3.94, 1.40)]])
    c.polygon(np.vstack([dip[(dip[:, 1] < 1.625)], [(4.86, 1.625), (4.11, 1.625)]]), fill=WET, color=None)
    c.path([(4.10, 1.625), (4.87, 1.625)], color="ink", width=0.6)
    c.polygon(sheet, fill=CLEAR, color="ink", width=0.8)
    number(c, 4.48, 1.86, 5)
    # the covered jar, not marked
    jar = closed((1.62, 1.02), (1.52, 1.35), (1.62, 1.70), (1.80, 1.80), (2.20, 1.80), (2.38, 1.70), (2.48, 1.35), (2.38, 1.02), (2.20, 0.95), (1.80, 0.95))
    c.polygon(jar, fill=GREY, color="ink", width=1.1)
    for y, a in ((1.55, 0.44), (1.48, 0.46)):
        c.path(sh.spline([(2.0 - a, y), (2.0, y - 0.05), (2.0 + a, y)], 8), color="ink", width=0.6)
    c.rounded_rect(1.70, 1.78, 2.30, 1.90, 0.04, fill=SOFT, color="ink", width=1.1)
    c.polygon(oval(2.0, 1.94, 0.07, 0.05), fill=SOFT, color="ink", width=1.0)
    # 1: the bucket
    pail(c, 3.15, 0.98, 0.72, 0.66, wet=WET)
    number(c, 3.15, 1.20, 1)
    # 2: the flower pot in its saucer
    c.polygon(oval(0.60, 0.72, 0.46, 0.12), fill="white", color="ink", width=1.0)
    c.polygon(oval(0.60, 0.735, 0.40, 0.085), fill=WET, color="ink", width=0.6)
    pot(c, 0.60, 0.72, 0.62, 0.50)
    for x, y in ((0.36, 1.52), (0.60, 1.60), (0.84, 1.50)):
        line(c, (0.60, 1.22), (0.5 * (x + 0.6), 1.38), (x, y), width=1.1)
        flower(c, x, y, 0.085, FAINT)
    for m in (-1, 1):
        leaf(c, (0.60, 1.24), (0.60 + m * 0.36, 1.33), 0.08)
    number(c, 0.60, 0.34, 2)
    # 3: the old tyre, flat on the floor
    c.polygon(oval(1.72, 0.44, 0.52, 0.27), fill=DARK, color="ink", width=1.0)
    c.polygon(oval(1.72, 0.50, 0.52, 0.27), fill=GREY, color="ink", width=1.0)
    c.polygon(oval(1.72, 0.50, 0.30, 0.145), fill=DARK, color="ink", width=1.0)
    c.polygon(oval(1.72, 0.475, 0.265, 0.110), fill=WET, color=None)
    number(c, 1.10, 0.24, 3)
    # 7: the bowl of the dog
    c.polygon([(2.62, 0.52), (2.52, 0.30), (3.22, 0.30), (3.12, 0.52)], fill=LIGHT, color="ink", width=1.0)
    c.polygon(oval(2.87, 0.52, 0.25, 0.075), fill="white", color="ink", width=1.0)
    c.polygon(oval(2.87, 0.512, 0.21, 0.050), fill=WET, color="ink", width=0.5)
    number(c, 2.87, 0.75, 7)
    # 4: the watering can
    c.path(sh.spline([(4.40, 0.82), (4.72, 0.95), (4.86, 0.70), (4.62, 0.44)], 8), color="ink", width=2.2)
    c.polygon([(3.98, 0.46), (3.52, 0.86), (3.60, 0.92), (3.98, 0.66)], fill=LIGHT, color="ink", width=1.0)
    c.polygon(sh.place(oval(0, 0, 0.05, 0.12), (3.53, 0.91), 40), fill=SOFT, color="ink", width=1.0)
    box(c, 3.95, 0.26, 4.62, 0.82, fill=LIGHT, width=1.0)
    c.polygon(oval(4.285, 0.82, 0.335, 0.085), fill="white", color="ink", width=1.0)
    c.polygon(oval(4.285, 0.812, 0.285, 0.055), fill=WET, color="ink", width=0.5)
    number(c, 4.285, 0.52, 4)
