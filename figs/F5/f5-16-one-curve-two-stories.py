"""F5, Chapter 16, fig:f5-16-one-curve-two-stories (07-hand-over-a-sunflower.md). Two rules with one curve, and what a pause
in the growth does to each of them. Calculated with the constants of the section."""

import math

import numpy as np

from _f5_16 import CODE, Plot, box, flow, logistic, push, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.2
TOP, RATE, HALF = 261.0, 0.090, 34.3


def clock(c, x, y, r=0.17):
    c.circle((x, y), r, color="ink", width=1.0, fill="white", n=30)
    for k in range(12):
        a = math.pi * k / 6
        c.segment((x + r * 0.8 * math.cos(a), y + r * 0.8 * math.sin(a)), (x + r * 0.93 * math.cos(a), y + r * 0.93 * math.sin(a)), color="ink", width=0.6)
    c.path([(x, y + r * 0.62), (x, y), (x + r * 0.42, y - r * 0.2)], color="ink", width=1.0)


def story(c, y, with_clock):
    box(c, 1.45, y, "$h$")
    flow(c, (0.2, y), (1.21, y))
    c.text((0.42, y - 0.17), "growth")
    push(c, (1.36, y + 0.19), (1.08, y + 0.43), (0.72, y + 0.06), sign="+", at=(1.1, y + 0.43))
    if with_clock:
        clock(c, 1.45, y - 0.5)
        push(c, (1.26, y - 0.47), (1.05, y - 0.36), (0.9, y - 0.05), sign="-", at=(1.06, y - 0.37))
    else:
        push(c, (1.36, y - 0.19), (1.13, y - 0.4), (0.9, y - 0.05), sign="-", at=(1.14, y - 0.4))


@figure("f5-16-one-curve-two-stories", size=(W, H), aspect="equal",
        alt="Left, two diagrams. a, size brakes: a box h with a solid arrow growth into it, a dashed arrow with a plus sign"
            " and a dashed arrow with a minus sign from the box to the growth. b, a clock brakes: the same box and plus"
            " arrow, and the minus arrow comes from a small clock. Right, panel c: height in centimetres against days from"
            " 0 to 100. Both lines run together to 135 on day 35 and stay flat until day 42. Then the solid line named size"
            " rises to about 260, and the dashed line named clock rises to about 201.")
def one_curve_two_stories(c):
    c.view(0, W, 0, H)
    c.text((0.02, 3.08), "(a)~size brakes", pos="right")
    story(c, 2.4, False)
    c.text((0.02, 1.5), "(b)~a clock brakes", pos="right")
    story(c, 0.82, True)
    c.text((2.1, 3.08), "(c)~a pause in the growth", pos="right")
    f = Plot(c, (0, 100), (0, 280), (2.5, 0.5, 4.75, 2.5))
    f.axes((0, 35, 70, 100), (0, 100, 200), "days", "height, cm", over=0.06)
    before = np.linspace(0, 35, 24)
    first = logistic(before, TOP, RATE, HALF)
    after = np.linspace(42, 100, 38)
    size = logistic(after - 7, TOP, RATE, HALF)
    timer = logistic(after, TOP, RATE, HALF) * logistic(35, TOP, RATE, HALF) / logistic(42, TOP, RATE, HALF)
    assert abs(first[-1] - 134.6) < 0.1 and abs(size[0] - first[-1]) < 1e-9 and 200 < timer[-1] < 202
    f.line([*before, *after], [*first, *size], color="accent", width=1.6)
    f.line(after, timer, color="ink", width=1.4, dash="dashed")
    c.text((f(100, 0)[0] + 0.05, f(0, size[-1])[1]), "size", pos="right", color="accent")
    c.text((f(100, 0)[0] + 0.05, f(0, timer[-1])[1]), "clock", pos="right")
