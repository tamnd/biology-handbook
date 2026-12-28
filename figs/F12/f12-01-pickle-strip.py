"""F12, Chapter 1, fig:f12-01-pickle-strip (05-salt-acid-and-no-air.md). A jar of cabbage on four days, with the bacteria of each day."""

import numpy as np

from _f12_01 import FAINT, GREEN, MID, OLIVE, chain, jar, leaves, oval, rod, say, view, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.20
PW = W / 4
R = 0.52
#        the day, the leaves, chains of round cells, rods, bubbles of gas in the jar
DAYS = [("(a)~day 1", GREEN, 15, 0, 0), ("(b)~day 3", MID, 10, 3, 11), ("(c)~day 7", OLIVE, 1, 21, 3), ("(d)~day 14", OLIVE, 0, 22, 0)]


@figure("f12-01-pickle-strip", size=(W, H), aspect="equal",
        alt="Four panels, each with a jar of leaves under brine and a round view of the bacteria in it. Panel a, day 1: green leaves; many pairs and short chains of round "
            "cells. Panel b, day 3: paler leaves and gas bubbles; round cells and a few rods. Panel c, day 7: olive leaves; mostly rods. Panel d, day 14: olive leaves; only "
            "rods. An arrow below points to the right: more and more sour.")
def pickle_strip(c):
    c.view(0, W, 0, H)
    for i, (name, colour, rounds, rods, gas) in enumerate(DAYS):
        x = PW * (i + 0.5)
        say(c, x, H - 0.12, name)
        y0 = 1.92
        jar(c, x, y0, 0.78, 0.98, 0.80, FAINT)
        leaves(c, x, y0, 0.78, 0.98, colour)
        rs = sh.rng("gas", i)
        for k in range(gas):
            v = 0.12 + 0.66 * (k + 0.5) / gas
            c.polygon(oval(x + rs.uniform(-0.31, 0.31), y0 + v, 0.024), fill="white", color="ink", width=0.6)
        vy = 1.16
        view(c, x, vy, R)
        taken = []

        def spot(gap, edge):
            for _ in range(20000):
                p = rs.uniform(-R, R, 2)
                if np.hypot(*p) < R - edge and all(np.hypot(*(p - q)) > gap + d for q, d in taken):
                    taken.append((p, gap))
                    return p
            raise ValueError("no place left")

        for k in range(rounds):
            n = 2 + k % 3
            p = spot(0.058 + 0.008 * n, 0.09 + 0.008 * n)
            chain(c, x + p[0], vy + p[1], n, 0.024, rs.uniform(0, 180))
        for _ in range(rods):
            p = spot(0.068, 0.08)
            rod(c, x + p[0], vy + p[1], 0.125, rs.uniform(0, 180), 0.042)
    c.arrow((0.14, 0.42), (W - 0.14, 0.42), color="ink", width=1.8)
    say(c, W / 2, 0.20, "more and more sour")
