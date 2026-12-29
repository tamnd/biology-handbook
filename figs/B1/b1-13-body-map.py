"""B1, Chapter 13, fig:b1-13-body-map (section 2). The largest likely number of bacteria at each place of the body."""

import numpy as np

from _b1_13 import FAINT, GREY, PALE, lead, oval, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
X = 2.62
HALF = [(0.0, 3.50), (0.09, 3.485), (0.19, 3.42), (0.27, 3.22), (0.25, 2.99), (0.15, 2.82), (0.145, 2.66), (0.34, 2.56), (0.62, 2.45), (0.76, 2.22), (0.82, 1.80), (0.87, 1.30), (0.93, 0.80),
        (0.93, 0.62), (0.83, 0.60), (0.79, 0.80), (0.72, 1.30), (0.63, 1.75), (0.57, 2.02), (0.51, 1.65), (0.48, 1.35), (0.53, 1.00), (0.56, 0.60), (0.55, 0.04)]


def tube(c, pts, wide, fill, n=10):
    p = sh.spline(pts, n)
    c.polygon(sh.tube(p, np.full(len(p), wide)), fill=fill, color="ink", width=0.7)


@figure("b1-13-body-map", size=(W, H), aspect="equal",
        alt="The outline of a person with the mouth, the stomach, the small intestine and the colon. Seven labels give the largest likely number of bacteria. "
            "Dental plaque ten to the 12. Saliva ten to the 11. Skin ten to the 11. Stomach ten to the 7. First part of the small intestine ten to the 7. Last part "
            "of the small intestine ten to the 11. Colon ten to the 14.")
def body_map(c):
    c.view(0, W, 0, H)
    r = sh.spline(HALF, 8)
    left = r[::-1] * np.array([-1, 1])
    c.polygon(np.vstack([r, left]) + np.array([X, 0]), fill=FAINT, color="ink", width=1.0)
    # mouth and gullet
    c.polygon(oval(X, 3.02, 0.085, 0.045), fill="white", color="ink", width=0.8)
    c.path([(X - 0.065, 3.03), (X + 0.065, 3.03)], color="ink", width=1.6)
    line = sh.spline([(X, 2.95), (X, 2.6), (X + 0.03, 2.30), (X + 0.09, 2.10)], 10)
    c.polygon(sh.tube(line, np.full(len(line), 0.05)), fill="white", color="ink", width=0.6)
    # small intestine, first part, from the stomach to the coils
    tube(c, [(X - 0.13, 1.77), (X - 0.25, 1.72), (X - 0.25, 1.56), (X - 0.08, 1.49), (X + 0.04, 1.47)], 0.085, "white")
    c.polygon(sh.spline([(X + 0.07, 2.13), (X + 0.24, 2.12), (X + 0.31, 1.95), (X + 0.24, 1.76), (X + 0.06, 1.68), (X - 0.14, 1.73), (X - 0.14, 1.81), (X + 0.02, 1.84), (X + 0.08, 1.95)], 8, closed=True), fill="white", color="ink", width=0.8)
    # coils, last part of the small intestine
    tube(c, [(X + 0.04, 1.20), (X + 0.20, 1.14), (X + 0.17, 1.03), (X - 0.14, 1.06), (X - 0.19, 0.95), (X + 0.02, 0.88), (X + 0.18, 0.90), (X + 0.17, 0.78), (X - 0.05, 0.77), (X - 0.22, 0.75)], 0.085, PALE)
    # colon
    tube(c, [(X - 0.33, 0.66), (X - 0.36, 0.90), (X - 0.36, 1.20), (X - 0.27, 1.34), (X, 1.30), (X + 0.28, 1.36), (X + 0.37, 1.22), (X + 0.36, 0.90), (X + 0.30, 0.66), (X + 0.12, 0.60), (X + 0.01, 0.52), (X + 0.0, 0.30)], 0.13, "accent")
    for x, y, lines, pos, pts in [
            (1.42, 3.10, ("dental plaque", r"$10^{12}$"), "left", [(1.46, 3.10), (X - 0.05, 3.035)]),
            (1.42, 2.22, ("skin", r"$10^{11}$"), "left", [(1.46, 2.22), (X - 0.745, 2.22)]),
            (1.42, 1.62, ("small intestine,", "first part", r"$10^{7}$"), "left", [(1.46, 1.62), (X - 0.265, 1.62)]),
            (1.42, 0.86, ("small intestine,", "last part", r"$10^{11}$"), "left", [(1.46, 0.86), (X - 0.02, 0.88)]),
            (3.88, 3.10, ("saliva", r"$10^{11}$"), "right", [(3.84, 3.10), (X + 0.04, 3.00)]),
            (3.88, 1.96, ("stomach", r"$10^{7}$"), "right", [(3.84, 1.96), (X + 0.20, 1.96)]),
            (3.88, 1.10, ("colon", r"$10^{14}$"), "right", [(3.84, 1.10), (X + 0.365, 1.10)])]:
        for k, t in enumerate(lines):
            say(c, x, y - 0.17 * k + 0.0, t, pos=pos)
        lead(c, *pts)
    assert GREY
