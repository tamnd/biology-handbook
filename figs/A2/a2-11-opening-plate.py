"""A2, Chapter 11, fig:a2-11-opening-plate (index.md). The table at Messina, at the end of 1882."""

import numpy as np

from _a2_11 import CLEAR, closed, draw_larva, line, oval, thorn, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.40
WOOD = tint("membrane", 0.55)
BRASS = tint("rna", 0.45)
T = 1.12          # the back edge of the table


def window(c):
    x0, x1, y0, y1 = 0.95, 4.30, 1.30, H - 0.06
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint("rna", 0.80), color=None)
    c.polygon([(x0, 1.86), (x1, 1.86), (x1, 2.45), (x0, 2.45)], fill=tint("rna", 0.62), color=None)
    c.circle((2.72, 2.02), 0.17, fill=tint("rna", 0.30), color=None)
    hill = sh.spline([(2.95, 1.86), (3.25, 2.02), (3.52, 2.30), (3.78, 2.40), (4.05, 2.24), (4.30, 2.16)], 10)
    c.polygon(np.vstack([hill, [(4.30, 1.86)]]), fill=tint("dna", 0.55), color="ink", width=0.8)
    c.polygon([(x0, y0), (x1, y0), (x1, 1.90), (x0, 1.90)], fill=tint("water", 0.55), color=None)
    c.segment((x0, 1.90), (x1, 1.90), color="ink", width=0.8)
    for k in range(9):
        u, v = 1.10 + 0.61 * (k * 5 % 9) * 0.6, 1.40 + 0.052 * k
        line(c, (u, v), (u + 0.10, v + 0.02), (u + 0.22, v), color="white", width=1.2)
    c.polygon([(1.42, 1.96), (1.66, 1.96), (1.60, 1.90), (1.48, 1.90)], fill="ink", color=None)
    c.polygon([(1.53, 1.98), (1.53, 2.24), (1.68, 2.00)], fill="white", color="ink", width=0.7)
    for a, b in (((x0, y0), (x0, y1)), ((x1, y0), (x1, y1)), ((x0, y1), (x1, y1))):
        c.segment(a, b, color="ink", width=1.0)
    # the sill and the two open wings
    for x, m in ((x0, -1), (x1, 1)):
        q = [(x, y0), (x + m * 0.42, y0 - 0.12), (x + m * 0.42, y1), (x, y1)]
        c.polygon(q, fill=tint("water", 0.90), color="ink", width=1.6)
        c.segment((x, (y0 + y1) / 2), (x + m * 0.42, (y0 + y1) / 2 - 0.05), color="ink", width=1.2)
    c.polygon([(x0 - 0.06, y0 - 0.09), (x1 + 0.06, y0 - 0.09), (x1 + 0.06, y0), (x0 - 0.06, y0)], fill=WOOD, color="ink", width=0.8)


def lamp(c, x, y):
    for r, k in ((0.50, 0.90), (0.35, 0.78)):
        c.circle((x, y + 0.72), r, fill=tint("rna", k), color=None)
    c.polygon(closed([(x - 0.26, y), (x, y - 0.03), (x + 0.26, y), (x + 0.10, y + 0.10), (x + 0.20, y + 0.24), (x + 0.10, y + 0.38), (x - 0.10, y + 0.38), (x - 0.20, y + 0.24), (x - 0.10, y + 0.10)]), fill=BRASS, color="ink", width=1.0)
    c.polygon([(x - 0.09, y + 0.38), (x + 0.09, y + 0.38), (x + 0.12, y + 0.46), (x - 0.12, y + 0.46)], fill=BRASS, color="ink", width=1.0)
    c.polygon(closed([(x, y + 0.86), (x + 0.055, y + 0.66), (x + 0.035, y + 0.52), (x - 0.035, y + 0.52), (x - 0.055, y + 0.66)]), fill=tint("rna", 0.15), color=None)
    q = sh.spline([(0.09, 0.46), (0.17, 0.64), (0.10, 0.92), (0.07, 1.22)], 8)
    c.polygon(np.vstack([q + [x, y], (q * [-1, 1])[::-1] + [x, y]]), fill=None, color="ink", width=1.0)


def microscope(c, x, y):
    c.polygon(closed([(x - 0.42, y), (x - 0.30, y + 0.09), (x + 0.34, y + 0.09), (x + 0.42, y), (x, y - 0.05)]), fill=BRASS, color="ink", width=1.1)
    c.polygon(sh.tube(sh.spline([(x + 0.24, y + 0.08), (x + 0.36, y + 0.45), (x + 0.33, y + 0.86), (x + 0.06, y + 1.02)], 10), 0.11), fill=BRASS, color="ink", width=1.1)
    c.polygon([(x - 0.34, y + 0.43), (x + 0.34, y + 0.43), (x + 0.34, y + 0.50), (x - 0.34, y + 0.50)], fill=tint("ink", 0.35), color="ink", width=1.0)
    c.polygon(oval(x - 0.04, y + 0.25, 0.13, 0.055, 25), fill="white", color="ink", width=1.0)
    c.segment((x + 0.08, y + 0.28), (x + 0.30, y + 0.30), color="ink", width=1.6)
    for a, b, h0, h1 in ((0.04, 0.05, 0.54, 0.68), (0.095, 0.095, 0.68, 1.42), (0.12, 0.12, 0.98, 1.10), (0.12, 0.12, 1.42, 1.50)):
        c.polygon([(x - 0.06 - a, y + h0), (x - 0.06 + a, y + h0), (x - 0.06 + b, y + h1), (x - 0.06 - b, y + h1)], fill=BRASS, color="ink", width=1.0)
    c.circle((x + 0.335, y + 0.62), 0.085, fill=BRASS, color="ink", width=1.1)


