"""B1, Chapter 1, fig:b1-01-opening-plate (index.md). A window in Delft in the summer of 1676: a dish of rain water, a letter, a small microscope, and what the lens shows."""

import math

import numpy as np

from _b1_01 import FAINT, GREY, MID, PALE, SHADE, hairs, oval, rod, slipper, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45
WALL = tint("muted", 0.84)
WOOD = tint("ink", 0.70)


def house(c, x, y, wide, high, steps=4):
    """A gable of Delft with steps."""
    pts = [(x, y), (x, y + high)]
    s = wide / 2 / steps
    for k in range(steps):
        pts += [(x + s * k, y + high + 0.075 * k), (x + s * k, y + high + 0.075 * (k + 1)), (x + s * (k + 1), y + high + 0.075 * (k + 1))]
    right = [(2 * x + wide - a, b) for a, b in pts[::-1]]
    c.polygon(pts + right, fill=PALE, color="ink", width=0.6)
    for i in range(2):
        for j in range(2):
            u, v = x + wide * (0.20 + 0.36 * i), y + 0.10 + 0.27 * j
            if v + 0.14 < y + high:
                c.polygon([(u, v), (u + wide * 0.22, v), (u + wide * 0.22, v + 0.14), (u, v + 0.14)], fill=GREY, color=None)


def microscope(c, x, y, s, angle=0.0):
    """The microscope from the front, s high."""
    q = lambda p: sh.place(np.array(p, float) * s, (x, y), angle)      # noqa: E731
    c.polygon(q([(-0.05, -0.62), (0.05, -0.62), (0.05, -0.36), (-0.05, -0.36)]), fill=MID, color="ink", width=0.6)
    c.polygon(q(oval(0, -0.64, 0.12, 0.05)), fill=GREY, color="ink", width=0.7)
    pts = np.vstack([[(-0.28, -0.48), (0.28, -0.48), (0.28, 0.32)], np.stack([0.28 * np.cos(np.linspace(0, math.pi, 20)), 0.32 + 0.20 * np.sin(np.linspace(0, math.pi, 20))], axis=1)])
    c.polygon(q(pts), fill=tint("accent", 0.70), color="ink", width=1.0)
    for a, b in ((-0.21, -0.41), (0.21, -0.41), (-0.21, 0.30), (0.21, 0.30), (-0.21, -0.05), (0.21, -0.05)):
        c.polygon(q(oval(a, b, 0.022, 0.022, n=16)), fill="ink", color=None)
    c.polygon(q(oval(0, 0.22, 0.055, 0.055, n=24)), fill="white", color="ink", width=0.9)
    return q([(0, 0.22)])[0]


