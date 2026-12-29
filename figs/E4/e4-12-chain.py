"""E4, Chapter 12, fig:e4-12-chain (05-water-without-oxygen.md). The six steps of mech:e4-12-chain, from a sheet of melt to a dead sea
floor. Sketches, not to scale."""

import numpy as np

from _e4_12 import AIR, DARK, MELT, ROCK, box, brachiopod, claraia, curve, layers, put, say, snail, thermometer, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import MAIN

PANELS = 6
W, H = w(1), 3.6
PW, PH, GAP = 1.655, 1.37, 0.14
COLD = tint("water", 0.45)
WARM = tint("energy", 0.78)


def wave(c, x0, x1, y, color="water", width=1.0):
    x = np.linspace(x0, x1, 40)
    c.path(np.stack([x, y + 0.012 * np.sin(x * 26)], axis=1), color=color, width=width)


def sheet(c, x0, x1, y, thick=0.1):
    c.polygon(sh.tube(curve([(x0, y), ((x0 + x1) / 2, y + 0.02), (x1, y)], 10), np.full(21, thick)), fill=MELT, color="ink", width=0.8)


def bubbles(c, pts, r=0.03):
    for k, (x, y) in enumerate(pts):
        c.circle((x, y), r * (0.8 + 0.2 * (k % 3)), fill="white", color="ink", width=0.6, n=18)


def melt(c, x, y):
    for k, f in enumerate((tint("muted", 0.8), tint("membrane", 0.75), tint("ink", 0.3), tint("muted", 0.7), tint("membrane", 0.82), tint("muted", 0.82))):
        box(c, x, y + k * 0.18, x + PW, y + (k + 1) * 0.18, f)
        c.segment((x, y + (k + 1) * 0.18), (x + PW, y + (k + 1) * 0.18), color="muted", width=0.5)
    box(c, x, y + 1.08, x + PW, y + PH, AIR)
    c.path([(x + 0.25, y), (x + 0.25, y + 0.68)], color="ink", width=6.0)
    c.path([(x + 0.25, y - 0.0), (x + 0.25, y + 0.66)], color=MELT, width=4.6)
    sheet(c, x + 0.2, x + 1.5, y + 0.66)
    for u in (0.55, 0.87, 1.19):
        c.arrow((x + u, y + 0.75), (x + u, y + 0.99), color="energy", width=1.2)
        c.arrow((x + u, y + 0.57), (x + u, y + 0.33), color="energy", width=1.2)


def gas(c, x, y):
    box(c, x, y, x + PW, y + 0.82, ROCK)
    for v in (0.2, 0.42, 0.62):
        c.segment((x, y + v), (x + PW, y + v), color="muted", width=0.5)
    box(c, x, y + 0.82, x + PW, y + PH, AIR)
    pipe = [(x + 0.79, y + 0.2), (x + 0.75, y + 0.55), (x + 0.68, y + 0.82), (x + 1.0, y + 0.82), (x + 0.93, y + 0.55), (x + 0.89, y + 0.2)]
    c.polygon(pipe, fill=tint("muted", 0.92), color="ink", width=0.7)
    sheet(c, x + 0.2, x + 1.47, y + 0.17)
    c.segment((x, y + 0.82), (x + 0.68, y + 0.82), color="ink", width=0.8)
    c.segment((x + 1.0, y + 0.82), (x + PW, y + 0.82), color="ink", width=0.8)
    bubbles(c, [(x + 0.84, y + 0.31), (x + 0.81, y + 0.44), (x + 0.87, y + 0.55), (x + 0.8, y + 0.67), (x + 0.88, y + 0.78), (x + 0.78, y + 0.92), (x + 0.92, y + 0.99),
                (x + 0.72, y + 1.05), (x + 1.05, y + 1.09)])


def warm(c, x, y):
    box(c, x, y, x + PW, y + PH, AIR)
    box(c, x, y, x + PW, y + 0.45, WARM)
    wave(c, x, x + PW, y + 0.45, "energy")
    c.circle((x + 1.45, y + 1.18), 0.1, fill=tint("rna", 0.45), color="rna", width=0.8, n=30)
    c.path([(x + 0.05, y + 0.92), (x + 1.2, y + 0.92)], color="muted", width=1.0, dash="dashed")
    c.arrow((x + 1.38, y + 1.09), (x + 1.02, y + 0.53), color="rna", width=1.4)
    for u in (0.5, 0.78):
        c.path(np.stack([x + u + 0.025 * np.sin(np.linspace(0, 10, 30)), np.linspace(y + 0.5, y + 0.82, 30)], axis=1), color="energy", width=1.1, arrow="->")
    c.path(curve([(x + 0.4, y + 0.98), (x + 0.32, y + 0.86), (x + 0.3, y + 0.6)], 8), color="energy", width=1.1, arrow="->")
    say(c, x + 0.6, y + 1.05, "gas")
    thermometer(c, x + 1.42, y + 0.14, 0.62, level=0.85)


