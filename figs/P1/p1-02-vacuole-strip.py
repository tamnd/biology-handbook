"""P1, Chapter 2, fig:p1-02-vacuole-strip (03-one-large-vacuole.md). Many small vacuoles become one large one while the cell gets longer. The numbers of parts are made up."""

import numpy as np

from _p1_02 import EDGE, PLASM, SAP, box, chloro, nucleus, oval, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.05
PW, PH = 1.22, 2.55
RIM = tint("water", 0.30)
M = PW / 2
R = 0.33  # half the width of the cell


def bag(c, p):
    c.polygon(p, fill=SAP, color=RIM, width=0.8)


def shell(c, h):
    y0 = 0.06
    c.polygon(box(M - R, y0, M + R, y0 + h, 0.09), fill=PLASM, color=EDGE, width=2.2)
    return y0, y0 + h


PANELS = 4


@figure("p1-02-vacuole-strip", size=(W, H), panels=PANELS, cols=4, aspect="equal",
        alt="Four panels with one plant cell that gets longer from panel to panel. Panel a: a small square cell with a nucleus in the middle and eight small pale blue "
            "vacuoles. Panel b: a longer cell with five larger vacuoles. Panel c: a still longer cell with two large vacuoles and a bridge of cytoplasm with the "
            "nucleus between them. Panel d: a long cell with one vacuole, and the nucleus and the plastids in a thin layer at the wall.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, PW, 0, PH)
    y0, y1 = shell(a, 0.62)
    ym = (y0 + y1) / 2
    nucleus(a, M, ym, 0.125)
    n = 0
    for x, y, r in ((-0.21, 0.19, 0.065), (0.02, 0.21, 0.055), (0.22, 0.16, 0.06), (0.23, -0.04, 0.055), (0.20, -0.21, 0.065), (-0.03, -0.21, 0.06), (-0.22, -0.17, 0.055), (-0.23, 0.02, 0.055)):
        bag(a, oval(M + x, ym + y, r, r * 0.95))
        n += 1
    assert n == 8
    for x, y in ((-0.115, 0.13), (0.125, -0.13)):
        chloro(a, M + x, ym + y, 0.035, 30)
    a.caption = "many small"
    y0, y1 = shell(b, 1.10)
    ym = (y0 + y1) / 2
    nucleus(b, M + 0.02, ym, 0.125)
    for x, y, r, s in ((-0.13, 0.34, 0.15, 0.13), (0.16, 0.24, 0.11, 0.15), (-0.20, 0.02, 0.085, 0.13), (0.17, -0.27, 0.11, 0.17), (-0.13, -0.33, 0.14, 0.14)):
        bag(b, oval(M + x, ym + y, r, s))
    for x, y, t in ((0.24, -0.01, 80), (-0.24, 0.185, 60), (0.02, -0.17, 20), (0.03, 0.17, 0)):
        chloro(b, M + x, ym + y, 0.042, t)
    b.caption = "they swell and fuse"
    y0, y1 = shell(d, 1.75)
    ym = (y0 + y1) / 2
    k = R - 0.055
    bag(d, sh.spline([(M - k, ym + 0.17), (M - 0.10, ym + 0.17), (M + 0.06, ym + 0.19), (M + k, ym + 0.12), (M + k, y1 - 0.09), (M + 0.1, y1 - 0.05), (M - 0.1, y1 - 0.05), (M - k, y1 - 0.09)], 10, closed=True))
    bag(d, sh.spline([(M - k, ym - 0.12), (M - 0.10, ym - 0.16), (M + 0.08, ym - 0.16), (M + k, ym - 0.15), (M + k, y0 + 0.09), (M + 0.1, y0 + 0.05), (M - 0.1, y0 + 0.05), (M - k, y0 + 0.09)], 10, closed=True))
    nucleus(d, M - 0.03, ym + 0.005, 0.135, 0.115)
    for x, y, t in ((0.20, 0.0, 10), (-0.24, 0.03, 80), (0.30, 0.45, 90), (-0.30, -0.45, 90), (-0.30, 0.55, 90), (0.30, -0.5, 90)):
        chloro(d, M + x, ym + y, 0.05, t)
    d.caption = "two are left"
    y0, y1 = shell(e, 2.42)
    ym = (y0 + y1) / 2
    bag(e, box(M - k, y0 + 0.055, M + k, y1 - 0.055, 0.09))
    c = e
    c.polygon(sh.spline([(M + k + 0.01, ym + 0.24), (M + k - 0.10, ym + 0.14), (M + k - 0.17, ym), (M + k - 0.10, ym - 0.14), (M + k + 0.01, ym - 0.24)], 10), fill=PLASM, color=None)
    c.spline([(M + k, ym + 0.24), (M + k - 0.10, ym + 0.14), (M + k - 0.17, ym), (M + k - 0.10, ym - 0.14), (M + k, ym - 0.24)], color=RIM, width=0.8)
    nucleus(c, M + k - 0.03, ym, 0.075, 0.125)
    for y in (0.85, 0.5, -0.45, -0.9):
        chloro(c, M + 0.295, ym + y, 0.06, 90)
    for y in (0.95, 0.4, 0.0, -0.5, -0.95):
        chloro(c, M - 0.295, ym + y, 0.06, 90)
    e.caption = "one is left"
