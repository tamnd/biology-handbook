"""F5, Chapter 4, fig:f5-04-chapter-map (index.md). The path of the chapter with its seven stops."""

import math

from _f5_04 import CODE, GREEN, WET, logistic, oval, path_map, w  # noqa: F401
from bhb.figlib import figure, tint

SPOTS = ((0, 0), (0.12, 0.05), (-0.12, 0.04), (0.04, 0.14), (-0.05, -0.13), (0.09, -0.09), (-0.13, -0.08))


def plate(z):
    z.circle((0, 0), 0.23, width=1.0, fill=WET)
    for k, (x, y) in enumerate(SPOTS):
        z.polygon(oval(x, y, 0.05, 0.04, 50 * k, 14), fill=GREEN, color="plastid", width=0.4)


def flask(z):
    z.polygon([(-0.2, -0.22), (0.2, -0.22), (0.12, -0.02), (-0.12, -0.02)], fill=tint("membrane", 0.6), color=None)
    z.path([(-0.06, 0.25), (-0.06, 0.1), (-0.21, -0.23), (0.21, -0.23), (0.06, 0.1), (0.06, 0.25)], width=1.0)
    z.path([(-0.09, 0.25), (0.09, 0.25)], width=1.0)


def arch(z):
    z.path([(-0.25, -0.15), (0.25, -0.15)], width=0.7, color="muted")
    z.path([(-0.22 + 0.44 * k / 30, -0.15 + 1.25 * (k / 30) * (1 - k / 30)) for k in range(31)], width=1.2,
           color="accent")


def bend(z):
    z.path([(-0.25, 0.16), (0.25, 0.16)], width=0.7, color="muted", dash="dashed")
    z.path([(-0.24 + 0.48 * k / 30, -0.19 + 0.34 * logistic(k / 3, 1.0, 1.0, 0.02)) for k in range(31)], width=1.2,
           color="accent")


def rivals(z):
    for top, dash in ((0.28, "solid"), (0.6, "dashed"), (9.0, "dotted")):
        pts = [(-0.24 + 0.012 * k, -0.2 + logistic(k / 5, 0.75, top, 0.02)) for k in range(41)]
        z.path([p for p in pts if p[1] < 0.21], width=1.0, dash=dash)


def forecast(z):
    z.path([(-0.24 + 0.48 * k / 30, -0.2 + 0.25 * logistic(k / 3, 1.0, 1.0, 0.05)) for k in range(31)], width=0.9,
           dash="dashed", color="muted")
    for x, y in ((-0.2, -0.18), (-0.12, -0.15), (-0.04, -0.08), (0.04, 0.0), (0.11, 0.09), (0.19, 0.18)):
        z.dot((x, y), r=1.3)


def cup(z):
    z.polygon([(-0.18, 0.06), (0.18, 0.06), (0.13, -0.2), (-0.13, -0.2)], fill=WET, color=None)
    z.path([(-0.2, 0.16), (-0.13, -0.2), (0.13, -0.2), (0.2, 0.16)], width=1.0)
    for x in (-0.12, 0.0, 0.11):
        z.polygon(oval(x, 0.07, 0.055, 0.025, 0, 14), fill=GREEN, color="plastid", width=0.4)
        z.path([(x, 0.05), (x + 0.01, -0.05)], color="plastid", width=0.5)


STOPS = [
    (plate, ["A dish", "fills"]),
    (flask, ["Yeast", "in a flask"]),
    (arch, ["Reading", "the equation"]),
    (bend, ["The S-shaped", "curve"]),
    (rivals, ["Rivals", "that fit"]),
    (forecast, ["Forecasts", "that failed"]),
    (cup, ["Your own", "dish"]),
]


@figure("f5-04-chapter-map", size=(w(1), 2.7),
        alt="A path with seven stops in two rows, each with a small drawing: a dish with green discs, a flask of yeast,"
            " an arch-shaped curve, an S-shaped curve under a dashed line, three curves that part, dots that rise above"
            " a dashed line, and a cup with green discs.")
def chapter_map(c):
    path_map(c, STOPS, 5.0)
