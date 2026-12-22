"""C1, Chapter 13, fig:summary-cycle. The whole chapter on one loop, for self-testing with the labels covered. A
growing cell at G1, a chromosome becoming a joined X at S, a check mark at G2, and M broken into five small panels
across the top. A pinch at the end splits the cell in two, each starting a new G1. The three checkpoint gates are
marked in the rust-red accent. A drawing of our own, schematic, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_13 import CHROMO, ENVELOPE, FOLLOW, chromo_rod, chromo_x, polar

CODE = "C1"

O = (0, 0)
R = 2.1


def grow(c, cen):
    x, y = cen
    c.circle((x - 0.3, y), 0.16, color=ENVELOPE, width=1.0, fill=tint(ENVELOPE, 0.85))
    c.arrow((x - 0.08, y), (x + 0.02, y), color="muted", width=0.8)
    c.circle((x + 0.32, y), 0.26, color=ENVELOPE, width=1.0, fill=tint(ENVELOPE, 0.85))


def sphase(c, cen):
    x, y = cen
    chromo_rod(c, (x - 0.32, y), h=0.24, color=CHROMO, width=2.2)
    c.arrow((x - 0.14, y), (x + 0.0, y), color="muted", width=0.8)
    chromo_x(c, (x + 0.3, y), h=0.26, spread=0.1, color=CHROMO, width=2.2)


def g2check(c, cen):
    x, y = cen
    c.polyline([(x - 0.22, y), (x - 0.05, y - 0.2), (x + 0.26, y + 0.24)], color="ink", width=2.0)


def twocells(c, cen):
    x, y = cen
    for dx in (-0.18, 0.18):
        c.circle((x + dx, y), 0.2, color=FOLLOW, width=1.1, fill=tint(FOLLOW, 0.6))


def mpanel(c, cen, kind):
    x, y = cen
    c.circle((x, y), 0.26, color="ink", width=0.9, fill=tint("muted", 0.85))
    if kind == 0:      # prophase: paired rods
        chromo_x(c, (x, y), h=0.12, spread=0.06, width=1.4)
    elif kind == 1:    # prometaphase: a pole and a reaching line
        c.segment((x - 0.2, y), (x + 0.1, y + 0.05), color="protein", width=0.7)
        chromo_x(c, (x + 0.08, y), h=0.1, spread=0.05, width=1.4)
    elif kind == 2:    # metaphase: a row
        for dy in (0.1, -0.1):
            chromo_x(c, (x, y + dy), h=0.05, spread=0.04, width=1.3)
    elif kind == 3:    # anaphase: two groups
        chromo_rod(c, (x - 0.1, y), h=0.1, width=1.4)
        chromo_rod(c, (x + 0.1, y), h=0.1, width=1.4)
    else:              # telophase: two nuclei
        for dx in (-0.1, 0.1):
            c.circle((x + dx, y), 0.08, color=ENVELOPE, width=0.8, fill=tint(ENVELOPE, 0.8))


def gate(c, deg, label):
    c.segment(polar(O, R - 0.12, deg), polar(O, R + 0.12, deg), color=FOLLOW, width=1.6)
    pts = [polar(polar(O, R, deg), 0.12, a) for a in range(22, 382, 45)]
    c.polygon(pts, color=FOLLOW, width=1.0, fill="white")


@figure("c1-13-summary-cycle", size=(5.05, 3.5),
        alt="The cell cycle drawn as one loop for self-testing. At G1 on the right, a small cell growing into a "
            "bigger one. At S at the bottom, a single chromosome becoming a joined X. At G2 on the left, a check mark. "
            "Across the top, M is broken into five small panels: prophase, prometaphase, metaphase, anaphase, "
            "telophase. A pinch at the top right splits the cell into two, each starting a new G1. Three rust-red "
            "gates mark the checkpoints: near the end of G1, at the end of G2, and inside M.")
def summary_cycle(c):
    c.circle(O, R, color="muted", width=1.0, fill=None)
    c.path([polar(O, R, t) for t in np.linspace(80, 40, 12)], color="muted", width=0.9, arrow="->")

    grow(c, polar(O, R + 0.75, 0))
    c.text(polar(O, R + 0.75, 0), "G1", pos="right", color="ink", size="footnotesize")
    sphase(c, polar(O, R + 0.8, -90))
    c.text(polar(O, R + 0.78, -90), "S", pos="below", color="ink", size="footnotesize")
    g2check(c, polar(O, R + 0.75, 180))
    c.text(polar(O, R + 0.78, 180), "G2", pos="left", color="ink", size="footnotesize")

    # M, five small panels fanned across the top
    for i, ang in enumerate(np.linspace(125, 55, 5)):
        mpanel(c, polar(O, R + 0.95, ang), i)
    c.text((0, R + 1.5), "M", pos="above", color="ink", size="footnotesize")

    # the pinch at the end of M, into two new cells
    twocells(c, polar(O, R + 0.75, 32))

    # the three checkpoint gates
    gate(c, -45, "G1 gate")
    gate(c, 135, "G2 gate")
    gate(c, 90, "spindle gate")
