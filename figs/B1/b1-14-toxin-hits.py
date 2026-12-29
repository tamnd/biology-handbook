"""B1, Chapter 14, fig:b1-14-toxin-hits (04-harm-from-the-microbe-and-from-the-body.md). Three toxins, each on the one part that it hits."""

import numpy as np

from _b1_14 import BODY, GREY, PALE, RED, drop, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.32
EDGES = [(0.02, 1.72), (1.80, 3.50), (3.58, W - 0.02)]
CELL = tint("rna", 0.86)


def toxin(c, x, y, s=0.11, angle=0.0):
    """A toxin: a red wedge with a notch."""
    c.polygon(sh.place(np.array([(-1, -0.8), (1, -0.8), (0.75, 0.9), (0, 0.35), (-0.75, 0.9)]) * s, (x, y), angle), fill=RED, color="ink", width=0.8)


def proteins(c, x):
    c.polygon(oval(x, 1.32, 0.74, 0.76), fill=CELL, color="ink", width=1.1)
    c.polygon(oval(x + 0.44, 1.68, 0.16, 0.17), fill=tint("rna", 0.62), color="ink", width=0.8)
    c.path([(x - 0.56, 1.40), (x + 0.62, 1.40)], color="ink", width=1.4)
    c.polygon(oval(x + 0.06, 1.51, 0.25, 0.17), fill=GREY, color="ink", width=0.9)
    c.polygon(oval(x + 0.06, 1.30, 0.20, 0.10), fill=PALE, color="ink", width=0.9)
    for u, v in ((-0.16, 1.70), (-0.25, 1.76), (-0.35, 1.77)):
        c.circle((x + u, v), 0.045, fill="white", color="ink", width=0.8)
    toxin(c, x + 0.10, 1.77, 0.12, 180)
    c.path([(x + 0.04, 0.99), (x + 0.06, 1.17)], color="ink", width=0.6)
    say(c, x, 0.89, "protein maker")


def switch(c, x):
    c.path([(x - 0.42, 0.60), (x - 0.42, 1.52)], color="ink", width=1.1)
    u = np.linspace(0, 1, 90)
    top = np.stack([x - 0.42 + 0.84 * u, 1.52 + 0.035 * (1 - np.cos(2 * np.pi * 9 * u))], axis=1)
    c.polygon([(x - 0.42, 0.60), *top, (x + 0.42, 0.60)], fill=CELL, color="ink", width=1.1)
    c.polygon(oval(x + 0.20, 0.78, 0.15, 0.12), fill=tint("rna", 0.62), color="ink", width=0.8)
    # the switch: a lever pushed to the right, and the toxin that keeps it there
    c.rounded_rect(x - 0.32, 1.02, x + 0.02, 1.16, 0.04, fill="white", color="ink", width=0.9)
    c.path([(x - 0.15, 1.10), (x - 0.04, 1.34)], color="ink", width=2.2)
    c.circle((x - 0.04, 1.34), 0.05, fill="ink", color=None)
    toxin(c, x + 0.13, 1.33, 0.11, 90)
    for a, b in ((-0.52, 1.82), (-0.28, 1.76), (-0.08, 1.92), (0.12, 1.74), (0.32, 1.90), (0.54, 1.76), (-0.36, 1.98), (0.50, 2.02), (0.10, 2.04)):
        drop(c, x + a, b, 0.045)


def nerve(c, x):
    end = sh.spline([(x - 0.16, 2.24), (x - 0.15, 1.92), (x - 0.42, 1.66), (x - 0.40, 1.38), (x, 1.30), (x + 0.40, 1.38), (x + 0.42, 1.66), (x + 0.15, 1.92), (x + 0.16, 2.24)], 8)
    c.polygon(end, fill=tint("water", 0.84), color="ink", width=1.1)
    for u, v in ((-0.24, 1.66), (0.02, 1.74), (0.26, 1.66), (-0.10, 1.86)):
        c.circle((x + u, v), 0.075, fill="white", color="ink", width=0.8)
        for a, b in ((-0.025, 0.02), (0.025, 0.015), (0, -0.03)):
            c.circle((x + u + a, v + b), 0.015, fill="ink", color=None)
    toxin(c, x - 0.10, 1.46, 0.11)
    toxin(c, x + 0.18, 1.47, 0.11)
    c.polygon(np.vstack([sh.spline([(x - 0.72, 0.98), (x - 0.35, 1.13), (x, 1.17), (x + 0.35, 1.13), (x + 0.72, 0.98)], 8), [(x + 0.72, 0.60), (x - 0.72, 0.60)]]), fill=BODY, color="ink", width=1.1)
    say(c, x, 0.84, "next nerve cell")


@figure("b1-14-toxin-hits", size=(W, H), aspect="equal",
        alt="Three drawings side by side. a: a cell where a small red toxin sits on the machinery that makes proteins, and the chain of a new protein is cut short. The words below are: "
            "no new proteins. b: a cell of the gut wall where a toxin holds a switch in the on position, and blue drops of water stream out of the cell. The words below are: a switch "
            "held on. c: the end of a nerve beside another nerve cell, where a toxin blocks the small sacs that carry the signal for rest. The words below are: no signal to rest.")
def hits(c):
    c.view(0, W, 0, H)
    for (x0, x1), letter, words, draw in zip(EDGES, "abc", ("no new proteins", "a switch held on", "no signal to rest"), (proteins, switch, nerve), strict=True):
        x = (x0 + x1) / 2
        draw(c, x)
        say(c, x, 0.34, r"\textbf{" + letter + "}")
        say(c, x, 0.14, words)