def lid(c, x, y):
    box(c, x, y, x + PW, y + 0.55, COLD)
    box(c, x, y + 0.55, x + PW, y + 1.02, WARM)
    box(c, x, y + 1.02, x + PW, y + PH, AIR)
    wave(c, x, x + PW, y + 1.02, "energy")
    c.segment((x, y + 0.55), (x + PW, y + 0.55), color="ink", width=1.0, dash="dashed")
    c.arrow((x + 0.3, y + 1.14), (x + 0.3, y + 0.62), color="water", width=2.0)
    c.path([(x + 0.18, y + 0.58), (x + 0.42, y + 0.58)], color="ink", width=2.2)
    say(c, x + 0.4, y + 1.2, "oxygen", pos="right")
    say(c, x + 1.0, y + 0.78, "warm, light")
    say(c, x + 1.0, y + 0.27, "cold, heavy")


def algae(c, x, y):
    box(c, x, y, x + PW, y + 1.0, COLD)
    box(c, x, y + 1.0, x + PW, y + PH, AIR)
    wave(c, x, x + PW, y + 1.0)
    c.polygon(np.vstack([curve([(x, y + 1.16), (x + 0.3, y + 1.09), (x + 0.5, y + 0.95), (x + 0.62, y + 0.6), (x + 0.75, y)], 8), [(x, y)]]),
              fill=tint("membrane", 0.6), color="ink", width=0.8)
    c.path(curve([(x, y + 1.13), (x + 0.28, y + 1.05), (x + 0.5, y + 0.97)], 8), color="water", width=3.4)
    rs = np.random.RandomState(2)
    c.stipple(np.stack([rs.uniform(x + 0.62, x + PW - 0.04, 190), y + 0.97 - np.abs(rs.normal(0, 0.075, 190))], axis=1), 0.032, color="plastid", layer=MAIN)
    c.stipple(np.stack([rs.uniform(x + 0.85, x + PW - 0.05, 40), rs.uniform(y + 0.08, y + 0.72, 40)], axis=1), 0.026, color="ink", layer=MAIN)
    for u in (1.0, 1.4):
        c.arrow((x + u, y + 0.66), (x + u, y + 0.24), color="ink", width=0.9)


def floor(c, x, y):
    box(c, x, y, x + PW, y + PH, tint("water", 0.45))
    box(c, x, y, x + PW, y + 0.36, DARK)
    layers(c, x, x + PW, y, y + 0.36, 5, color="ink", width=0.4)
    c.segment((x, y + 0.36), (x + PW, y + 0.36), color="ink", width=0.8)
    for u, v, s, t in ((0.24, 0.42, 0.22, 165), (0.56, 0.37, 0.2, 200), (0.4, 0.2, 0.17, 20), (0.82, 0.22, 0.18, 175)):
        brachiopod(c, x + u, y + v, s, turn=t, fill="white")
    snail(c, x + 0.9, y + 0.36, 0.22, foot=False)
    claraia(c, x + 1.36, y + 0.46, 0.3, turn=-8, rays=0.25)


STEPS = [(melt, "(a)~melt bakes rock"), (gas, "(b)~gas rises"), (warm, "(c)~heat is held"), (lid, "(d)~a warm lid"), (algae, "(e)~algae and rot"), (floor, "(f)~no oxygen")]


@figure("e4-12-chain", size=(W, H), aspect="equal",
        alt="Six panels. (a) A sheet of melt between layers of rock with arrows of heat. (b) Gas rises through a pipe to the air. (c) The sun over the sea, "
            "heat that turns back at a layer of gas, and a thermometer. (d) Warm water on cold, with an arrow of oxygen that stops at the border. (e) A river "
            "enters the sea, algae grow at the top and dead bits sink. (f) A dark floor with empty shells and one flat shell.")
def chain(c):
    c.view(0, W, 0, H)
    for k, (draw, words) in enumerate(STEPS):
        x = 0.01 + (k % 3) * (PW + GAP)
        y = H - 0.27 - PH - (k // 3) * (PH + 0.41)
        draw(c, x, y)
        box(c, x, y, x + PW, y + PH, None, "ink", 0.9)
        say(c, x, y + PH + 0.14, words, pos="right")
