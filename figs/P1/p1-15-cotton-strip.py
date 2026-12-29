"""P1, Chapter 15, fig:p1-15-cotton-strip (04-a-thread-from-a-seed-coat.md). A cotton hair in four steps: three skin
cells start, lengthen, thicken their wall in rings, and dry to a twisted ribbon."""

import numpy as np

from _p1_15 import say, w, WALL, GREY
from bhb.figlib import tint
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 3.30

ALT = ("Four panels of the skin of a cotton seed. (a) A row of eight flat cells, three bulging out as low domes. (b) "
       "The same three cells as long tubes with thin walls, a large pale vacuole and a nucleus, arrows showing growth "
       "upwards. (c) A tube cut open lengthwise and across, the wall thick and ringed, a narrow space in the middle. "
       "(d) A flat twisted ribbon, and beside it its cross section, a bean shape with a thin slit.")

VAC = tint("water", 0.55)
WL = tint(WALL, 0.5)


def a_cells(c):
    c.view(-1.25, 1.25, -0.75, 0.75)
    x = -1.04
    for i in range(8):
        c.rounded_rect(x, -0.28, x + 0.24, 0.12, 0.04, fill=tint(WALL, 0.62), color="ink", width=0.8)
        if i in (3, 4, 5):
            t = np.linspace(0, np.pi, 24)
            dome = np.column_stack([(x + 0.12) + 0.12 * np.cos(t), 0.12 + 0.16 * np.sin(t)])
            c.polygon(np.vstack([dome, [(x + 0.24, 0.12), (x, 0.12)]]), fill=tint(WALL, 0.5), color="ink", width=0.8)
        x += 0.26


def b_tubes(c):
    c.view(-1.25, 1.25, -0.75, 0.75)
    for cx in (-0.5, 0.0, 0.5):
        c.rounded_rect(cx - 0.11, -0.5, cx + 0.11, 0.5, 0.10, fill=VAC, color="ink", width=0.9)
        c.circle((cx, -0.33), 0.055, fill=tint("ink", 0.5), color="ink", width=0.5)
        c.arrow((cx, 0.56), (cx, 0.72), color="ink", width=1.1)


def c_cut(c):
    c.view(-1.25, 1.25, -0.75, 0.75)
    # a length cut on the left: thick side walls, a narrow space between
    for s in (-1, 1):
        c.polygon([(s * 0.46, -0.5), (s * 0.12, -0.5), (s * 0.12, 0.5), (s * 0.46, 0.5)],
                  fill=WL, color="ink", width=0.8)
        for k in (0.22, 0.30, 0.38):
            c.segment((s * k, -0.5), (s * k, 0.5), color=GREY, width=0.4)
        c.segment((s * 0.12, -0.5), (s * 0.12, 0.5), color="ink", width=0.6)
    # a cross cut on the right: rings round a narrow lumen
    cx, cy = 0.88, 0.0
    for r in (0.34, 0.27, 0.20, 0.13):
        c.circle((cx, cy), r, fill=None, color=GREY if r < 0.34 else "ink", width=0.6 if r < 0.34 else 0.9)
    c.circle((cx, cy), 0.34, fill=None, color="ink", width=1.0)
    c.circle((cx, cy), 0.05, fill="white", color="ink", width=0.7)


def d_ribbon(c):
    c.view(-1.25, 1.25, -0.75, 0.75)
    # a flat twisted ribbon on the left: the two edges cross several times
    cxr, hw = -0.45, 0.14
    ys = np.linspace(-0.5, 0.5, 90)
    phase = 9.0 * ys
    e1 = np.column_stack([cxr + hw * np.cos(phase), ys])
    e2 = np.column_stack([cxr - hw * np.cos(phase), ys])
    for i in range(len(ys) - 1):
        s = np.cos((phase[i] + phase[i + 1]) / 2)
        c.polygon([e1[i], e1[i + 1], e2[i + 1], e2[i]],
                  fill=tint(WALL, 0.55) if s >= 0 else tint(WALL, 0.28), color=None)
    c.spline(e1, color="ink", width=0.7)
    c.spline(e2, color="ink", width=0.7)
    # a cross section on the right: a kidney with one dent and a thin slit for the old space
    cx = 0.66
    kidney = [(cx - 0.34, 0.01), (cx - 0.22, -0.11), (cx, -0.14), (cx + 0.22, -0.11),
              (cx + 0.34, 0.01), (cx + 0.21, 0.11), (cx, 0.03), (cx - 0.21, 0.11)]
    c.spline(kidney, color="ink", width=0.9, fill=tint(WALL, 0.55), closed=True)
    c.segment((cx - 0.13, -0.01), (cx + 0.13, -0.01), color="ink", width=0.8)


@figure("p1-15-cotton-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2, alt=ALT)
def cotton_strip(a, b, d, e):
    a_cells(a)
    a.caption = "eight skin cells; three begin to bulge"
    b_tubes(b)
    b.caption = "each bulge grows into a long tube"
    c_cut(d)
    d.caption = "the wall thickens in rings round a narrow space"
    d_ribbon(e)
    e.caption = "on drying it flattens to a twisted ribbon"
