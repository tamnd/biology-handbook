"""P1, Chapter 6, fig:p1-06-opening-plate (index.md). An old street tree that has grown round a railing and is closing over a sign."""

import numpy as np

from _p1_06 import FAINT, GREEN, GREY, PALE, child, leaf, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.4
GROUND = 0.42
BARK = tint("ink", 0.60)


def rail(c, x0, x1):
    for y in (0.78, 1.52):
        c.polygon([(x0, y), (x1, y), (x1, y + 0.07), (x0, y + 0.07)], fill=tint("ink", 0.18), color="ink", width=0.6)


def bars(c, xs):
    for x in xs:
        c.polygon([(x - 0.022, GROUND), (x + 0.022, GROUND), (x + 0.022, 1.70), (x - 0.022, 1.70)], fill=tint("ink", 0.18), color="ink", width=0.5)
        c.polygon([(x - 0.045, 1.70), (x + 0.045, 1.70), (x, 1.82)], fill=tint("ink", 0.18), color="ink", width=0.5)


def lips(c, x, y, a, b):
    """The swelling of bark round a bar that goes into the trunk."""
    for k, f in ((1.0, tint("ink", 0.70)), (0.62, tint("ink", 0.82))):
        c.polygon(sh.blob(a * k, b * k, rough=0, n=40) + [x, y], fill=f, color="ink", width=0.7)


@figure("p1-06-opening-plate", size=(W, H), aspect="equal",
        alt="A thick grey trunk stands beside a pavement. An iron railing runs from the left into the trunk and comes out again on the right. At the height of the eyes a small blank sign is stuck in the bark: thick lips of "
            "bark have grown over its left and right edges. A child with a school bag looks at the sign. Leaves hang in at the top.")
def opening(c):
    c.view(0, W, 0, H)
    # the pavement
    c.polygon([(0, 0), (W, 0), (W, GROUND), (0, GROUND)], fill=FAINT, color=None)
    c.segment((0, GROUND), (W, GROUND), color="ink", width=1.0)
    c.segment((0, 0.17), (W, 0.17), color="muted", width=0.7)
    for x in np.arange(0.35, W, 0.8):
        c.segment((x, 0.17), (x + 0.10, GROUND), color="muted", width=0.6)
    bars(c, np.arange(0.14, 1.35, 0.235))
    bars(c, np.arange(3.32, W, 0.235))
    rail(c, 0, 1.55)
    rail(c, 3.05, W)
    # the trunk
    left = [(0.92, 0.33), (1.22, 0.50), (1.38, 0.80), (1.44, 1.30), (1.43, 1.90), (1.36, 2.55), (1.22, 3.02), (0.98, 3.45)]
    right = [(3.52, 0.33), (3.20, 0.50), (3.06, 0.80), (3.00, 1.30), (3.02, 1.90), (3.10, 2.55), (3.27, 3.02), (3.52, 3.45)]
    outline = np.vstack([sh.spline(left, 10), sh.spline(right, 10)[::-1]])
    c.polygon(outline, fill=BARK, color="ink", width=1.3)
    # cracks of the bark
    rs = sh.rng("bark", 6)
    lo, hi = sh.spline(left, 10), sh.spline(right, 10)
    edge = lambda y: (np.interp(y, lo[:, 1], lo[:, 0]), np.interp(y, hi[:, 1], hi[:, 0]))
    for _ in range(150):
        y = rs.uniform(0.42, 3.2)
        v = rs.uniform(0.05, 0.95)
        n = rs.uniform(0.10, 0.28)
        ys = np.linspace(y, min(y + n, 3.4), 5)
        pts = [(edge(q)[0] + v * (edge(q)[1] - edge(q)[0]) + rs.normal() * 0.011, q) for q in ys]
        m = np.array(pts)
        if ((m[:, 0] > 1.62) & (m[:, 0] < 2.82) & (m[:, 1] > 1.82) & (m[:, 1] < 2.62)).any():
            continue
        if ((abs(m[:, 1] - 0.815) < 0.16) | (abs(m[:, 1] - 1.555) < 0.16)).any() and ((m[:, 0] < 1.68) | (m[:, 0] > 2.76)).any():
            continue
        c.spline(pts, color=tint("ink", 0.20), width=0.8, cap="round")
    for y in (0.815, 1.555):
        lips(c, edge(y)[0] + 0.05, y, 0.17, 0.125)
        lips(c, edge(y)[1] - 0.05, y, 0.17, 0.125)
        c.polygon([(edge(y)[0] - 0.25, y - 0.035), (edge(y)[0] + 0.05, y - 0.035), (edge(y)[0] + 0.05, y + 0.035), (edge(y)[0] - 0.25, y + 0.035)], fill=tint("ink", 0.18), color=None)
        c.polygon([(edge(y)[1] + 0.25, y - 0.035), (edge(y)[1] - 0.05, y - 0.035), (edge(y)[1] - 0.05, y + 0.035), (edge(y)[1] + 0.25, y + 0.035)], fill=tint("ink", 0.18), color=None)
    # the sign and the lips over its edges
    c.rounded_rect(1.80, 2.02, 2.64, 2.40, 0.03, fill="white", color="ink", width=1.0)
    c.rounded_rect(1.80, 2.06, 2.64, 2.36, 0.02, color="muted", width=0.7)
    for x, m in ((1.80, 1), (2.64, -1)):
        lip = sh.spline([(x - m * 0.16, 1.88), (x + m * 0.02, 1.90), (x + m * 0.12, 2.03), (x + m * 0.15, 2.21), (x + m * 0.12, 2.39), (x + m * 0.02, 2.52), (x - m * 0.16, 2.54), (x - m * 0.11, 2.21)], 8, closed=True)
        c.polygon(lip, fill=tint("ink", 0.70), color="ink", width=0.9)
        for k in (0.05, 0.0):
            c.spline([(x + m * (0.02 + k), 1.99 + k * 0.6), (x + m * (0.07 + k), 2.21), (x + m * (0.02 + k), 2.43 - k * 0.6)], color=tint("ink", 0.35), width=0.6)
    child(c, 4.02, GROUND - 0.12, 2.05)
    # leaves
    for x, y, s, a in ((0.10, 3.36, 0.52, -62), (0.42, 3.40, 0.55, -95), (0.78, 3.42, 0.50, -70), (0.02, 3.05, 0.42, -25), (3.86, 3.42, 0.50, -108), (4.18, 3.42, 0.52, -82), (4.62, 3.42, 0.55, -115), (4.98, 3.42, 0.52, -80), (5.25, 3.25, 0.44, -140)):
        leaf(c, x, y, s, a, fill=GREEN)
