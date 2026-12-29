"""P1, Chapter 15, fig:p1-15-wood-grain (05-wood-that-holds-a-roof.md). (a) Wood as a bundle of six-sided tubes, with the
pull along the grain and the press across it. (b) A simple model of stiffness against the share of solid wall: in
proportion along the grain, as the square across it, after Gibson."""

import numpy as np

from _p1_15 import head, say, w
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

W, H = w(1), 2.95


def end_hex(cx, cy, r=0.085, fx=0.42):
    # a hexagon narrowed in x, for the cut face seen at an angle
    a = np.deg2rad(30 + 60 * np.arange(6))
    return np.column_stack([cx + fx * r * np.cos(a), cy + r * np.sin(a)])


@figure("p1-15-wood-grain", size=(W, H), aspect="equal",
        alt="Two panels. (a) A block of wood as a bundle of six-sided tubes running from left to right, open ends at the "
            "right. Thick arrows pull along the tubes, marked along; thin arrows press on the sides, marked across. (b) A "
            "graph: the share of solid wall from 0 to 1 on the horizontal axis, stiffness as a share of that of solid wall on "
            "the vertical axis. A straight line marked along rises from 0 to 1; a curve marked across lies below it and rises "
            "as the square. Points mark balsa at 0.05 and lignum vitae at 0.88.")
def wood_grain(c):
    c.view(0, W, 0, H)
    head(c, 0.18, H - 0.12, "(a)")
    head(c, 2.62, H - 0.12, "(b)")

    # (a) an oblique block of wood; the tubes run left to right, open ends at the right
    xL, xR, yB, yT = 0.75, 2.05, 1.20, 2.10
    ox, oy = 0.33, 0.26          # the oblique depth, up and to the right
    yM = (yB + yT) / 2

    # top face, then right end face (the cut), then the front face
    c.polygon([(xL, yT), (xR, yT), (xR + ox, yT + oy), (xL + ox, yT + oy)],
              fill=tint("wall", 0.6), color="ink", width=0.9)
    c.polygon([(xR, yB), (xR + ox, yB + oy), (xR + ox, yT + oy), (xR, yT)],
              fill=tint("wall", 0.4), color="ink", width=0.9)
    c.polygon([(xL, yB), (xR, yB), (xR, yT), (xL, yT)],
              fill="white", color="ink", width=0.9)
    # long tubes seen on the front face: lines running left to right
    for yy in np.linspace(yB + 0.14, yT - 0.14, 4):
        c.segment((xL, yy), (xR, yy), color=tint("ink", 0.55), width=0.7)
    # the same lengths carried over the top face
    for t in (0.4, 0.8):
        c.segment((xL + t * ox, yT + t * oy), (xR + t * ox, yT + t * oy),
                  color=tint("ink", 0.5), width=0.6)
    # hexagon ends on the right face (narrow, because the face is seen at an angle)
    for frac in (0.32, 0.72):
        hx = xR + ox * frac
        hy0 = yB + oy * frac
        yy = hy0 + 0.12
        while yy < yT + oy * frac - 0.02:
            c.polygon(end_hex(hx, yy), fill="white", color="ink", width=0.7)
            yy += 0.165

    # pull along the grain: thick arrows off the left and right ends
    c.arrow((xL - 0.10, yM), (xL - 0.48, yM), color="ink", width=2.4)
    c.arrow((xR + ox + 0.10, yM + oy * 0.5), (xR + ox + 0.48, yM + oy * 0.5),
            color="ink", width=2.4)
    say(c, xL - 0.29, yM - 0.20, "along", color="ink")
    # press across the grain: thin arrows from above and below
    xp = xL + 0.42
    c.arrow((xp, yT + oy + 0.44), (xp, yT + oy + 0.06), color="ink", width=1.0)
    c.arrow((xp, yB - 0.44), (xp, yB - 0.06), color="ink", width=1.0)
    say(c, xp + 0.07, yB - 0.30, "across", pos="right", color="ink")

    # (b) the model graph
    f = ph.Frame(c, (0, 1), (0, 1), box=(3.30, 0.52, W - 0.14, H - 0.30))
    f.axes("", "", xticks=(0, 0.5, 1), yticks=(0, 0.5, 1), xticklabels=("0", "0.5", "1"),
           yticklabels=("0", "0.5", "1"), grid=False, over=(0.10, 0.10))
    xs = np.linspace(0, 1, 60)
    c.spline([f(x, x) for x in xs], color="ink", width=1.6)
    c.spline([f(x, x * x) for x in xs], color="accent", width=1.6)
    say(c, *f(0.44, 0.86), "along", pos="left", color="ink")
    say(c, *f(0.83, 0.20), "across", pos="left", color="accent")
    for x, name, xlab in ((0.05, "balsa", 0.14), (0.88, "lignum vitae", 0.80)):
        c.segment(f(x, 0), f(x, x), color=tint("ink", 0.5), width=0.5, dash="dashed")
        c.circle(f(x, x), 0.028, fill="ink", color=None)
        c.circle(f(x, x * x), 0.028, fill="accent", color=None)
        say(c, f(xlab, 0)[0], f(0, 0)[1] - 0.30, name, color="mutedtext")
    say(c, f(0.5, 0)[0], 0.05, "share of solid wall")
    say(c, 3.40, H - 0.13, "stiffness", pos="right")
