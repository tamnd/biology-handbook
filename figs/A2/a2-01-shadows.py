"""A2, Chapter 1, fig:a2-01-shadows (Section 6). How a computer finds a slice from many shadows, in four panels. The object is made up: an ellipse with one dense and one empty circle."""

import numpy as np

from _a2_01 import FAINT, GREY, oval, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.15
X = [0.67 + 1.317 * k for k in range(4)]
Y = 1.22
BODY, BONE, GAS = (0.0, 0.0, 0.42, 0.30), (-0.16, -0.02, 0.10, 0.10), (0.18, 0.04, 0.09, 0.09)


def chord(e, t, a):
    """The length of the beam at the distance t from the middle inside the ellipse e; the beam has the direction a."""
    x, y, p, q = e
    n = np.array([-np.sin(a), np.cos(a)])
    r2 = (p * n[0]) ** 2 + (q * n[1]) ** 2
    d = t - x * n[0] - y * n[1]
    return 2 * p * q * np.sqrt(np.clip(r2 - d ** 2, 0, None)) / r2


def shadow(t, a):
    return chord(BODY, t, a) + 1.6 * chord(BONE, t, a) - chord(GAS, t, a)


def thing(c, x, y):
    c.polygon(oval(x, y, BODY[2], BODY[3]), fill=tint("ink", 0.80), color="ink", width=0.9)
    c.circle((x + BONE[0], y + BONE[1]), BONE[2], fill=GREY, color="ink", width=0.8)
    c.circle((x + GAS[0], y + GAS[1]), GAS[2], fill="white", color="ink", width=0.8)


def profile(c, x, y, a, far, high=0.42):
    """The shadow of the object behind it, as a filled curve on a line across the beam."""
    d, n = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
    t = np.linspace(-0.46, 0.46, 121)
    base = np.array([x, y]) + far * d
    pts = base + np.outer(t, n) + high * np.outer(shadow(t, a), d) * 0.62
    c.polygon(np.vstack([base - 0.46 * n, pts, base + 0.46 * n]), fill=tint("accent", 0.72), color=None)
    c.path(pts, color="accent", width=1.4)
    c.path([base - 0.46 * n, base + 0.46 * n], width=0.7)


PANELS = 4          # one step of the picture for each step of the mechanism


@figure("a2-01-shadows", size=(W, H), aspect="equal", alt="Four panels. One beam goes from above through an object with one dense and one empty circle to a detector. Many beams side by side give one shadow, drawn as a curve that is high under the dense circle and low under the empty one. Three shadows are taken from three directions. A grid of squares in shades of grey shows the slice that a computer finds.")
def shadows(c):
    c.view(0, W, 0, H)
    down = -np.pi / 2
    x = X[0]
    thing(c, x, Y)
    u = BONE[0]
    c.path([(x + u, 2.02), (x + u, 0.50)], color="accent", width=1.6, arrow="->")
    c.polygon([(x + u - 0.10, 0.36), (x + u + 0.10, 0.36), (x + u + 0.10, 0.46), (x + u - 0.10, 0.46)], fill=GREY, color="ink", width=0.8)
    say(c, x, 0.14, "1 one beam")
    x = X[1]
    thing(c, x, Y)
    for u in np.linspace(-0.40, 0.40, 9):
        c.path([(x + u, 2.02), (x + u, 1.62)], color="accent", width=0.9, arrow="->")
    profile(c, x, Y, down, 0.42)
    say(c, x, 0.14, "2 one shadow")
    x = X[2]
    thing(c, x - 0.04, Y + 0.02)
    for a in (down, np.radians(20), np.radians(130)):
        profile(c, x - 0.04, Y + 0.02, a, 0.44, 0.30)
    say(c, x, 0.14, "3 many shadows")
    x = X[3]
    n, step = 13, 0.076
    fine = (np.arange(6) + 0.5) / 6 - 0.5
    for i in range(n):
        for j in range(n):
            u, v = (i - n // 2) * step, (j - n // 2) * step
            p, q = np.meshgrid(u + step * fine, v + step * fine)
            inside = [((p - e[0]) / e[2]) ** 2 + ((q - e[1]) / e[3]) ** 2 < 1 for e in (BODY, BONE, GAS)]
            dense = float(np.mean(0.35 * inside[0] + 0.55 * inside[1] - 0.35 * inside[2]))
            c.polygon([(x + u - step / 2, Y + v - step / 2), (x + u + step / 2, Y + v - step / 2), (x + u + step / 2, Y + v + step / 2), (x + u - step / 2, Y + v + step / 2)], fill=tint("ink", 1 - dense) if dense > 0.02 else FAINT, color="white", width=0.3)
    say(c, x, 0.14, "4 the slice")
