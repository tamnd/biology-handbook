"""E4, Chapter 9, fig:e4-09-book-lung. A trigonotarbid of the Rhynie chert and its book lung.

Body redrawn in outline after the description of Palaeocharinus in Dunlop and Garwood (2018): body 3 to 4 mm long, eight
walking legs, a jointed rear part. Lung after Kamenz and others (2008): thin plates with air between them, held apart
by small struts. The lung is schematic and the number of plates is reduced."""
import math

from _e4_09 import ell, smooth, w

from bhb.figlib import figure, tint

W, H = w(1), 2.6
BR = "membrane"


@figure("e4-09-book-lung", size=(W, H), aspect="equal",
        alt="On the left a small animal like a spider, seen from above, with eight jointed legs, two short feelers in front and a rear part made "
            "of plates. A bar shows one millimetre, about a quarter of its length. A dashed ring marks a place at the front of the rear part. On the right this place is "
            "drawn large: six flat air spaces lie between sheets filled with blood, like the gaps between pages, small struts keep them open, "
            "and an arrow shows air that enters through a slit.")
def lung(c):
    c.view(0, W, 0, H)
    x, y = 1.32, 1.36
    mm = 0.36
    for s in (1, -1):
        for (y0, knee, foot) in ((0.42, (0.46, 0.86), (0.70, 1.08)), (0.32, (0.58, 0.52), (0.94, 0.62)),
                                 (0.20, (0.58, 0.10), (0.98, -0.12)), (0.10, (0.48, -0.30), (0.82, -0.86))):
            ln = smooth([(x + s * 0.20, y + y0), (x + s * knee[0], y + knee[1]), (x + s * (knee[0] + foot[0]) / 2, y + (knee[1] + foot[1]) / 2 + 0.02),
                         (x + s * foot[0], y + foot[1])], 8)
            c.path(ln, color=BR, width=2.8)
            c.path(ln, color=tint(BR, 0.55), width=1.4)
        c.path(smooth([(x + s * 0.10, y + 0.56), (x + s * 0.20, y + 0.78), (x + s * 0.13, y + 0.92)], 8), color=BR, width=2.0)
    ell(c, (x, y - 0.32), 0.52, 0.34, 90, fill=tint(BR, 0.55), color=BR, width=1.1)
    for k, yy in enumerate((0.06, -0.08, -0.23, -0.39, -0.55, -0.69)):
        h = 0.34 * math.sqrt(max(0, 1 - ((yy + 0.32) / 0.52) ** 2))
        c.path(smooth([(x - h, y + yy + 0.02), (x, y + yy - 0.03), (x + h, y + yy + 0.02)], 8), color=BR, width=0.7)
        if k < 5:
            for s in (1, -1):
                c.segment((x + s * h * 0.5, y + yy), (x + s * h * 0.5, y + yy - 0.13), color=BR, width=0.5)
    c.spline([(x - 0.24, y + 0.10), (x - 0.26, y + 0.36), (x - 0.12, y + 0.58), (x, y + 0.63), (x + 0.12, y + 0.58), (x + 0.26, y + 0.36),
              (x + 0.24, y + 0.10), (x, y + 0.06)], color=BR, width=1.1, closed=True, fill=tint(BR, 0.40))
    for s in (1, -1):
        c.circle((x + s * 0.035, y + 0.47), 0.022, color="ink", width=0.5, fill="ink", n=16)
    c.segment((0.10, 0.22), (0.10 + mm, 0.22), color="ink", width=1.6)
    c.text((0.10 + mm + 0.06, 0.22), "1 mm", pos="right")
    ring = (x + 0.15, y - 0.03)
    c.circle(ring, 0.13, color="ink", width=0.9, dash="dashed")
    X0, X1, Y0 = 3.10, 4.72, 0.62
    c.segment((ring[0] + 0.10, ring[1] + 0.10), (X0 - 0.10, 2.22), color="ink", width=0.5)
    c.segment((ring[0] + 0.11, ring[1] - 0.09), (X0 - 0.10, 0.52), color="ink", width=0.5)
    c.rounded_rect(X0 - 0.10, 0.48, 4.96, 2.26, 0.10, color=BR, width=1.4, fill=tint("energy", 0.72))
    air = [(4.60, 4.82, 0.60, 2.10), (4.75, 4.99, 1.24, 1.44)] + [(X0 + 0.10, 4.70, Y0 + 0.26 * k, Y0 + 0.26 * k + 0.16) for k in range(6)]
    for x0, x1, y0, y1 in air:
        c.rounded_rect(x0, y0, x1, y1, 0.05, color=BR, width=2.0, fill="white")
    for x0, x1, y0, y1 in air:
        c.rounded_rect(x0, y0, x1, y1, 0.05, color=None, width=0, fill="white")
    c.polygon([(4.92, 1.254), (5.02, 1.225), (5.02, 1.455), (4.92, 1.426)], fill="white", color=None, width=0)
    for k in range(6):
        yy = Y0 + 0.26 * k
        for j in range(9):
            xx = X0 + 0.24 + 0.145 * j + (0.07 if k % 2 else 0)
            c.segment((xx, yy), (xx, yy + 0.16), color=BR, width=1.0)
    c.arrow((5.26, 1.34), (4.78, 1.34), color="water", width=1.6)
    c.text((5.29, 1.60), "air", pos="left")
    c.segment((3.28, 0.835), (3.28, 0.36), color="ink", width=0.5)
    c.text((3.28, 0.35), "blood", pos="below")
    c.segment((4.21, 0.68), (4.21, 0.36), color="ink", width=0.5)
    c.text((4.21, 0.35), "strut", pos="below")
