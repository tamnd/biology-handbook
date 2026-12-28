"""F12, Chapter 3, fig:f12-03-opening-plate (index.md). The kitchen at six in the evening, from the refrigerator to the tap."""

import numpy as np

from _f12_03 import DARK, FAINT, GREY, MID, PALE, SOFT, board, bowl, box, chicken, clock, fridge, knife, lettuce, line, pot, put, rect, tap, w, washing
from bhb.figlib import figure, tint

W, H = w(1), 3.40
WALL = tint("muted", 0.90)
SKY = tint("muted", 0.98)
FLOOR = tint("ink", 0.84)
TOP = 1.34


@figure("f12-03-opening-plate", size=(W, H), aspect="equal",
        alt="The kitchen of a house, seen from the front. From left to right: a refrigerator with its door open and boxes on the shelves, a stove with a covered pot of rice "
            "on it, a work top with a raw chicken on one board and a salad on another, and a sink where two hands are held under the running tap. A clock on the wall shows "
            "six. The evening sun stands in the window.")
def plate(c):
    c.view(0, W, 0, H)
    rect(c, 0.02, 0.30, W - 0.02, H - 0.02, fill=WALL, color=None)
    rect(c, 0.02, 0.02, W - 0.02, 0.30, fill=FLOOR, color=None)
    c.path([(0.02, 0.30), (W - 0.02, 0.30)], color="ink", width=1.0)
    # the window with the low sun
    x0, x1, y0, y1 = 2.36, 3.92, 2.18, 3.24
    rect(c, x0, y0, x1, y1, fill=SKY, color="ink", width=1.4)
    t = np.linspace(0, np.pi, 30)
    c.polygon(np.stack([2.86 + 0.20 * np.cos(t), 2.42 + 0.20 * np.sin(t)], axis=1), fill=PALE, color="ink", width=0.9)
    for a in np.linspace(0.12, np.pi - 0.12, 7):
        c.path([(2.86 + 0.26 * np.cos(a), 2.42 + 0.26 * np.sin(a)), (2.86 + 0.35 * np.cos(a), 2.42 + 0.35 * np.sin(a))], color="ink", width=0.9)
    c.polygon([(x0, y0), (x1, y0), (x1, 2.36), (3.70, 2.46), (3.40, 2.38), (3.10, 2.45), (2.70, 2.42), (x0, 2.40)], fill=SOFT, color="ink", width=0.8)
    c.path([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], color="ink", width=2.4)
    rect(c, x0, y0, x1, y1, color="ink", width=1.4)
    rect(c, x0 - 0.10, y0 - 0.09, x1 + 0.10, y0, fill="white", color="ink", width=1.1)
    # the refrigerator with its open door
    c.polygon([(1.02, 0.30), (1.36, 0.18), (1.36, 2.64), (1.02, 2.52)], fill=PALE, color="ink", width=1.3)
    for v in (0.62, 1.28, 1.94):
        c.polygon([(1.08, v + 0.02), (1.31, v - 0.04), (1.31, v + 0.12), (1.08, v + 0.16)], fill="white", color="ink", width=0.8)
    fridge(c, 0.56, 0.30, 0.94, 2.24, 1.0, 4)
    # the stove and the pot
    rect(c, 1.52, 0.30, 2.40, TOP - 0.06, fill="white", color="ink", width=1.2)
    rect(c, 1.62, 0.44, 2.30, 0.98, fill=SOFT, color="ink", width=0.9)
    c.path([(1.68, 1.07), (2.24, 1.07)], color="ink", width=1.8)
    for u in (1.68, 1.88, 2.06, 2.24):
        c.circle((u, 1.18), 0.04, fill=DARK, color=None)
    rect(c, 1.50, TOP - 0.06, 2.42, TOP, fill=DARK, color="ink", width=0.8)
    pot(c, 1.96, TOP, 0.62, 0.44)
    clock(c, 1.94, 2.80, 0.27, 6)
    # the work top with two boards
    rect(c, 2.42, 0.30, W - 0.06, TOP - 0.09, fill="white", color="ink", width=1.2)
    rect(c, 2.40, TOP - 0.10, W - 0.04, TOP, fill=MID, color="ink", width=1.0)
    for u in (3.36, 4.30):
        c.path([(u, 0.30), (u, TOP - 0.10)], color="ink", width=0.9)
    for u in (3.22, 3.50, 4.44):
        c.path([(u, 0.86), (u, 1.06)], color="ink", width=2.0)
    board(c, 2.86, TOP + 0.075, 0.80)
    chicken(c, put(2.84, TOP + 0.075, 0.70), 0.9)
    board(c, 3.74, TOP + 0.075, 0.74)
    lettuce(c, put(3.74, TOP + 0.36, 0.60), 0.8)
    bowl(c, 3.74, TOP + 0.40, 0.62, 0.32)
    # the sink, the tap and two hands
    c.polygon(box(4.76, TOP - 0.05, 0.42, 0.075, 0.05), fill=FAINT, color="ink", width=1.1)
    c.path([(5.10, TOP), (5.10, 2.22)], color=GREY, width=5.0)
    tap(c, 4.72, 2.10, 0.46, water=0.75)
    washing(c, 4.71, 1.66, 0.62, 0.9)
    line(c, (4.50, 1.33), (4.71, 1.36), (4.92, 1.33), color="white", width=1.2)
