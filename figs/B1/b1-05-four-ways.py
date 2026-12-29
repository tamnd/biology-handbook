"""B1, Chapter 5, fig:b1-05-four-ways (section 2). The table of energy and carbon with one microbe in each box."""

import numpy as np

from _b1_05 import GREEN, GREY, PALE, PURPLE, RUST, head, rod, say, tails, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.0
X = (0.98, 3.12, W - 0.02)
Y = (0.02, 1.28, 2.54)


def nostoc(c, x, y):
    t = np.linspace(0, 1, 13)
    for k, u in enumerate(t):
        p = (x - 0.62 + 1.24 * u, y + 0.10 * np.sin(5.4 * u))
        big = k == 8
        c.circle(p, 0.068 if big else 0.056, fill="white" if big else GREEN, color="ink", width=0.7)


def nitrosomonas(c, x, y):
    for u, v, a in ((-0.04, 0.08, 12), (0.10, -0.10, -8)):
        c.polygon(rod(x + u, y + v, 0.27, 0.145, a), fill=RUST, color="ink", width=0.8)
    say(c, x - 0.34, y, r"$\mathrm{NH_4^+}$", pos="left")
    say(c, x + 0.44, y, r"$\mathrm{NO_2^-}$", pos="right")
    c.arrow((x - 0.32, y), (x - 0.20, y), width=1.0)
    c.arrow((x + 0.28, y), (x + 0.42, y), width=1.0)


def rhodospirillum(c, x, y):
    u = np.linspace(0, 1, 60)
    p = np.stack([x - 0.42 + 0.84 * u, y + 0.085 * np.sin(2 * np.pi * 2.1 * u)], axis=1)
    c.polygon(sh.tube(p, 0.11 * np.clip(np.minimum(u, 1 - u) / 0.05, 0.05, 1) ** 0.5), fill=PURPLE, color="ink", width=0.8)
    for m in (1, -1):
        q = p[-1] if m > 0 else p[0]
        v = np.linspace(0, 1, 14)
        c.spline(np.stack([q[0] + m * 0.26 * v, q[1] + 0.03 * np.sin(9 * v)], axis=1), color="ink", width=0.8)


def coli(c, x, y):
    for m, u, a in ((1, -0.06, 158), (1, 0.12, 150), (-1, -0.06, 202), (-1, 0.12, 210)):
        tails(c, x + u, y + m * 0.08, a - 180, 0.34, n=1)
    c.polygon(rod(x + 0.05, y, 0.42, 0.18), fill=PALE, color="ink", width=0.8)
    say(c, x - 0.46, y, "sugar", pos="left")
    c.arrow((x - 0.42, y), (x - 0.20, y), width=1.0)
    say(c, x + 0.50, y, r"$\mathrm{CO_2}$", pos="right")
    c.arrow((x + 0.30, y), (x + 0.48, y), width=1.0)


@figure("b1-05-four-ways", size=(W, H), aspect="equal",
        alt="A table of two by two boxes. The columns are energy from light and energy from a reaction. The rows are carbon from carbon dioxide and carbon from "
            "organic matter. Light and carbon dioxide: a thread of round cells, Nostoc. Reaction and carbon dioxide: short rods, Nitrosomonas, ammonium to nitrite. "
            "Light and organic matter: a spiral cell, Rhodospirillum. Reaction and organic matter: a rod with tails, E. coli, sugar to carbon dioxide.")
def ways(c):
    c.view(0, W, 0, H)
    head(c, (X[0] + X[1]) / 2, 2.84, "energy")
    head(c, (X[1] + X[2]) / 2, 2.84, "energy")
    say(c, (X[0] + X[1]) / 2, 2.66, "from light")
    say(c, (X[1] + X[2]) / 2, 2.66, "from a reaction")
    for y, a, b in (((Y[1] + Y[2]) / 2, "carbon", ("from", r"$\mathrm{CO_2}$")), ((Y[0] + Y[1]) / 2, "carbon", ("from organic", "matter"))):
        head(c, 0.48, y + 0.19, a)
        say(c, 0.48, y, b[0])
        say(c, 0.48, y - 0.18, b[1])
    names = [["chemoheterotroph", "photoheterotroph"], ["chemolithotroph", "photoautotroph"]]
    draw = [[coli, rhodospirillum], [nitrosomonas, nostoc]]
    who = [["E. coli", "Rhodospirillum"], ["Nitrosomonas", "Nostoc"]]
    for r in (0, 1):
        for k in (0, 1):
            x0, x1, y0, y1 = X[k], X[k + 1], Y[r], Y[r + 1]
            c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="white", color="muted", width=0.9)
            head(c, (x0 + x1) / 2, y1 - 0.18, names[r][1 - k])
            draw[r][1 - k](c, (x0 + x1) / 2, (y0 + y1) / 2 + 0.01)
            say(c, (x0 + x1) / 2, y0 + 0.17, r"\textit{" + who[r][1 - k] + "}")