@figure("b1-01-opening-plate", size=(W, H), aspect="equal",
        alt="A room with a tall window with small panes. Behind the glass stand two gables with steps, and rain falls. On the table before the window stand a wide dish with a row of dark spots on its side"
            ", a sheet of paper with lines of writing, an ink pot with a quill, and a small brass plate with a tiny glass ball, the microscope. Two thin lines lead from the "
            "ball to a large round field at the right. In the field swim a slipper-shaped animal with short hairs, two bell-shaped ones on stalks, several egg-shaped ones and many tiny rods and dots.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], fill=WALL, color=None)
    # the window
    x0, x1, y0, y1 = 0.22, 2.42, 1.22, 3.30
    c.polygon([(x0 - 0.09, y0 - 0.09), (x1 + 0.09, y0 - 0.09), (x1 + 0.09, y1 + 0.09), (x0 - 0.09, y1 + 0.09)], fill=WOOD, color="ink", width=0.9)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="white", color="ink", width=0.8)
    house(c, 0.42, y0, 0.78, 0.85)
    house(c, 1.42, y0, 0.66, 1.05)
    rs = np.random.RandomState(11)
    for _ in range(70):
        x, y = rs.uniform(x0 + 0.06, x1 - 0.05), rs.uniform(y0 + 0.14, y1 - 0.03)
        c.path([(x, y), (x - 0.025, y - 0.10)], color=GREY, width=0.5)
    for k in range(1, 4):
        x = x0 + (x1 - x0) * k / 4
        c.path([(x, y0), (x, y1)], color="ink", width=2.0 if k == 2 else 0.8)
    for k in range(1, 5):
        y = y0 + (y1 - y0) * k / 5
        c.path([(x0, y), (x1, y)], color="ink", width=0.8)
    # the table
    c.polygon([(0, 0), (W, 0), (W, 0.98), (0, 0.98)], fill=tint("ink", 0.78), color=None)
    c.path([(0, 0.98), (W, 0.98)], color="ink", width=1.2)
    for y in (0.26, 0.55, 0.80):
        c.spline([(0, y), (1.4, y + 0.02), (3.0, y - 0.015), (W, y + 0.01)], color=GREY, width=0.4)
    # the dish
    dx, dy = 0.88, 0.86
    c.polygon(np.vstack([np.stack([dx + 0.64 * np.cos(np.linspace(math.pi, 2 * math.pi, 30)), dy + 0.34 * np.sin(np.linspace(math.pi, 2 * math.pi, 30))], axis=1)]), fill="white", color="ink", width=1.0)
    c.polygon(oval(dx, dy, 0.64, 0.17, n=90), fill="white", color="ink", width=1.0)
    c.polygon(oval(dx, dy, 0.53, 0.125, n=90), fill=FAINT, color="ink", width=0.6)
    for a, b in ((0.22, 0.02), (0.13, -0.03)):
        c.polygon(oval(dx + b, dy, a, a * 0.25, n=60), color="muted", width=0.5)
    for k in range(9):
        t = math.radians(205 + 16.5 * k)
        c.polygon(oval(dx + 0.55 * math.cos(t), dy - 0.05 + 0.235 * math.sin(t), 0.035, 0.028, n=16), fill=GREY, color=None)
    # the letter
    c.polygon([(1.72, 0.18), (2.72, 0.12), (2.86, 0.66), (1.95, 0.72)], fill="white", color="ink", width=0.9)
    for k in range(6):
        t = 0.14 + 0.135 * k
        p = np.array([1.72, 0.18]) * (1 - t) + np.array([1.95, 0.72]) * t
        q = np.array([2.72, 0.12]) * (1 - t) + np.array([2.86, 0.66]) * t
        u = np.linspace(0.08, (0.55 if k == 0 else 0.92), 40)[:, None]
        pts = p + u * (q - p)
        pts[:, 1] += 0.011 * np.sin(np.linspace(0, 60 + 4 * k, 40))
        c.path(pts, color="ink", width=0.5)
    # ink pot and quill
    c.polygon([(1.62, 0.80), (1.96, 0.80), (1.92, 1.06), (1.66, 1.06)], fill=MID, color="ink", width=0.9)
    c.polygon(oval(1.79, 1.06, 0.13, 0.035), fill="ink", color=None)
    quill = np.array([(1.79, 1.06), (1.96, 1.42), (2.22, 1.80)])
    c.polygon(sh.spline([(1.90, 1.30), (1.90, 1.52), (2.05, 1.76), (2.28, 1.92), (2.26, 1.70), (2.12, 1.48)], 8, closed=True), fill="white", color="ink", width=0.8)
    c.spline(quill, color="ink", width=1.0)
    # the field and the microscope
    fx, fy, r = 4.16, 1.98, 1.06
    m = microscope(c, 2.93, 1.17, 0.86, 8)
    for g in (118, 246):
        t = math.radians(g)
        c.path([m, (fx + r * math.cos(t), fy + r * math.sin(t))], color="ink", width=0.7)
    c.circle((fx, fy), r, fill="white", color="ink", width=1.6)
    out, groove = slipper(fx - 0.10, fy + 0.42, 0.88, 0.22, 24)
    hairs(c, out, 0.045, 2)
    c.polygon(out, fill=SHADE, color="ink", width=0.8)
    c.spline(groove, color="ink", width=0.6)
    for x, y, g in ((-0.52, -0.12, 100), (0.62, -0.10, 70)):        # bell animals on a stalk
        d = np.array([math.cos(math.radians(g)), math.sin(math.radians(g))])
        p = np.array([fx + x, fy + y])
        s = np.linspace(0, 0.36, 40)[:, None]
        n = np.array([-d[1], d[0]])
        c.spline(p - 0.10 * d - s * d + 0.025 * np.sin(s * 55) * n, color="ink", width=0.8)
        bell = sh.spline([(-0.11, -0.03), (-0.08, 0.07), (0.09, 0.11), (0.11, 0.0), (0.09, -0.11), (-0.08, -0.07)], 8, closed=True)
        q = sh.place(bell, p, g)
        c.polygon(q, fill=PALE, color="ink", width=0.8)
        for h in (-0.09, -0.03, 0.03, 0.09):
            c.path([p + 0.11 * d + h * n, p + 0.17 * d + 1.3 * h * n], color="ink", width=0.6)
    for x, y, g in ((-0.12, -0.18, 20), (0.22, -0.52, -35), (-0.30, -0.72, 60), (0.52, 0.42, 10)):
        q = oval(fx + x, fy + y, 0.095, 0.06, n=24, angle=g)
        c.polygon(q, fill=FAINT, color="ink", width=0.8)
        c.polygon(oval(fx + x + 0.02, fy + y, 0.02, n=12), fill="ink", color=None)
    spots = 0
    while spots < 60:
        x, y = rs.uniform(-1, 1, 2)
        if math.hypot(x, y) > 0.93:
            continue
        if ((x + 0.10) / 0.52) ** 2 + ((y - 0.42) / 0.33) ** 2 < 1 or math.hypot(x + 0.52, y + 0.25) < 0.28 or math.hypot(x - 0.6, y + 0.22) < 0.28:
            continue
        spots += 1
        if spots % 3:
            c.circle((fx + x, fy + y), 0.012, fill="ink", color=None)
        else:
            c.polygon(rod(fx + x, fy + y, 0.06, 0.02, rs.uniform(0, 180), n=6), fill="ink", color=None)
