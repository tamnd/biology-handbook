"""B1, Chapter 8, fig:b1-08-hamburg-altona (section 3). The water of two cities in 1892, a plan in outline."""

import numpy as np

from _b1_08 import GREY, SHADE, head, say, w
from bhb.figlib import figure

W, H = w(1), 3.45


def house(c, x, y, fill, s=0.24):
    c.polygon([(x, y), (x + s, y), (x + s, y + s * 0.75), (x, y + s * 0.75)], fill=fill, color="ink", width=0.6)
    c.polygon([(x - 0.02, y + s * 0.75), (x + s + 0.02, y + s * 0.75), (x + s / 2, y + s * 1.2)], fill=fill, color="ink", width=0.6)


@figure("b1-08-hamburg-altona", size=(W, H), aspect="equal",
        alt="A plan in outline. The river Elbe runs from right to left. Above it stand rows of houses, pale ones in Altona on the left and dark ones in Hamburg on the right, with a border between them. A pipe without a filter leads from the river to Hamburg. A sewer enters the river below it. Further down the river a pipe leads through a box with sand to Altona. A frame marks two pale houses inside Hamburg. Numbers of dead: Altona 328, Hamburg 8,605.")
def plan(c):
    c.view(0, W, 0, H)
    x = np.linspace(0, W, 60)
    up = 0.72 + 0.05 * np.sin(x * 1.6)
    c.polygon(np.vstack([np.stack([x, up], 1), np.stack([x, up - 0.46], 1)[::-1]]), fill=SHADE, color="accent", width=0.8)
    c.arrow((3.05, 0.47), (2.35, 0.47), color="accent", width=1.6)
    say(c, 2.70, 0.13, "Elbe")
    # houses
    gx = [1.42 + 0.33 * k for k in range(9)]
    gy = [1.34, 1.72, 2.10]
    border = 2.70
    for i, u in enumerate(gx):
        for j, v in enumerate(gy):
            pale = u < border - 0.1 or (i, j) in ((6, 1), (7, 1))
            house(c, u, v, "white" if pale else GREY)
    c.rounded_rect(gx[6] - 0.055, gy[1] - 0.045, gx[7] + 0.295, gy[1] + 0.325, 0.04, color="accent", width=1.6)
    c.path([(border + 0.005, 1.24), (border + 0.005, 2.50)], color="ink", width=1.2, dash="dashed")
    head(c, 2.02, 3.28, "Altona")
    say(c, 2.02, 3.06, "328 dead")
    head(c, 3.70, 3.28, "Hamburg")
    say(c, 3.70, 3.06, "8,605 dead")
    say(c, border, 2.62, "border", size="footnotesize")
    # pipes
    c.path([(4.95, 0.62), (4.95, 1.75), (4.42, 1.75)], color="ink", width=2.2)
    c.arrow((4.60, 1.75), (4.38, 1.75), color="ink", width=2.2)
    say(c, 4.90, 1.98, "no filter")
    c.path([(0.42, 0.66), (0.42, 1.12)], color="ink", width=2.2)
    c.rounded_rect(0.08, 1.12, 0.92, 1.62, 0.03, fill="white", color="ink", width=1.1)
    rs = np.random.RandomState(2)
    for _ in range(110):
        c.circle((rs.uniform(0.12, 0.88), rs.uniform(1.16, 1.44)), 0.013, fill=GREY, color=None)
    c.segment((0.09, 1.47), (0.91, 1.47), color="accent", width=2.2)
    say(c, 0.50, 1.80, "sand filter")
    c.arrow((0.94, 1.30), (1.36, 1.30), color="ink", width=2.2)
    # sewer
    c.path([(2.90, 1.24), (2.90, 0.80)], color="ink", width=1.2, dash="dashed")
    c.arrow((2.90, 0.92), (2.90, 0.70), color="ink", width=1.2)
    say(c, 3.00, 0.98, "sewer", pos="right")
