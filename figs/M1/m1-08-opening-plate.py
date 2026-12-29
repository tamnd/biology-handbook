"""M1, Chapter 8, fig:m1-08-opening-plate (index.md). A diving sperm whale, and three cubes of muscle with their myoglobin."""

import math

import numpy as np

from _m1_08 import inch, say
from bhb.figlib import figure, tint

W, H = 5.29, 3.35
SEA = 2.72                                  # the height of the surface
EDGE = 3.05                                 # the right edge of the sea

BACK = [(0.004, 0.0), (0.0, 0.05), (0.012, 0.092), (0.05, 0.110), (0.14, 0.114), (0.26, 0.108), (0.40, 0.106), (0.52, 0.098),
        (0.60, 0.094), (0.645, 0.108), (0.675, 0.084), (0.72, 0.070), (0.80, 0.048), (0.88, 0.029), (0.93, 0.021)]
BELLY = [(0.93, -0.011), (0.86, -0.028), (0.76, -0.056), (0.63, -0.084), (0.49, -0.096), (0.37, -0.088), (0.29, -0.070),
         (0.235, -0.052), (0.15, -0.036), (0.07, -0.024), (0.02, -0.014)]
JAW = [(0.285, -0.069), (0.20, -0.066), (0.12, -0.054), (0.065, -0.041), (0.066, -0.031), (0.13, -0.039), (0.235, -0.052)]
FLUKE = [(0.915, 0.010), (0.945, 0.040), (0.975, 0.082), (1.012, 0.118), (1.010, 0.070), (0.990, 0.020), (1.004, -0.022),
         (1.026, -0.070), (0.985, -0.050), (0.945, -0.022), (0.915, -0.006)]
FIN = [(0.345, -0.052), (0.365, -0.096), (0.402, -0.140), (0.430, -0.140), (0.428, -0.100), (0.405, -0.056)]


def place(pts, tail, size, way, bend=26.0):
    """Points of the whale on the page: `tail` is the place of the flukes, `way` the direction of the snout in degrees. The back bends."""
    out = []
    n = 60
    s = np.linspace(1.05, 0, n)
    ang = np.radians(way + bend * (0.5 - s))
    mid = [np.array(tail, float)]
    for k in range(1, n):
        mid.append(mid[-1] + (s[k - 1] - s[k]) * size * np.array([math.cos(ang[k]), math.sin(ang[k])]))
    mid = np.array(mid)
    for u, v in pts:
        k = np.interp(1.05 - u, 1.05 - s, np.arange(n))
        p = np.array([np.interp(k, np.arange(n), mid[:, 0]), np.interp(k, np.arange(n), mid[:, 1])])
        a = np.interp(k, np.arange(n), ang)
        up = np.array([math.sin(a), -math.cos(a)])          # the side of the back
        out.append(p + v * size * up)
    return out


def person(c, x, y, s):
    """A person who floats upright with the head out of the water; s is the length of the body in inches."""
    skin = tint("ink", 0.25)
    c.circle((x, y + 0.02), 0.075 * s / 0.5, fill=skin, color=None)
    body = [(-0.09, -0.06), (0.09, -0.06), (0.10, -0.30), (0.12, -0.55), (0.07, -0.95), (0.02, -0.95), (0.03, -0.55), (0.0, -0.45),
            (-0.04, -0.55), (-0.10, -0.92), (-0.15, -0.90), (-0.12, -0.52), (-0.10, -0.30)]
    c.spline([(x + s * a, y + 0.10 * s + s * b) for a, b in body], closed=True, fill=skin, color=None)
    for m in (-1, 1):
        c.path([(x + m * 0.07 * s, y - 0.02 * s), (x + m * 0.26 * s, y - 0.10 * s), (x + m * 0.42 * s, y - 0.02 * s)], color=skin, width=1.5)


def cube(c, x, y, a, k):
    """A cube of muscle with its fibres; k is the share of white in the tint."""
    d = 0.32 * a
    front = [(x, y), (x + a, y), (x + a, y + a), (x, y + a)]
    side = [(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)]
    top = [(x, y + a), (x + a, y + a), (x + a + d, y + a + d), (x + d, y + a + d)]
    c.path(front, closed=True, fill=tint("energy", k), color="ink", width=0.9)
    c.path(side, closed=True, fill=tint("energy", max(k - 0.10, 0.0)), color="ink", width=0.9)
    c.path(top, closed=True, fill=tint("energy", min(k + 0.06, 0.95)), color="ink", width=0.9)
    line = tint("energy", 0.45) if k > 0.5 else tint("energy", 0.55)
    for f in (0.2, 0.4, 0.6, 0.8):
        c.path([(x + f * a, y + 0.03), (x + f * a, y + a - 0.03)], color=line, width=0.6)
        c.path([(x + f * a + 0.03, y + a + 0.03), (x + f * a + d - 0.03, y + a + d - 0.03)], color=line, width=0.6)


@figure("m1-08-opening-plate", size=(W, H),
        alt="Left, a sperm whale dives head down from the surface, where a person floats, small beside it. Right, three cubes of muscle, each darker than the one "
            "above: person 7 to 14 milligrams of myoglobin in a gram, horse 10 to 20, sperm whale 70 to 80.")
def plate(c):
    inch(c, W, H)
    wave = [(x, SEA + 0.025 * math.sin(9 * x)) for x in np.linspace(0, EDGE, 60)]
    for k, bottom in enumerate((SEA - 0.55, SEA - 1.25, SEA - 1.95, 0.0)):
        top = wave if k == 0 else [(0, last), (EDGE, last)]
        c.path([*top, (EDGE, bottom), (0, bottom)], closed=True, fill=tint("water", (0.86, 0.76, 0.66, 0.55)[k]), color=None)
        last = bottom
    c.path(wave, color="water", width=1.2)
    at = dict(tail=(2.42, 2.62), size=2.62, way=-127.0)
    grey, dark = tint("ink", 0.42), tint("ink", 0.18)
    c.spline(place(FLUKE, **at), closed=True, fill=grey, color=dark, width=0.8)
    c.spline(place(JAW, **at), closed=True, fill=tint("ink", 0.62), color=dark, width=0.7)
    c.spline(place(BACK + BELLY, **at), closed=True, fill=grey, color=dark, width=0.9)
    c.spline(place(FIN, **at), closed=True, fill=tint("ink", 0.32), color=dark, width=0.7)
    c.spline(place([(0.89, 0.022), (0.925, 0.014), (0.955, 0.030), (0.955, -0.016), (0.925, -0.004), (0.89, -0.016)], **at), closed=True, fill=grey, color=None)
    c.circle(place([(0.275, -0.040)], **at)[0], 0.016, fill="ink", color="ink")
    for u in (0.44, 0.50, 0.56):            # the wrinkles of the skin
        c.spline(place([(u, 0.05), (u + 0.05, 0.045), (u + 0.10, 0.052)], **at), color=dark, width=0.5)
    person(c, 0.62, SEA - 0.01, 0.28)
    a = 0.60
    for y, mid, name, mg in ((2.18, 10.5, "person", "7 to 14 mg"), (1.18, 15.0, "horse", "10 to 20 mg"), (0.18, 75.0, "sperm whale", "70 to 80 mg")):
        cube(c, 3.32, y, a, 1 - mid / 80)
        say(c, 4.24, y + 0.50, name, pos="right", gap=0)
        say(c, 4.24, y + 0.27, mg, pos="right", gap=0)
    say(c, 4.24, 3.22, "myoglobin in 1 g of muscle")
