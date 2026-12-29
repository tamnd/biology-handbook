"""A2, Chapter 2, fig:a2-02-loop-strip. One round of the loop on a cold morning in four steps: sensors, comparison, answer, and back to the start."""

import numpy as np

from _a2_02 import BRAIN, CODE, GREY, PALE, RED, bust, closed, dial, line, oval, put, say, sh, snow, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A strip of four panels. Each shows the same outline of a head and chest with a round dial, and a mark above the dial for the set point. Panel a: snowflakes, dots on the skin and in the brain mark sensors,"
       " and the needle of the dial stands left of the mark. Panel b: the brain is coloured, and so is the wide gap between the needle and the mark. Panel c: thick arrows run from the brain to a narrowed vessel of the"
       " skin and to a shivering muscle. Panel d: the needle is close to the mark again, and the arrows are thin.")
PANELS = 4
H = 1.62


def vessel(c, x, y, hole):
    """A small vessel of the skin, cut across: a wall of one outer size and a hole of the given size."""
    c.circle((x, y), 0.20, fill=PALE, color="ink", width=1.1)
    c.circle((x, y), hole, fill="accent", color="ink", width=0.9)


def muscle(c, x, y, shiver):
    q = put(x, y, 1.0)
    for d in ((0.05, -0.05) if shiver else (0.0,)):
        c.polygon(q(closed((-0.30, d), (-0.16, 0.10 + d), (0.0, 0.125 + d), (0.16, 0.10 + d), (0.30, d), (0.16, -0.10 + d), (0.0, -0.125 + d), (-0.16, -0.10 + d))), fill=RED if d <= 0 else None, color="ink",
                  width=1.1 if d <= 0 else 0.7)
    for v in (-0.045, 0.0, 0.045):
        y0 = v - (0.05 if shiver else 0)
        line(c, *q([(-0.20, 0.6 * v + y0 - v), (0.0, y0), (0.20, 0.6 * v + y0 - v)]), width=0.6)
    if shiver:
        for m in (1, -1):
            line(c, *q([(m * 0.36, -0.12), (m * 0.41, -0.04), (m * 0.36, 0.04), (m * 0.41, 0.12)]), width=0.9)


def figure_of(c, brain=PALE):
    c.view(0, 2.6, 0, H)
    q = put(0.62, -0.60, 1.30)
    bust(c, q)
    c.polygon(q(BRAIN), fill=brain, color="ink", width=0.9)
    return q


def answers(c, q, hole, shiver, wide):
    """The dial above, the two effectors below, and an arrow from the brain to each."""
    vessel(c, 1.50, 0.42, hole)
    muscle(c, 2.13, 0.42, shiver)
    s = q([(0.06, 1.33)])[0]
    c.spline([tuple(s), (1.05, 1.02), (1.35, 0.63)], color="accent", width=wide, arrow="->")
    c.spline([tuple(s), (1.15, 1.18), (1.70, 0.92), (2.00, 0.62)], color="accent", width=wide, arrow="->")


@figure("a2-02-loop-strip", size=(w(1), 3.6), panels=PANELS, cols=2, alt=ALT)
def strip(a, b, c, d):
    q = figure_of(a)
    for x, y, r in ((1.10, 1.45, 0.10), (0.15, 1.42, 0.09), (0.20, 0.98, 0.08), (1.34, 1.02, 0.09), (1.36, 0.32, 0.08)):
        snow(a, x, y, r)
    for x, y in ((-0.10, 1.17), (0.155, 1.27), (-0.34, 0.92), (0.40, 0.80), (-0.40, 0.62), (0.0, 1.31), (0.04, 1.36)):
        a.circle(tuple(q([(x, y)])[0]), 0.026, fill="accent", color="accent", width=0.5)
    p = q([(0.40, 0.80)])[0]
    a.path([(p[0] + 0.03, p[1] + 0.01), (1.52, 0.55)], width=0.6)
    say(a, 1.54, 0.54, "sensors", pos="right", gap=0)
    dial(a, 2.06, 1.02, 0.30, -75)
    say(a, 2.06, 1.52, "set point")
    a.caption = "sensors"
    q = figure_of(b, "accent")
    dial(b, 1.96, 0.86, 0.38, -75, gap=True)
    p = q([(0.10, 1.38)])[0]
    b.path([tuple(p + [0.05, 0]), (1.50, 1.02)], color="ink", width=1.0, dash="dashed")
    say(b, 1.96, 0.26, "error")
    b.caption = "comparison"
    q = figure_of(c)
    answers(c, q, 0.045, True, 2.6)
    dial(c, 2.20, 1.15, 0.24, -75, gap=True)
    say(c, 1.50, 0.10, "narrow")
    say(c, 2.13, 0.10, "shivers")
    c.caption = "answer"
    q = figure_of(d)
    answers(d, q, 0.115, False, 0.8)
    dial(d, 2.20, 1.15, 0.24, -20, gap=True)
    say(d, 1.50, 0.10, "wider")
    say(d, 2.13, 0.10, "at rest")
    d.caption = "back to the start"
