"""A2, Chapter 15, fig:a2-15-first-breath (section 6). The circulation of a child before and after the first breath as a plan of pipes. Before birth the width of a pipe
follows the measured share of the whole output (Prsa and others 2014); after birth both sides pump the same amount."""

import numpy as np

from _a2_15 import BLUE, FAINT, RED, ROSE, SHADE, VIOLET, closed, line, num, put, say, w
from bhb.figlib import figure

PANELS = 5           # the numbers 1 to 5 in panel b are the five steps
W, H = w(1), 3.60
UNIT = 0.0036 * 72   # points of width for one part of 100


def bend(pts, r=0.17):
    """The way through the corners `pts` with each corner cut to an arc of the radius r."""
    pts = [np.asarray(q, float) for q in pts]
    out = [pts[0]]
    for a, b, d in zip(pts, pts[1:], pts[2:]):
        u, v = (a - b) / np.hypot(*(a - b)), (d - b) / np.hypot(*(d - b))
        k = min(r, 0.499 * np.hypot(*(a - b)), 0.499 * np.hypot(*(d - b)))
        t = np.linspace(0, np.pi / 2, 14)[:, None]
        out.extend(b + (u + v) * k - k * (v * np.cos(t) + u * np.sin(t)))
    return np.array(out + [pts[-1]])


def pipe(c, pts, share, color, r=0.17):
    p = bend(pts, r) if len(pts) > 2 else pts
    c.path(p, color="ink", width=share * UNIT + 1.5)
    c.path(p, color=color, width=share * UNIT)


def way(c, p, q):
    c.arrow(p, q, color="white", width=1.3)


def lung(c, y, s, fill):
    half = [(0.06, 0.26), (0.17, 0.42), (0.36, 0.30), (0.50, 0.02), (0.54, -0.30), (0.42, -0.38), (0.22, -0.30), (0.09, -0.22), (0.07, 0.0)]
    for flip in (False, True):
        c.polygon(put(1.24, y, s, flip)(closed(half)), fill=fill, color="ink", width=1.0)


def heart(c, closed_door):
    """Atria below, ventricles above; the wall between the atria has a door with a flap on the left side of the child (right in the drawing)."""
    c.rounded_rect(0.52, 1.52, 1.02, 1.92, 0.08, fill=ROSE, color="ink", width=1.1)
    c.rounded_rect(1.46, 1.52, 1.96, 1.92, 0.08, fill=ROSE, color="ink", width=1.1)
    c.rounded_rect(0.52, 1.14, 1.24, 1.52, 0.08, fill=SHADE, color="ink", width=1.1)
    c.rounded_rect(1.24, 1.14, 1.96, 1.52, 0.08, fill=SHADE, color="ink", width=1.1)
    c.segment((1.24, 1.22), (1.24, 1.44), color=SHADE, width=2.6)
    if closed_door:
        c.segment((1.27, 1.17), (1.27, 1.47), color="accent", width=2.4)
    else:
        c.segment((1.25, 1.44), (1.44, 1.30), color="accent", width=2.4)
    say(c, 0.77, 1.73, "right")
    say(c, 1.71, 1.73, "left")


@figure("a2-15-first-breath", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two diagrams of the circulation of a child. Panel a, before birth: the right side of the heart sends 56 parts of 100 out; 41 go through the duct to the aorta and 16 to the small grey lungs. "
            "An open door lies between the two atria. The placenta at the bottom gives blood rich in oxygen, 29 parts. Panel b, after birth: the lungs are wide and get all the blood of the right side. "
            "The door is shut, the duct is a thin closed string, and the placenta is gone. The numbers 1 to 5 of the steps stand at these places: 1 at the lungs, 2 at their vessels, 3 at the door, "
            "4 at the duct, 5 at the cut cord.")
