"""F7, Chapter 5, fig:f7-05-four-spins. Four spins of a broken liver cell and what lies in each pellet."""

import math

import numpy as np
from _f7_05 import CODE, GLASS, MUD, Tube, bean, head, inch, lines, say, scatter  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.tikz import MAIN

PANELS = 4
STEP, R = 1.07, 0.42
LIQUIDS = ("#D9B98F", "#E6CFAE", "#F0E1C8", "#F7EFDF", "#FBF7EC")


def nuclei(c, x, y, rng):
    for dx, dy in ((-0.17, 0.1), (0.17, 0.13), (0.01, -0.19)):
        c.circle((x + dx, y + dy), 0.155, fill=tint("dna", 0.75), color="dna", width=1.0)
        c.circle((x + dx + 0.04, y + dy + 0.03), 0.045, fill="dna", color=None)


def rods(c, x, y, rng):
    for dx, dy, turn in ((-0.18, 0.2, 20), (0.17, 0.15, -50), (-0.2, -0.05, 75), (0.05, -0.05, 15), (0.22, -0.16, 80), (-0.03, -0.27, -10)):
        c.spline(bean(x + dx, y + dy, 0.25, 0.1, turn), closed=True, fill=tint("energy", 0.72), color="energy", width=0.9)
        a = math.radians(turn)
        c.segment((x + dx - 0.07 * math.cos(a), y + dy - 0.07 * math.sin(a)), (x + dx + 0.07 * math.cos(a), y + dy + 0.07 * math.sin(a)), color="energy", width=0.7)


def sacs(c, x, y, rng):
    spots = scatter(rng, 15, lambda u, v: math.hypot(u - x, v - y) < R - 0.075, 0.125, (x - R, x + R, y - R, y + R))
    for k, (u, v) in enumerate(spots):
        if k % 3 == 0:
            c.spline(bean(u, v, 0.13, 0.075, 60 * k), closed=True, fill=tint("energy", 0.72), color="energy", width=0.8)
        elif k % 3 == 1:
            c.circle((u, v), 0.047, fill="signal", color="signal", width=0.8)
        else:
            c.circle((u, v), 0.047, fill="white", color="signal", width=1.0)


def rings(c, x, y, rng):
    spots = scatter(rng, 60, lambda u, v: math.hypot(u - x, v - y) < R - 0.045, 0.07, (x - R, x + R, y - R, y + R))
    for k, (u, v) in enumerate(spots):
        if k % 2:
            c.circle((u, v), 0.026, fill="white", color="membrane", width=0.8)
        else:
            c.circle((u, v), 0.0125, fill="rna", color=None)


SPINS = (("N", nuclei, "nuclei", 0.3), ("M", rods, "mitochondria", 0.24), ("L", sacs, "small sacs", 0.11),
         ("P", rings, "microsomes,|ribosomes", 0.18))


@figure(
    "f7-05-four-spins",
    size=(5.33, 3.55),
    alt=(
        "Four tubes in a row, joined by arrows. The pellet of N holds large nuclei, that of M long mitochondria, that of "
        "L small mitochondria and round sacs, and that of P tiny rings and dots. The liquid S is left. A wedge below gets "
        "thicker from about 1,000 to about 100,000 times gravity."
    ))
def spins(c):
    inch(c)
    rng = np.random.default_rng(7)
    low, high, w = 2.2, 1.0, 0.36
    middle = 1.42
    for k in range(5):
        x = 0.5 + STEP * k
        t = Tube(x, low, w, high, cone=0.4)
        t.fill(c, 0, 0.8, LIQUIDS[k + (k < 4) - (k == 4)] if k < 4 else LIQUIDS[4])
        if k < 4:
            name, draw, words, share = SPINS[k]
            t.fill(c, 0, share, MUD)
            t.draw(c)
            head(c, x - 0.33, low + 0.12, name)
            for s in (-1, 1):
                c.segment((x + s * t.half(share * 0.5), low + share * 0.5), (x + s * 0.3, middle + math.sqrt(R**2 - 0.09)), color="muted", width=0.7)
            c.circle((x, middle), R, fill="white", color="muted", width=1.0)
            draw(c, x, middle, rng)
            lines(c, (x, 0.8 if "|" in words else 0.88), words)
            c.spline([(x + 0.05, low + 0.7), (x + 0.12, low + 1.06), (x + 0.36, low + 1.2), (x + STEP - 0.24, low + 1.2), (x + STEP - 0.06, low + 1.1), (x + STEP, low + 0.86)], color="ink", width=1.0, arrow="->")
        else:
            t.draw(c)
            head(c, x, low - 0.16, "S")
            lines(c, (x, low - 0.5), "what is|dissolved")
    x0, x1, y = 0.1, 0.5 + 3 * STEP + 0.42, 0.42
    c.polygon([(x0, y - 0.012), (x1, y - 0.1), (x1, y + 0.1), (x0, y + 0.012)], fill=tint("muted", 0.35), color=None, width=0, layer=MAIN)
    say(c, x0, 0.18, "about 1,000", pos="right", gap=0)
    say(c, x1, 0.18, "about 100,000 times gravity", pos="left", gap=0)
