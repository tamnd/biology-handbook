"""G2, Chapter 1, fig:g2-01-blender-strip (section 3). The blender experiment in four steps."""

import numpy as np

from _g2_01 import CELL, WATER, head, coat, inch, phage, put, rod_cell, say, tube, w
from bhb.figlib import figure

W, H = w(1), 2.62
PW = W / 4


def cell(c, x, y, inside=0):
    rod_cell(c, x, y, 0.98, 0.52)
    for k in range(inside):
        q = put(x - 0.30 + 0.30 * k, y - 0.02, 0.30)
        c.spline(q([(-0.35, 0.65), (-0.25, 0.25), (0.15, 0.35), (0.20, 0.0), (-0.25, 0.0), (-0.30, -0.35), (0.25, -0.30), (0.42, 0.05)]), color="dna", width=1.5, cap="round")


@figure("g2-01-blender-strip", size=(W, H), aspect="equal",
        alt="Four panels in a row. 1, stick: phages with a marked coat and marked DNA sit with their tails on a bacterium. 2, enter: the DNA has passed through the tail into the cell and the empty "
            "coats sit outside. 3, blend: a turning blade, and the empty coats are torn off and float in the fluid. 4, spin: a centrifuge tube with the bacteria as a pellet at the bottom, which holds "
            "most of the phosphorus, and the fluid above with the coats, which holds most of the sulfur.")
def strip(c):
    inch(c, W, H)
    for k, name in enumerate(("1  stick", "2  enter", "3  blend", "4  spin")):
        x = PW * (k + 0.5)
        head(c, x, H - 0.12, name)
        if k:
            c.path([(PW * k, 0.05), (PW * k, H - 0.05)], color="light", width=0.6)
    top, s, y = 1.31, 0.40, 1.05
    # 1 and 2
    for k in (0, 1):
        x = PW * (k + 0.5)
        cell(c, x, y, inside=3 if k else 0)
        for d in (-0.30, 0.02, 0.34):
            phage(c, x + d * 1.02, top + (0.0 if abs(d) < 0.1 else -0.015), s, full=not k, legs=True, spread=0.46, dna_width=1.0)
    x = PW * 0.5
    say(c, x, 0.50, r"coat with ${}^{35}$S")
    say(c, x, 0.28, r"DNA with ${}^{32}$P")
    x = PW * 1.5
    say(c, x, 0.50, "the DNA goes in,")
    say(c, x, 0.28, "the coats stay out")
    # 3
    x = PW * 2.5
    cell(c, x, y, inside=3)
    for a, b, g in ((-0.36, 1.50, 75), (0.36, 1.52, -100), (0.38, 2.06, 35), (-0.38, 2.06, -40)):
        coat(c, x + a, b, 0.29, g)
    c.path([(x, 2.36), (x, 1.80)], color="ink", width=2.2)
    for m in (-1, 1):
        c.path([(x, 1.80), (x + m * 0.24, 1.86), (x + m * 0.30, 1.79), (x + m * 0.22, 1.76)], closed=True, fill="muted", color="ink", width=0.7)
    say(c, x, 0.28, "the coats come off")
    # 4
    x = PW * 3.5
    tube(c, x, 0.76, 0.60, 1.56, 0.88, fill=WATER, tip="cone")
    for a, b, g in ((-0.13, 1.96, 20), (0.12, 1.92, 150), (-0.08, 1.70, 80), (0.15, 1.66, -30), (0.02, 1.48, 100)):
        coat(c, x + a, b, 0.14, g, 0.6)
    for a, b, g in ((0, 1.05, 0), (-0.045, 1.13, 10), (0.055, 1.14, -10), (0.0, 1.21, 5), (-0.09, 1.22, 70), (0.095, 1.23, 110), (-0.03, 1.29, 0), (0.06, 1.30, 20)):
        c.path(put(x + a * 1.1, b - 0.21, 1.0, g)(np.array([(0.05 * np.cos(t) + (0.02 if np.cos(t) > 0 else -0.02), 0.032 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 24, endpoint=False)])), closed=True, fill=CELL, color="ink", width=0.5)
    say(c, x, 0.50, r"fluid: most ${}^{35}$S")
    say(c, x, 0.28, r"cells: most ${}^{32}$P")
