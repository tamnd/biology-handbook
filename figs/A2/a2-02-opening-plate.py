"""A2, Chapter 2, fig:a2-02-opening-plate. A hot room in London in the 1770s, drawn after the report of Blagden (1775). The clothes, the man
and the furniture are a guess, and the man is a drawing of nobody."""

import numpy as np

from _a2_02 import CODE, DARK, FAINT, GREY, PALE, RED, SHADE, SOFT, closed, line, oval, person, put, say, sh, snow, trunk_of, tube, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A room cut open, two and a half centuries ago. An iron stove with a red-hot pipe stands at the left. A man in a long coat sits on a chair with a thermometer in his mouth. A second large thermometer on the wall"
       " stands at 92 degrees Celsius. A glass flask of water hangs from the ceiling. Eggs lie on a tin plate near the stove. Through the window at the right the ground and a bare tree are white with frost.")
W, H = w(1), 3.2
FLOOR, CEIL = 0.30, 3.02


def rect(c, x0, y0, x1, y1, fill=None, width=0.9, color="ink"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def room(c):
    rect(c, 0.08, FLOOR, W - 0.08, CEIL, fill=FAINT, color=None)
    rect(c, 0.08, FLOOR - 0.14, W - 0.08, FLOOR, fill=PALE, width=1.1)
    rect(c, 0.08, CEIL, W - 0.08, CEIL + 0.12, fill=PALE, width=1.1)
    c.path([(0.08, FLOOR + 0.12), (W - 0.08, FLOOR + 0.12)], color="muted", width=0.6)
    for x in np.arange(0.50, W - 0.2, 0.62):
        c.path([(x, FLOOR - 0.14), (x - 0.05, FLOOR)], color="ink", width=0.5)


def stove(c):
    c.polygon([(0.62, 1.42), (0.80, 1.42), (0.80, CEIL), (0.62, CEIL)], fill="accent", color="ink", width=1.0)
    for y in (1.85, 2.42):
        rect(c, 0.59, y, 0.83, y + 0.06, fill=RED)
    for x in (0.38, 0.96):
        c.polygon([(x, FLOOR), (x + 0.08, FLOOR), (x + 0.10, FLOOR + 0.18), (x - 0.02, FLOOR + 0.18)], fill="ink", color="ink", width=0.6)
    rect(c, 0.32, 0.46, 1.10, 1.30, fill=DARK, width=1.1)
    rect(c, 0.26, 1.28, 1.16, 1.38, fill=GREY, width=1.0)
    rect(c, 0.54, 1.38, 0.88, 1.46, fill=GREY, width=0.9)
    rect(c, 0.48, 0.66, 0.94, 1.08, fill="accent", width=1.0)
    for x in (0.57, 0.66, 0.75, 0.84):
        c.path([(x, 0.66), (x, 1.08)], width=1.6)
    for m, x0 in ((-1, 0.54), (1, 0.88)):
        for y in (1.68, 2.12, 2.62):
            line(c, (x0 + 0.05 * m, y), (x0 + 0.10 * m, y + 0.05), (x0 + 0.14 * m, y), (x0 + 0.19 * m, y + 0.05), color="accent", width=0.9)


def eggs(c):
    x0, x1, y = 1.34, 1.98, 0.86
    for x in (x0 + 0.07, x1 - 0.07):
        c.path([(x, FLOOR), (x, y)], width=2.2)
    rect(c, x0, y, x1, y + 0.05, fill=PALE)
    c.polygon([(x0 + 0.12, y + 0.05), (x1 - 0.12, y + 0.05), (x1 - 0.04, y + 0.11), (x0 + 0.04, y + 0.11)], fill=SOFT, color="ink", width=0.9)
    for u in (0.19, 0.33, 0.47):
        c.polygon(oval(x0 + u, y + 0.155, 0.075, 0.055), fill="white", color="ink", width=0.9)
    say(c, 1.66, 1.17, "eggs")


def flask(c):
    x = 1.62
    c.path([(x, CEIL), (x, 2.60)], width=0.7)
    out = closed((x - 0.045, 2.60), (x - 0.045, 2.44), (x - 0.15, 2.32), (x - 0.18, 2.18), (x - 0.10, 2.05), (x, 2.02), (x + 0.10, 2.05), (x + 0.18, 2.18), (x + 0.15, 2.32), (x + 0.045, 2.44), (x + 0.045, 2.60))
    c.polygon(out, fill="white", color="ink", width=1.0)
    c.polygon(closed((x - 0.155, 2.24), (x - 0.155, 2.13), (x - 0.09, 2.055), (x, 2.035), (x + 0.09, 2.055), (x + 0.155, 2.13), (x + 0.155, 2.24), (x, 2.24)), fill=SOFT, color=None)
    c.path([(x - 0.17, 2.24), (x + 0.17, 2.24)], width=0.7)
    rect(c, x - 0.06, 2.58, x + 0.06, 2.65, fill=GREY, width=0.7)
    say(c, x, 1.88, "water")


def wall_glass(c):
    x = 3.42
    rect(c, x - 0.12, 1.42, x + 0.12, 2.74, fill="white", width=1.0)
    for i in range(11):
        y = 1.68 + 0.095 * i
        c.path([(x + 0.045, y), (x + (0.10 if i % 5 == 0 else 0.08), y)], width=0.6)
    c.path([(x, 1.55), (x, 2.68)], width=3.4)
    c.path([(x, 1.55), (x, 2.66)], color="white", width=2.0)
    c.path([(x, 1.55), (x, 1.68 + 0.0095 * 92)], color="accent", width=2.0)
    c.circle((x, 1.53), 0.055, fill="accent", color="ink", width=0.8)
    c.path([(x + 0.03, 1.68 + 0.0095 * 92), (x + 0.20, 1.68 + 0.0095 * 92)], width=0.6)


def window(c):
    x0, x1, y0, y1 = 4.12, 5.02, 1.16, 2.66
    rect(c, x0 - 0.07, y0 - 0.07, x1 + 0.07, y1 + 0.07, fill=PALE, width=1.0)
    rect(c, x0, y0, x1, y1, fill=SOFT, width=0.9)
    c.polygon([(x0, y0), (x1, y0), (x1, y0 + 0.42), *sh.spline([(x1, y0 + 0.42), (4.72, y0 + 0.36), (4.40, y0 + 0.46), (x0, y0 + 0.40)], 8)], fill="white", color="ink", width=0.7)
    b = np.array([4.57, y0 + 0.30])
    for pts, wd in (([(0, 0), (0.01, 0.35), (-0.02, 0.62)], 3.0), ([(0.0, 0.34), (-0.15, 0.55), (-0.22, 0.80)], 1.7), ([(0.0, 0.42), (0.14, 0.62), (0.20, 0.88)], 1.7), ([(-0.02, 0.60), (-0.06, 0.80), (-0.03, 1.02)], 1.6),
                    ([(-0.15, 0.55), (-0.27, 0.62), (-0.34, 0.74)], 1.1), ([(0.14, 0.62), (0.26, 0.66), (0.31, 0.78)], 1.1), ([(-0.05, 0.78), (0.05, 0.90), (0.07, 1.02)], 1.0), ([(-0.19, 0.70), (-0.13, 0.82), (-0.14, 0.94)], 1.0)):
        p = np.array(pts) + b
        line(c, *p, width=wd + 1.0)
        line(c, *p, width=wd * 0.75, color="white")
    for x in (4.40, 4.74):
        c.path([(x, y0), (x, y1)], width=1.8)
    c.path([(x0, 1.96), (x1, 1.96)], width=1.8)
    rect(c, x0 - 0.12, y0 - 0.15, x1 + 0.12, y0 - 0.06, fill="white", width=0.9)
    say(c, 4.57, 0.86, "frost")


def man(c):
    q = put(2.62, FLOOR + 0.02, 1.75)
    for x0, x1 in ((-0.10, -0.085), (0.12, 0.135)):
        c.polygon(q([(x0, 0), (x1, 0), (x1, 0.215), (x0, 0.215)]), fill="ink", color="ink", width=0.6)
    c.polygon(q([(-0.115, 0.21), (0.15, 0.21), (0.15, 0.24), (-0.115, 0.24)]), fill=PALE, color="ink", width=0.9)
    c.polygon(q([(-0.115, 0.23), (-0.09, 0.23), (-0.115, 0.55), (-0.14, 0.55)]), fill=PALE, color="ink", width=0.9)
    hip, neck, skull = (0.0, 0.305), (-0.015, 0.60), (0.012, 0.715)

    def coat():
        c.polygon(q(closed((-0.055, 0.60), (-0.09, 0.50), (-0.085, 0.36), (-0.10, 0.25), (-0.12, 0.09), (0.0, 0.075), (0.06, 0.16), (0.14, 0.235), (0.17, 0.27), (0.10, 0.325), (0.065, 0.38), (0.07, 0.50), (0.035, 0.585), (-0.01, 0.62), n=6)),
                  fill=RED, color="ink", width=1.0)
        line(c, *q([(0.055, 0.56), (0.045, 0.44), (0.055, 0.34)]), width=0.7)
        for v in (0.52, 0.46, 0.40):
            c.circle(tuple(q([(0.030, v)])[0]), 0.016, fill="ink", color=None)
    person(c, q, hip, neck, [(0.10, 0.44), (0.20, 0.35)], [(0.10, 0.45), (0.22, 0.36)], [(0.24, 0.315), (0.235, 0.035)], [(0.26, 0.315), (0.285, 0.035)], skull, legs="white", sleeve=0.80, over=coat)
    m = q([(skull[0] + 0.052, skull[1] - 0.036)])[0]
    c.path([tuple(m), tuple(m + [0.26, 0.05])], width=2.8)
    c.path([tuple(m + [0.02, 0.004]), tuple(m + [0.245, 0.047])], color="white", width=1.5)
    c.path([tuple(m + [0.01, 0.002]), tuple(m + [0.09, 0.018])], color="accent", width=1.5)


@figure("a2-02-opening-plate", size=(W, H), alt=ALT)
def plate(c):
    c.view(0, W, 0.08, H + 0.02)
    room(c)
    stove(c)
    flask(c)
    eggs(c)
    wall_glass(c)
    window(c)
    man(c)
    say(c, 3.64, 2.55, "92 °C", pos="right", gap=0)
    say(c, 2.62, 1.86, "near 37 °C")
