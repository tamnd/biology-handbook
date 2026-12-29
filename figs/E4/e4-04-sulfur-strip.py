"""E4, Chapter 4, fig:e4-04-sulfur-strip (02-sulfur-remembers-the-air.md). The way of volcanic sulfur in old air and in air with
oxygen, after the account of Farquhar and co-workers (2000) and of Pavlov and Kasting (2002)."""

import numpy as np

from _e4_04 import BRASS, BRASS_EDGE, CODE, GAS, ROCK, ROCK_DARK, SEA, curve, drop, rect, ring8, say, w, wave  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.0
PANELS = 4           # one panel for each step of mech:e4-04-sulfur-signal
WIDE = 1.26
FOOT, TOP = 0.42, H - 0.06


def stage(c, x):
    """Air, sea and floor of one panel; x is its left edge."""
    c.polygon(rect(x, FOOT, x + WIDE, TOP), fill=tint("rna", 0.9), color=None)
    c.polygon(rect(x, FOOT, x + WIDE, FOOT + 0.86), fill=SEA, color=None)


def volcano(c, x):
    pts = curve([(x, FOOT + 1.02), (x + 0.12, FOOT + 1.22), (x + 0.24, FOOT + 1.42), (x + 0.36, FOOT + 1.42), (x + 0.5, FOOT + 1.14), (x + 0.66, FOOT + 0.86), (x + 0.9, FOOT + 0.42), (x + WIDE, FOOT + 0.26)], n=8)
    c.polygon(np.concatenate([pts, [(x + WIDE, FOOT), (x, FOOT)]]), fill=ROCK, color="ink", width=0.8)


def molecule(c, x, y):
    c.circle((x, y), 0.04, fill=BRASS, color=BRASS_EDGE, width=0.5, n=24)
    for s in (-1, 1):
        c.circle((x + 0.055 * s, y - 0.03), 0.03, fill="white", color="ink", width=0.5, n=20)


def floor(c, x, layers):
    y = FOOT
    c.polygon(rect(x, y, x + WIDE, y + 0.14), fill=ROCK_DARK, color="ink", width=0.6)
    y += 0.14
    for fill in layers:
        c.polygon(rect(x, y, x + WIDE, y + 0.17), fill=fill, color="ink", width=0.6)
        y += 0.17


@figure("e4-04-sulfur-strip", size=(W, H), aspect="equal",
        alt="Four panels. Panel a: a volcano gives out dots of sulfur dioxide, and wavy arrows of ultraviolet light come down to them. Panel b: some dots have become yellow rings with a plus"
            " sign, and some blue drops with a minus sign. Panel c: rings and drops lie in two separate deposits on the sea floor. Panel d: an ozone layer stops the wavy arrows, all sulfur is in"
            " drops with a zero, and one layer lies below.")
def strip(c):
    c.view(0, W, 0, H)
    xs = [0.04 + k * (WIDE + 0.058) for k in range(4)]
    for x in xs:
        stage(c, x)
    x = xs[0]
    volcano(c, x)
    for dx, dy in ((0.3, 1.56), (0.42, 1.72), (0.62, 1.66), (0.72, 1.86), (0.9, 1.78), (1.08, 1.92)):
        molecule(c, x + dx, FOOT + dy)
    for dx in (0.35, 0.68, 1.01):
        wave(c, (x + dx - 0.1, TOP - 0.03), (x + dx, FOOT + 2.02 + 0.04 * (dx > 0.5)), turns=4)
    x = xs[1]
    for dx, dy in ((0.22, 2.2), (0.42, 1.8), (0.2, 1.42)):
        ring8(c, x + dx, FOOT + dy, 0.085)
        say(c, x + dx + 0.2, FOOT + dy, "$+$")
    for dx, dy in ((0.88, 2.2), (0.72, 1.6), (0.92, 1.2)):
        drop(c, x + dx, FOOT + dy, 0.075)
        say(c, x + dx + 0.17, FOOT + dy, "$-$")
    floor(c, x, [])
    x = xs[2]
    ring8(c, x + 0.3, FOOT + 2.2, 0.085)
    drop(c, x + 0.92, FOOT + 2.2, 0.075)
    c.arrow((x + 0.3, FOOT + 2.04), (x + 0.3, FOOT + 0.52), width=1.2, color="#6E500B")
    c.arrow((x + 0.92, FOOT + 2.02), (x + 0.92, FOOT + 0.52), width=1.2, color="water")
    c.polygon(rect(x, FOOT, x + WIDE, FOOT + 0.14), fill=ROCK_DARK, color="ink", width=0.6)
    m = x + WIDE / 2
    c.polygon(rect(x, FOOT + 0.14, m, FOOT + 0.46), fill=BRASS, color="ink", width=0.6)
    c.polygon(rect(m, FOOT + 0.14, x + WIDE, FOOT + 0.46), fill=tint("water", 0.3), color="ink", width=0.6)
    say(c, (x + m) / 2, FOOT + 0.3, "$+$")
    say(c, (m + x + WIDE) / 2, FOOT + 0.3, "$-$")
    x = xs[3]
    oz = FOOT + 1.98
    c.polygon(rect(x, oz, x + WIDE, oz + 0.2), fill=GAS, color="plastid", width=0.6)
    say(c, x + WIDE / 2, oz + 0.1, "ozone")
    for dx in (0.35, 0.68, 1.01):
        wave(c, (x + dx - 0.05, TOP - 0.03), (x + dx, oz + 0.22), turns=3)
    for dx, dy in ((0.24, 1.6), (0.78, 1.66), (0.5, 1.22)):
        drop(c, x + dx, FOOT + dy, 0.075)
        say(c, x + dx + 0.17, FOOT + dy, "$0$")
    floor(c, x, [tint("water", 0.3)])
    say(c, x + WIDE / 2, FOOT + 0.225, "$0$")
    for x, a, b in zip(xs, ("(a)~light breaks", "(b)~two forms,", "(c)~two ways", "(d)~with oxygen,"), ("the gas", "$+$ and $-$", "down", "one form"), strict=True):
        c.polygon(rect(x, FOOT, x + WIDE, TOP), fill=None, color="ink", width=0.8)
        say(c, x + WIDE / 2, 0.29, [a, b])