def dish(c, x, y):
    a, b, h = 0.98, 0.32, 0.20
    t = np.linspace(np.pi, 2 * np.pi, 40)
    front = np.stack([x + a * np.cos(t), y - h + b * np.sin(t)], 1)
    c.polygon(np.vstack([[(x - a, y)], front, [(x + a, y)]]), fill=tint("water", 0.70), color=None)
    c.spline([(x - a, y)] + list(front[::3]) + [(x + a, y)], color="ink", width=1.1)
    c.spline(list(oval(x, y, a, b)), closed=True, fill=CLEAR, color="ink", width=1.1)
    c.spline(list(oval(x, y - 0.015, a - 0.06, b - 0.045)), closed=True, fill=tint("water", 0.80), color="water", width=0.7)
    for u, v, g in ((-0.62, 0.02, 20), (-0.22, 0.10, -35), (0.20, -0.10, 10), (0.38, 0.13, 50), (0.68, 0.00, -15)):
        draw_larva(c, x + u, y + v - 0.01, 0.15, g, width=0.7)


def tree(c, x, y):
    c.polygon([(x - 0.17, y), (x + 0.17, y), (x + 0.23, y + 0.34), (x - 0.23, y + 0.34)], fill=tint("rna", 0.35), color="ink", width=1.1)
    c.polygon([(x - 0.26, y + 0.34), (x + 0.26, y + 0.34), (x + 0.26, y + 0.42), (x - 0.26, y + 0.42)], fill=tint("rna", 0.35), color="ink", width=1.1)
    line(c, (x, y + 0.42), (x + 0.02, y + 0.80), (x, y + 1.10), color="membrane", width=3.4)
    rs = sh.rng("tree at Messina")
    for k, (u, v) in enumerate([(0.0, 1.62), (-0.18, 1.48), (0.18, 1.46), (-0.30, 1.28), (0.30, 1.24), (0.0, 1.36), (-0.34, 1.06), (0.34, 1.02), (-0.13, 1.14), (0.14, 1.12), (0.0, 0.94), (-0.20, 0.88), (0.20, 0.86)]):
        c.polygon(sh.place(sh.blob(0.17, 0.12, rough=0.10, rs=rs, n=24), (x + u, y + v), float(rs.rand() * 60 - 30)), fill=tint("plastid", 0.42 + 0.12 * (k % 3)), color="plastid", width=0.7)


def twig(c, x, y):
    p = sh.spline([(x, y), (x + 0.45, y + 0.07), (x + 0.90, y + 0.02), (x + 1.32, y + 0.10)], 10)
    for u, v, g in ((x + 0.30, y + 0.27, 254), (x + 0.68, y + 0.24, 258), (x + 1.06, y + 0.24, 250)):
        thorn(c, u, v, 0.21, g, 0.13)
    c.spline(list(p[::5]), color="ink", width=5.0, cap="round")
    c.spline(list(p[::5]), color=tint("plastid", 0.25), width=3.6, cap="round")
    for u, v, g in ((x + 0.52, y - 0.03, -40), (x + 1.34, y + 0.17, 40)):
        q = sh.place(closed([(0, 0), (0.09, 0.07), (0.22, 0.05), (0.30, 0), (0.22, -0.05), (0.09, -0.07)]), (u, v), g)
        c.polygon(q, fill=tint("plastid", 0.45), color="plastid", width=0.9)


@figure("a2-11-opening-plate", size=(W, H), aspect="equal",
        alt="A table before an open window with the sea and a hill behind it. On the table stands a brass microscope. Beside it is a glass dish with sea water, in which five small clear larvae with "
            "wavy arms float. On the right a small tree in a pot, a twig with three rose thorns, and a needle. It is evening, and a lamp burns.")
def plate(c):
    c.view(0, W, 0, H)
    window(c)
    c.polygon([(0.0, 0.16), (W, 0.16), (W - 0.18, T), (0.18, T)], fill=WOOD, color="ink", width=1.1)
    c.polygon([(0.0, 0.02), (W, 0.02), (W, 0.16), (0.0, 0.16)], fill=tint("membrane", 0.40), color="ink", width=1.1)
    lamp(c, 0.50, 0.98)
    microscope(c, 1.32, 0.72)
    dish(c, 2.86, 0.80)
    tree(c, 4.62, 0.80)
    twig(c, 3.62, 0.34)
    c.segment((1.02, 0.30), (1.72, 0.37), color="ink", width=1.4)
    c.polygon(oval(1.74, 0.372, 0.05, 0.022, 5), fill="white", color="ink", width=1.0)
