"""M2, Chapter 8, fig:m2-08-day-and-night. Where the triose goes in light, and where the starch goes in the dark."""

import numpy as np
from _m2_08 import carbon, inch, lines, moon, sugar, sun, turn
from bhb.figlib import figure, tint


def cell(c, night):
    """A piece of a leaf cell with one chloroplast on its left and the cytosol on the right."""
    c.rounded_rect(0, 0, 2.51, 2.0, 0.12, fill="#ECEEF3" if night else "#FBFBF3", color="wall", width=2.4, layer=0)
    t = np.linspace(0, 2 * np.pi, 80, endpoint=False)
    pts = np.stack([0.78 + 0.68 * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** 0.75, 0.92 + 0.8 * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** 0.8], axis=1)
    c.path(pts, closed=True, fill=tint("plastid", 0.86 if night else 0.74), color="plastid", width=1.6, layer=1)


def grain(c, x, y, a, b):
    t = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    for k in (1.0, 0.62, 0.28):
        c.path(np.stack([x + k * a * np.cos(t), y + k * b * np.sin(t)], axis=1), closed=True, fill="white" if k == 1 else None, color="ink", width=0.9 if k == 1 else 0.6, layer=3)


@figure(
    "m2-08-day-and-night",
    size=(5.35, 2.85),
    panels=2,
    alt=(
        "The same piece of a leaf cell by day and by night, with a chloroplast on the left. By day the Calvin cycle turns in the"
        " chloroplast. Its triose phosphates go two ways: up into the cytosol, where they become sucrose, and down into a large"
        " grain of starch. By night the cycle stands still. The starch grain is small, and maltose and glucose leave it for the"
        " cytosol, where they become sucrose. By day and by night the sucrose goes on to the rest of the plant."
    ))
def day_and_night(c1, c2):
    inch(c1), inch(c2)
    c1.caption, c2.caption = "by day", "by night"
    for c, night in ((c1, False), (c2, True)):
        cell(c, night)
        c.text((2.0, 1.03), "sucrose")
        c.path([(2.0, 0.9), (2.0, 0.52)], arrow="->", width=1.4)
        lines(c, (1.99, 0.3), "to roots|and fruits")
    sun(c1, 2.3, 1.78, 0.085)
    moon(c2, 2.3, 1.78, 0.11)
    turn(c1, 0.5, 1.25, 0.19, 80, -200, width=1.8, color="ink")
    carbon(c1, (0.5, 1.44), True, 0.055)
    c1.path([(0.74, 1.25), (0.87, 1.25)], width=1.4)
    sugar(c1, 0.96, 1.25, 3, hot=(1,), step=0.12, r=0.05)
    c1.path([(1.3, 1.25), (1.66, 1.11)], arrow="->", width=1.4)
    c1.path([(1.05, 1.15), (0.95, 0.88)], arrow="->", width=1.4)
    grain(c1, 0.78, 0.62, 0.42, 0.2)
    c1.text((0.78, 0.3), "starch")
    c2.circle((0.5, 1.25), 0.19, n=48, color="muted", width=1.2, dash="densely dashed")
    grain(c2, 0.62, 0.66, 0.17, 0.085)
    c2.text((0.68, 0.43), "starch")
    c2.path([(0.84, 0.7), (1.68, 0.96)], arrow="->", width=1.4)
    lines(c2, (1.07, 1.2), "maltose,|glucose")
