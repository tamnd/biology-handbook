"""B1, Chapter 8, fig:b1-08-summary (summary.md). Kill, keep out, stop."""

import math

from _b1_08 import GREY, PALE, SHADE, cell, head, say, sheet, w
from bhb.figlib import figure

W, H = w(1), 2.45
CX = (0.88, 2.645, 4.41)


@figure("b1-08-summary", size=(W, H), aspect="equal",
        alt="Three panels. Kill: a straight line that falls on a scale from 1 to a tenth, a hundredth and a thousandth. Keep out: rods above a sheet with narrow gaps, and small dots that go through. Stop: a flake of ice, a slice of lemon and a heap of salt around a rod.")
def summary(c):
    c.view(0, W, 0, H)
    for x, words, below in zip(CX, ("Kill", "Keep out", "Stop"), ("a tenth, and again", "the narrow ones pass", "as long as it lasts"), strict=True):
        c.rounded_rect(x - 0.84, 0.02, x + 0.84, H - 0.02, 0.08, fill="white", color="muted", width=0.8)
        head(c, x, H - 0.17, words)
        say(c, x, 0.18, below)
    # kill
    x, y0, y1 = CX[0], 0.50, 1.98
    ax = x - 0.36
    c.segment((ax, y0), (ax, y1), color="ink", width=0.9)
    c.segment((ax, y0), (x + 0.70, y0), color="ink", width=0.9)
    for k, lab in enumerate(("1", r"$\frac{1}{10}$", r"$\frac{1}{100}$", r"$\frac{1}{1000}$")):
        y = 1.86 - 0.42 * k
        c.segment((ax, y), (x + 0.70, y), color="light", width=0.6)
        c.text((ax - 0.06, y), lab, pos="left")
        if k:
            c.segment((ax + 0.30 * k, y0), (ax + 0.30 * k, y0 + 0.05), color="ink", width=0.8)
    c.segment((ax, 1.86), (ax + 0.95, 1.86 - 0.42 * 0.95 / 0.30), color="accent", width=2.0)
    # keep out
    x = CX[1]
    sheet(c, x - 0.74, x + 0.74, 1.12, 0.22, 0.075, 0.37, fill=PALE)
    cell(c, x - 0.40, 1.24, 0.56, 0.22, 0)
    cell(c, x + 0.32, 1.35, 0.56, 0.22, 25)
    cell(c, x - 0.15, 1.72, 0.56, 0.22, -20)
    for u, v in ((-0.555, 1.02), (0.185, 0.70), (0.555, 0.98), (0.50, 1.75)):
        c.circle((x + u, v), 0.026, fill="accent", color="ink", width=0.5)
    c.arrow((x - 0.185, 0.86), (x - 0.185, 0.52), color="accent", width=1.6)
    # stop
    x = CX[2]
    cell(c, x, 1.22, 0.56, 0.22, 0, fill=GREY)
    q = (x - 0.38, 1.72)
    for k in range(3):
        a = math.pi * k / 3 + math.pi / 6
        u, v = 0.25 * math.cos(a), 0.25 * math.sin(a)
        c.segment((q[0] - u, q[1] - v), (q[0] + u, q[1] + v), color="accent", width=1.6)
        for s in (1, -1):
            for t in (0.5, -0.5):
                m = (q[0] + s * 0.6 * u, q[1] + s * 0.6 * v)
                b = a + (0 if s > 0 else math.pi) + t * 1.6
                c.segment(m, (m[0] + 0.09 * math.cos(b), m[1] + 0.09 * math.sin(b)), color="accent", width=1.2)
    q = (x + 0.40, 1.72)
    c.circle(q, 0.23, fill=SHADE, color="ink", width=1.1)
    c.circle(q, 0.18, fill="white", color=None)
    for k in range(8):
        a = 2 * math.pi * k / 8
        c.polygon([(q[0] + 0.03 * math.cos(a), q[1] + 0.03 * math.sin(a)), (q[0] + 0.165 * math.cos(a - 0.32), q[1] + 0.165 * math.sin(a - 0.32)), (q[0] + 0.165 * math.cos(a + 0.32), q[1] + 0.165 * math.sin(a + 0.32))], fill=SHADE, color="accent", width=0.6)
    c.spline([(x - 0.40, 0.50), (x - 0.22, 0.64), (x - 0.02, 0.86), (x + 0.10, 0.84), (x + 0.28, 0.62), (x + 0.44, 0.50)], fill=PALE, color="ink", width=1.0)
    c.segment((x - 0.44, 0.50), (x + 0.48, 0.50), color="ink", width=1.0)
    for u, v in ((-0.12, 0.60), (0.04, 0.70), (0.16, 0.58), (0.0, 0.56), (0.27, 0.55)):
        c.polygon([(x + u, v), (x + u + 0.045, v), (x + u + 0.045, v + 0.045), (x + u, v + 0.045)], fill="white", color="ink", width=0.6)
