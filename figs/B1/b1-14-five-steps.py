"""B1, Chapter 14, fig:b1-14-five-steps (03-how-illness-by-microbes-begins.md). The five steps that a microbe must pass, and what the body sets against each."""

import numpy as np

from _b1_14 import SLIME, antibody, bar, box, cells, drop, microbe, oval, say, w
from bhb.figlib import figure, tint

PANELS = 5           # one panel for each step of mech:b1-14-five-steps
W, H = w(1), 1.82
Y0, Y1, Y2 = 0.44, 0.78, 1.00
DEFENCE = tint("protein", 0.72)


def arrive(c, x):
    for u, v, a in ((-0.24, 1.44, 25), (0.10, 1.54, -10), (0.26, 1.28, 40)):
        microbe(c, x + u, v, a)
    c.arrow((x - 0.05, 1.42), (x - 0.12, 1.06), width=1.1)


def hold(c, x):
    microbe(c, x - 0.26, Y1 + 0.13, 90)
    for u, v in ((-0.02, 1.38), (0.24, 1.26)):
        microbe(c, x + u, v, 5)
    c.arrow((x - 0.36, 1.58), (x + 0.38, 1.58), color="water", width=1.4)


def feed(c, x):
    for u, v, a in ((-0.24, 0.95, 15), (0.05, 0.92, -12), (-0.14, 1.11, -8), (0.16, 1.08, 18)):
        microbe(c, x + u, v, a)
    for u, v in ((-0.26, 1.50), (0.04, 1.42), (0.30, 1.52)):
        box(c, x + u - 0.075, v - 0.075, x + u + 0.075, v + 0.075, width=0.8)
        for k in (-0.025, 0.025):
            c.path([(x + u + k, v - 0.075), (x + u + k, v + 0.075)], color="ink", width=0.6)
        c.circle((x + u, v), 0.032, fill="ink", color=None)


def defence(c, x):
    c.polygon(oval(x - 0.12, 1.12, 0.30, 0.27), fill=DEFENCE, color="ink", width=0.9)
    c.polygon(oval(x - 0.25, 1.17, 0.09, 0.12), fill=tint("protein", 0.40), color=None)
    c.polygon(oval(x - 0.02, 1.08, 0.17, 0.10, angle=20), fill="white", color="ink", width=0.6)
    microbe(c, x - 0.02, 1.08, 20, 0.24, 0.10)
    microbe(c, x + 0.28, 1.47, 35)
    for u, v, a in ((0.105, 1.55, -125 + 180 + 180), (0.29, 1.66, 180), (0.42, 1.36, 45)):
        antibody(c, x + u, v, a, 0.12)


def leave(c, x):
    microbe(c, x - 0.26, 1.10, 60)
    drop(c, x - 0.12, 1.40, 0.13, fill=tint("water", 0.55))
    microbe(c, x - 0.12, 1.40, 20, 0.16, 0.07)
    c.arrow((x + 0.05, 1.42), (x + 0.24, 1.42), width=1.2)
    bar(c, x + 0.32, 1.38, 0.62, 0.07)


@figure("b1-14-five-steps", size=(W, H), aspect="equal",
        alt="Five panels in a row show a sheet of body cells with a layer of slime on top. a: three red rods arrive, and the slime and the closed sheet hold them off. b: one rod "
            "holds on to a cell while the flow carries the others away. c: the rods are now four, and small dark dots of iron are locked in cages. d: a large round defence cell "
            "swallows a rod, and Y-shaped antibodies sit on another. e: rods leave with a drop towards the outside, and a bar blocks the way.")
def five(c):
    c.view(0, W, 0, H)
    d = W / 5
    items = [("a", "arrive", arrive), ("b", "hold on", hold), ("c", "feed", feed), ("d", "the defence", defence), ("e", "leave", leave)]
    for k, (letter, words, draw) in enumerate(items):
        x0, x1 = k * d + 0.03, (k + 1) * d - 0.03
        x = (x0 + x1) / 2
        box(c, x0, Y0, x1, H - 0.02, fill="white", color=None)
        wave = [(u, Y2 + 0.014 * np.sin(30 * u)) for u in np.linspace(x0, x1, 24)]
        c.polygon([(x0, Y1), (x1, Y1), *wave[::-1]], fill=SLIME, color=None)
        cells(c, x0, x1, Y0, Y1, 4)
        box(c, x0, Y0, x1, H - 0.02, fill=None, color="muted", width=0.8)
        draw(c, x)
        say(c, x, 0.27, r"\textbf{" + letter + "}")
        say(c, x, 0.10, words)
