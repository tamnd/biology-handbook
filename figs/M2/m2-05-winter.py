"""M2, Chapter 5, fig:m2-05-winter. A crucian carp and a painted turtle spend the winter without oxygen under ice."""

from _m2_05 import GAS, carp, inch, lines, tint, turtle
from bhb.figlib import BACK, figure


@figure("m2-05-winter", size=(5.30, 2.95),
        alt="Two ponds under ice. (a) A crucian carp. Inside it a brown area is the liver with glycogen; an arrow"
            " leads from it to the muscle, and an arrow marked ethanol leaves the fish at the gills into the water."
            " (b) A painted turtle on the bottom, and a piece of its shell enlarged. An arrow marked lactate goes from"
            " the blood into the shell, and an arrow marked carbonate goes from the shell into the blood.")
def draw(c):
    inch(c)
    for x0, x1 in ((0.0, 2.58), (2.72, 5.30)):
        c.path([(x0, 0), (x1, 0), (x1, 2.05), (x0, 2.05)], closed=True, fill=tint("water", 0.84), color=None, layer=BACK)
        c.path([(x0, 2.05), (x1, 2.05), (x1, 2.27), (x0, 2.27)], closed=True, fill="white", color="water", width=0.9)
        for k in range(5):
            u = x0 + 0.25 + 0.5 * k
            c.path([(u, 2.10), (u + 0.12, 2.22)], color="water", width=0.7)
        c.path([(x0, 0), (x1, 0), (x1, 0.16), (x0, 0.10)], closed=True, fill=tint("membrane", 0.55), color=None)
    carp(c, (1.22, 1.08), 1.75, fill=tint("membrane", 0.72))
    c.spline([(1.62, 0.92), (1.50, 1.02), (1.28, 0.98), (1.14, 0.88), (1.32, 0.80), (1.54, 0.80)], closed=True, fill=tint("membrane", 0.25),
             color="ink", width=0.8)
    c.path([(1.34, 0.84), (1.34, 0.50)], color="muted", width=0.7)
    lines(c, (1.36, 0.47), "liver: glycogen", pos="below", gap=0)
    c.spline([(1.30, 1.00), (1.24, 1.12), (1.13, 1.14)], color="ink", width=1.3, arrow="->")
    lines(c, (0.91, 1.14), "muscle", pos="center")
    c.spline([(0.96, 1.25), (1.22, 1.34), (1.52, 1.26), (1.66, 1.32), (1.80, 1.66)], color=GAS, width=1.5, arrow="->")
    lines(c, (1.86, 1.72), "ethanol", pos="right", gap=0, color=GAS)
    lines(c, (0.08, 1.88), "crucian carp", pos="right", gap=0, color="muted")
    turtle(c, (3.32, 0.44), 1.02)
    lines(c, (2.80, 1.88), "painted turtle", pos="right", gap=0, color="muted")
    x0, x1, y0, ym, y1 = 4.02, 5.22, 0.66, 1.15, 1.88
    c.path([(x0, ym), (x1, ym), (x1, y1), (x0, y1)], closed=True, fill=tint("wall", 0.55), color=None)
    c.path([(x0, y0), (x1, y0), (x1, ym), (x0, ym)], closed=True, fill=tint("energy", 0.86), color=None)
    c.path([(x0, ym), (x1, ym)], color="ink", width=0.8)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=1.0)
    for y in (y0, y1):
        c.path([(3.33, 0.74), (x0, y)], color="muted", width=0.5)
    lines(c, (4.62, 1.77), "shell", pos="center")
    lines(c, (4.62, 0.75), "blood", pos="center")
    c.arrow((4.32, 0.98), (4.32, 1.38), color=GAS, width=1.6)
    lines(c, (4.32, 1.42), "lactate", pos="above", gap=0, color=GAS)
    c.arrow((4.88, 1.42), (4.88, 1.04), color="ink", width=1.6)
    lines(c, (4.88, 1.01), "carbonate", pos="below", gap=0)
    lines(c, (1.29, -0.10), "(a)~out through the gills", pos="below", gap=0)
    lines(c, (4.01, -0.10), "(b)~into the shell", pos="below", gap=0)