def breath(a, b):
    for c in (a, b):
        c.view(0, 2.62, 0, 3.10)
    a.caption = "before birth"
    b.caption = "after birth"

    # before birth
    c = a
    pipe(c, [(1.24, 2.62), (1.24, 1.50)], 16, BLUE)
    pipe(c, [(0.77, 1.92), (0.77, 2.72), (1.05, 2.72)], 16, BLUE)
    pipe(c, [(2.421, 0.92), (2.421, 0.18), (1.80, 0.18)], 29, VIOLET)
    pipe(c, [(2.268, 0.92), (2.268, 0.605), (1.70, 0.605)], 56, VIOLET)
    pipe(c, [(1.71, 1.90), (1.71, 2.30)], 44, VIOLET)
    pipe(c, [(1.76, 2.16), (1.76, 2.51), (2.32, 2.51), (2.32, 0.90)], 85, VIOLET, 0.27)
    c.path([(1.602, 2.16), (1.918, 2.16)], color="ink", width=0.75)
    c.path([(1.71, 2.10), (1.71, 2.20)], color=VIOLET, width=44 * UNIT)
    pipe(c, [(0.77, 2.24), (1.63, 2.24)], 41, BLUE)
    pipe(c, [(0.77, 1.90), (0.77, 2.313)], 56, BLUE)
    c.path([(0.86, 2.24), (0.90, 2.24)], color=BLUE, width=41 * UNIT)
    c.path([(0.664, 2.318), (0.735, 2.318)], color="ink", width=0.75)
    pipe(c, [(1.00, 0.605), (0.20, 0.605), (0.20, 1.33), (0.56, 1.33)], 56, BLUE)
    pipe(c, [(1.00, 0.18), (0.70, 0.18), (0.70, 1.18)], 29, RED)
    lung(c, 2.72, 0.56, FAINT)
    c.rounded_rect(0.98, 0.46, 1.76, 0.75, 0.10, fill=FAINT, color="ink", width=1.0)
    c.rounded_rect(0.94, 0.04, 1.86, 0.32, 0.13, fill=ROSE, color="ink", width=1.0)
    heart(c, False)
    c.arrow((0.80, 1.24), (1.40, 1.24), color=RED, width=1.8)
    way(c, (0.77, 1.96), (0.77, 2.20))
    way(c, (1.00, 2.24), (1.42, 2.24))
    way(c, (2.32, 1.80), (2.32, 1.30))
    way(c, (0.20, 0.76), (0.20, 1.16))
    way(c, (0.70, 0.62), (0.70, 0.98))
    say(c, 1.86, 2.90, "lungs")
    say(c, 0.55, 2.62, "16")
    say(c, 0.55, 2.06, "56")
    say(c, 1.00, 2.41, "41")
    say(c, 0.89, 0.92, "29")
    say(c, 1.37, 0.605, "body")
    say(c, 1.40, 0.18, "placenta")
    say(c, 1.45, 2.06, "duct")
    say(c, 1.62, 1.30, "door")

    # after birth
    c = b
    pipe(c, [(1.24, 2.62), (1.24, 1.50)], 50, RED)
    pipe(c, [(0.77, 1.92), (0.77, 2.66), (1.05, 2.66)], 50, BLUE)
    pipe(c, [(1.71, 1.92), (1.71, 2.42), (2.34, 2.42), (2.34, 0.605), (1.70, 0.605)], 50, RED, 0.2)
    c.segment((0.86, 2.24), (1.62, 2.24), color="ink", width=1.4, dash="dashed")
    pipe(c, [(1.00, 0.605), (0.20, 0.605), (0.20, 1.33), (0.56, 1.33)], 50, BLUE)
    lung(c, 2.70, 0.86, SHADE)
    c.rounded_rect(0.98, 0.46, 1.76, 0.75, 0.10, fill=FAINT, color="ink", width=1.0)
    heart(c, True)
    way(c, (0.77, 2.00), (0.77, 2.36))
    way(c, (1.24, 2.10), (1.24, 1.68))
    way(c, (2.34, 1.80), (2.34, 1.30))
    way(c, (0.20, 0.76), (0.20, 1.16))
    line(c, (1.37, 0.46), (1.36, 0.34), (1.40, 0.24), color="ink", width=5.0)
    line(c, (1.37, 0.46), (1.36, 0.34), (1.40, 0.245), color="#F6E3C8", width=3.2)
    c.segment((1.31, 0.26), (1.49, 0.30), color="ink", width=2.2)
    say(c, 1.37, 0.605, "body")
    num(c, 1.86, 2.90, 1)
    num(c, 0.52, 2.30, 2)
    num(c, 1.44, 1.32, 3)
    num(c, 1.005, 2.08, 4)
    num(c, 1.68, 0.24, 5)
