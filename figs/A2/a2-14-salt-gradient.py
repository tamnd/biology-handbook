"""A2, Chapter 14, fig:a2-14-salt-gradient (section 4). The hairpin makes a store of salt, and the drain uses it or not.

Rounded values in mOsm/kg (ref openstaxreabsorption): 300 in the cortex, 1,200 at the tip, 100 at the end of the upward limb."""

import numpy as np
from _a2_14 import SALT, STRONG, WALL, WATER, box, dots, mix, say, slope, w

from bhb.figlib import figure

W, H = w(1), 3.45
TOP, BOT = 2.96, 0.42
AT = {300: 2.78, 600: 2.06, 900: 1.34, 1200: 0.62}
NAME = {300: "300", 600: "600", 900: "900", 1200: "1,200"}


def fluid(v):
    """The colour of a fluid of the strength v."""
    return mix("#FDF8DF", STRONG, min(1.0, max(0.0, (v - 60) / 1140)))


def grade(c, x, y0, y1, v0, v1, wide, n=36):
    """Fill the inside of an upright tube whose strength goes from v0 at y0 to v1 at y1."""
    for k in range(n):
        a, b = y0 + (y1 - y0) * k / n, y0 + (y1 - y0) * (k + 1) / n
        box(c, x - wide / 2, a - 0.003, x + wide / 2, b + 0.003, fluid(v0 + (v1 - v0) * (k + 0.5) / n), None)


@figure("a2-14-salt-gradient", size=(W, H), aspect="equal",
        alt="A hairpin tube and a drain in a block that gets darker from top to bottom. The numbers 300, 600, 900 and 1,200 stand at four depths. Panel a: water arrows leave the downward limb, and salt arrows leave the upward limb. Numbers in the tube: 300 at the entrance, 1,200 at the bend, 100 at the exit. "
            "Panel b: the same block with the drain, drawn twice. With open water doors the drain fluid rises from 300 to 1,200 and a thin stream leaves. With closed doors it stays below 100 and a wide stream leaves.")
def store(c):
    c.view(0, W, 0, H)
    # (a) the hairpin
    say(c, 0.02, H - 0.12, "(a)", pos="right", gap=0)
    slope(c, 0.02, 2.36, BOT, TOP)
    for v, y in AT.items():
        say(c, 0.08, y, NAME[v], pos="right", gap=0)
    xl, xr, wide, yb = 0.96, 1.46, 0.20, 0.86
    r = (xr - xl) / 2
    arc = [(xl + r - r * np.cos(v), yb - r * np.sin(v)) for v in np.linspace(0, np.pi, 30)]
    c.path([(xl, H - 0.30), (xl, yb), *arc, (xr, H - 0.30)], color=WALL, width=wide * 72)
    c.path([(xl, yb), *arc, (xr, yb)], color=fluid(1150), width=(wide - 0.026) * 72)
    grade(c, xl, yb, H - 0.30, 1150, 300, wide - 0.026)
    grade(c, xr, yb, H - 0.30, 1150, 100, wide - 0.026)
    c.path([(xr - wide / 2, 2.62), (xr - wide / 2, 1.70)], color=WALL, width=3.0)
    c.path([(xr + wide / 2, 2.62), (xr + wide / 2, 1.70)], color=WALL, width=3.0)
    for y in (2.42, 1.78, 1.14):
        c.arrow((xl - 0.02, y), (xl - 0.38, y), color=WATER, width=2.2)
    for y in (2.42, 2.00):
        c.arrow((xr + 0.02, y), (xr + 0.40, y), color=SALT, width=2.2)
    dots(c, [(xr + 0.50, 2.45), (xr + 0.57, 2.37), (xr + 0.50, 2.02), (xr + 0.58, 1.95), (xr + 0.55, 1.20), (xr + 0.42, 1.05), (xr + 0.66, 0.95), (xr + 0.50, 0.82), (xr + 0.68, 0.70), (xr + 0.36, 0.66), (xr + 0.74, 1.12)], SALT)
    c.arrow((xl, 3.06), (xl, 2.86), color="ink", width=1.4)
    c.arrow((xr, 2.86), (xr, 3.06), color="ink", width=1.4)
    say(c, xl - 0.14, 3.10, "300", pos="left", gap=0)
    say(c, xr + 0.14, 3.10, "100", pos="right", gap=0)
    say(c, (xl + xr) / 2, 0.24, "1,200 at the bend")
    say(c, 0.60, 2.62, "water")
    say(c, xr + 0.50, 2.66, "salt")
    # (b) the drain, twice
    say(c, 2.70, H - 0.12, "(b)", pos="right", gap=0)
    slope(c, 2.70, W - 0.03, BOT, TOP)
    for v, y in AT.items():
        say(c, 4.12, y, NAME[v])
    wide = 0.26
    for x, open_, words in ((3.36, True, "doors open"), (4.78, False, "doors shut")):
        say(c, x, H - 0.12, words)
        c.path([(x, H - 0.30), (x, BOT - 0.12)], color=WALL, width=wide * 72)
        grade(c, x, BOT - 0.12, H - 0.30, 1150 if open_ else 80, 250 if open_ else 80, wide - 0.026)
        if open_:
            for y in (2.42, 1.70, 0.98):
                for m in (-1, 1):
                    c.path([(x + m * wide / 2, y - 0.07), (x + m * wide / 2, y + 0.07)], color="white", width=2.6)
                    c.arrow((x + m * 0.04, y), (x + m * 0.42, y), color=WATER, width=2.2)
        else:
            for m in (-1, 1):
                c.path([(x + m * wide / 2, BOT + 0.02), (x + m * wide / 2, TOP - 0.02)], color=WALL, width=3.0)
        c.arrow((x, BOT - 0.10), (x, 0.06), color=WALL, width=1.4 if open_ else 5.0)
        say(c, x + (0.12 if open_ else -0.16), 0.17, "1,200" if open_ else "below 100", pos="right" if open_ else "left", gap=0)
