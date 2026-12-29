"""M1, Chapter 12, fig:m1-12-burst. The burst of chymotrypsin with nitrophenyl acetate: a fast jump of the size of the
enzyme, then a slow straight line; and the two steps that explain it."""

import math

from _m1_12 import ENZ, SUB, Graph, inch
from bhb.figlib import BACK, figure, tint

YELLOW = "series2"
E0, FAST, SLOW = 20.0, 3.0, 0.6  # micromoles per litre; per second; micromoles per litre in a second


def product(t):
    return E0 * (1 - math.exp(-FAST * t)) + SLOW * t


def yellow(c, x, y, r=0.10):
    """Nitrophenol, as a hexagon."""
    c.path([(x + r * math.sin(k * math.pi / 3), y + r * math.cos(k * math.pi / 3)) for k in range(6)], closed=True,
           color=YELLOW, fill=tint(YELLOW, 0.5), width=1.0)


def acetyl(c, x, y):
    c.circle((x, y), 0.085, fill=tint(SUB, 0.4), color=SUB, width=0.9)


def enzyme(c, x, y):
    """The enzyme as a round body with a notch at the top."""
    c.spline([(x - 0.27, y + 0.10), (x - 0.12, y + 0.20), (x - 0.06, y + 0.05), (x + 0.06, y + 0.05),
              (x + 0.12, y + 0.20), (x + 0.27, y + 0.10), (x + 0.22, y - 0.18), (x, y - 0.24), (x - 0.22, y - 0.18)],
             closed=True, color=ENZ, width=0.9, fill=tint(ENZ, 0.7))


@figure("m1-12-burst", size=(5.29, 2.5), panels=2,
        alt="Panel a: a graph of nitrophenol against time from 0 to 20 seconds. The curve rises steeply to about 20"
            " micromoles per litre, then climbs in a straight line to 32. A dashed line carries the straight part"
            " back to 20 at time zero, and a bracket marks this height as the burst. Panel b: in the fast step the"
            " acetyl group moves to the enzyme and yellow nitrophenol leaves. In the slow step water comes and"
            " acetate leaves, and the enzyme is free again.")
def draw(a, b):
    inch(a)
    g = Graph(a, 1.95, 1.45, (0, 20), (0, 35), xticks=[0, 5, 10, 15, 20], yticks=[0, 10, 20, 30], xlabel="time (s)",
              ylabel="nitrophenol (µmol/L)")
    ts = [i * 0.03 for i in range(100)] + [3 + i * 0.5 for i in range(35)]
    a.path([g(0, E0), g(7, E0 + 7 * SLOW)], color="muted", width=1.1, dash="dashed")
    a.path([g(t, product(t)) for t in ts], color=YELLOW, width=1.8)
    a.path([g(1.9, 0.4), g(1.9, E0 - 0.6)], color="ink", width=0.9, arrow="<->")
    a.text(g(2.5, 5), "the burst", pos="right", size="small", gap=1)
    a.text(g(13.5, 24.5), "slow and straight", pos="below", size="small", gap=0)
    a.caption = "a jump, then a line"

    inch(b)
    left, right, y = 0.34, 2.06, 0.92
    enzyme(b, left, y)
    enzyme(b, right, y)
    acetyl(b, right, y + 0.17)
    b.spline([(0.58, 1.20), (0.84, 1.28), (1.20, 1.31), (1.56, 1.28), (1.82, 1.20)], color="ink", width=1.8, arrow="->")
    b.spline([(1.82, 0.62), (1.56, 0.54), (1.20, 0.51), (0.84, 0.54), (0.58, 0.62)], color="ink", width=0.9, arrow="->")
    b.text((1.20, 1.28), "fast", pos="below", size="small", gap=2)
    b.text((1.20, 0.55), "slow", pos="above", size="small", gap=2)
    b.path([(0.42, 1.68), (0.60, 1.68)], color="ink", width=1.4, layer=BACK)
    acetyl(b, 0.42, 1.68)
    yellow(b, 0.62, 1.68)
    b.text((0.52, 1.80), "ester", pos="above", size="small", gap=0)
    b.spline([(0.60, 1.55), (0.72, 1.38), (0.90, 1.30)], color="muted", width=1.0)
    b.spline([(1.46, 1.32), (1.66, 1.39), (1.80, 1.54)], color="muted", width=1.0, arrow="->")
    yellow(b, 1.88, 1.68)
    b.text((1.88, 1.80), "nitrophenol", pos="above", size="small", gap=0)
    b.spline([(1.82, 0.28), (1.70, 0.42), (1.50, 0.52)], color="muted", width=1.0)
    b.label((1.88, 0.17), r"\mathrm{H_2O}", pos="center")
    b.spline([(0.92, 0.51), (0.72, 0.42), (0.60, 0.30)], color="muted", width=1.0, arrow="->")
    acetyl(b, 0.52, 0.19)
    b.text((0.52, 0.10), "acetate", pos="below", size="small", gap=1)
    b.caption = "two steps"
