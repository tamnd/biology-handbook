"""P1, Chapter 8, fig:p1-08-opening-plate (index.md). A kitchen table at night. The temperatures are of flask 4 and of the room (peirce1912)."""

import numpy as np

from _p1_08 import SOIL, YELLOW, bean_plant, box, flask, gas, line, night_window, pot, potato, say, sh, thermometer, w
from bhb.figlib import figure, tint

W, H = w(1), 3.45
T = 0.46                                     # the top of the table
SKY = tint("ink", 0.12)
WALL = tint("ink", 0.84)


def banana(c, x, y, s, angle):
    """One banana that hangs down and to the side from (x, y)."""
    p = sh.spline([(0, 0), (0.16, -0.02), (0.48, -0.20), (0.80, -0.16), (1.0, 0.04)], 12)
    u = np.linspace(0, 1, len(p))
    q = sh.place(sh.tube(p, 0.24 * np.clip(np.sin(np.pi * (0.10 + 0.85 * u)), 0.24, 1)), (x, y), angle, s)
    c.polygon(q, fill=YELLOW, color="ink", width=0.9)
    c.path(sh.place(p[6:-5], (x, y), angle, s), color="wall", width=0.6)


@figure("p1-08-opening-plate", size=(W, H), aspect="equal",
        alt="A kitchen table at night, with a window that shows a thin moon. From left to right on the table: a pot with a green bean plant, a basket with four potatoes, a "
            "bunch of three bananas, and a vacuum flask cut open. The flask is filled with beans that have short white roots. A thermometer stands in it through a plug "
            "of cotton wool and shows 32 degrees. A second thermometer on the wall shows 16 degrees. Dashed arrows rise from the bean plant, the potatoes, the bananas "
            "and the flask.")
def plate(c):
    c.view(0, W, 0, H)
    box(c, 0, T, W, H, fill=WALL, color=None)
    night_window(c, 1.62, 1.78, 2.92, 3.30, SKY)
    box(c, 0, 0.20, W, T, fill=SOIL, width=0.9)
    # the bean plant
    pot(c, 0.72, T, 0.72, 0.56)
    bean_plant(c, 0.72, T + 0.54, 1.45, leaves=4, size=0.34, pair=0.30, wide=0.72)
    # the potatoes in a basket
    for x, y, s, a in ((1.78, T + 0.47, 0.40, 12), (2.16, T + 0.48, 0.42, -20), (1.62, T + 0.36, 0.36, 40), (2.32, T + 0.35, 0.36, -10)):
        potato(c, x, y, s, seed=str(x), angle=a)
    c.polygon([(1.42, T + 0.34), (1.54, T), (2.40, T), (2.52, T + 0.34)], fill=tint("membrane", 0.45), color="ink", width=0.9)
    for k in range(1, 4):
        c.segment((1.42 + 0.03 * k, T + 0.34 - 0.085 * k), (2.52 - 0.03 * k, T + 0.34 - 0.085 * k), color="ink", width=0.4)
    for k in range(1, 9):
        c.segment((1.42 + 0.122 * k, T + 0.34), (1.54 + 0.0955 * k, T), color="ink", width=0.4)
    # the bananas
    for a, s in ((-52, 0.62), (-30, 0.66), (-6, 0.64)):
        banana(c, 2.86, T + 0.60, s, a)
    c.polygon(sh.blob(0.06, 0.05, 0, n=20) + np.array([2.86, T + 0.61]), fill=tint("ink", 0.35), color="ink", width=0.7)
    # the flask and the two thermometers
    x = 4.32
    flask(c, x, T, 0.92, 1.72, neck=0.46, seeds=27, size=0.185)
    thermometer(c, x, T + 0.55, T + 2.02, 0.62)
    say(c, x + 0.10, T + 1.93, "32 °C", pos="right")
    box(c, 3.34, 2.10, 3.62, 3.10, fill="white", width=0.8)
    thermometer(c, 3.48, 2.20, 3.00, 0.32)
    say(c, 3.67, 2.86, "16 °C", pos="right")
    # the breath
    for p, q in (((0.30, 2.40), (0.22, 2.96)), ((1.12, 2.40), (1.20, 2.96)), ((1.88, 1.20), (1.84, 1.66)), ((2.26, 1.20), (2.30, 1.66)), ((3.05, 1.24), (3.02, 1.70)), ((x - 0.17, 2.32), (x - 0.24, 2.86)),
                 ((x + 0.02, 2.60), (x + 0.04, 3.14))):
        gas(c, p, q)
    say(c, 0.71, 3.16, "carbon dioxide")
