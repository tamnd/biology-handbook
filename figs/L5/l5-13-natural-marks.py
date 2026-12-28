"""L5, Chapter 13, fig:l5-13-natural-marks (06-counting-without-catching.md). Three marks of nature, each seen twice. A drawing: the patterns are made up."""

import numpy as np

from _l5_13 import BLUE, BROWN, CODE, lines, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.6
X = (0.88, 2.645, 4.41)
A, B = 0.8, 0.5            # half the width and half the height of a picture
TOP, BOTTOM = 2.72, 1.02
GREY = tint("ink", 0.45)


def frame(c, x, y, fill):
    c.polygon([(x - A, y - B), (x + A, y - B), (x + A, y + B), (x - A, y + B)], fill=fill, color=None)


def edge(c, x, y):
    """The white edge of the picture, over all that stands out, and its line."""
    for a, b, p, q in ((-A - 0.07, A + 0.07, B, B + 0.09), (-A - 0.07, A + 0.07, -B - 0.09, -B), (-A - 0.07, -A, -B, B), (A, A + 0.07, -B, B)):
        c.polygon([(x + a, y + p), (x + b, y + p), (x + b, y + q), (x + a, y + q)], fill="white", color=None)
    c.path([(x - A, y - B), (x + A, y - B), (x + A, y + B), (x - A, y + B), (x - A, y - B)], color="ink", width=1.0)


SPOTS = [(-0.62, 0.3, 4), (-0.44, 0.36, 5), (-0.25, 0.27, 4), (-0.52, 0.12, 5), (-0.3, 0.06, 4), (-0.64, -0.08, 4), (-0.43, -0.14, 6), (-0.2, -0.1, 4), (-0.08, 0.13, 5), (-0.02, 0.36, 4), (0.12, 0.02, 4),
         (0.08, -0.22, 5), (-0.27, -0.32, 4), (-0.58, -0.32, 5)]


def shark(c, x, y, shift=(0.0, 0.0), angle=0.0):
    """The flank behind the head: pale spots between pale bars, and the five gill slits on the right."""
    ca, sa = np.cos(np.radians(angle)), np.sin(np.radians(angle))

    def at(p):
        p = np.asarray(p, float)
        return np.stack([x + shift[0] + ca * p[..., 0] - sa * p[..., 1], y + shift[1] + sa * p[..., 0] + ca * p[..., 1]], axis=-1)
    frame(c, x, y, tint("ink", 0.35))
    for u, v, r in SPOTS:
        q = at((u, v))
        c.circle((q[0], q[1]), 0.0085 * r, color=None, fill="white", n=16)
    t = np.linspace(-0.44, 0.44, 9)
    for k in range(5):
        c.spline(at(np.stack([0.3 + 0.085 * k - 0.05 * (t / 0.4) ** 2, 0.62 * t + 0.02], axis=1)), color="ink", width=1.6)
    edge(c, x, y)


FIRST = [(-0.66, 0.05, 1, 0.02), (-0.47, -0.04, 1, -0.03), (-0.27, 0.06, 2, 0.04), (-0.05, -0.02, 1, -0.02), (0.15, 0.05, 1, 0.05), (0.36, -0.03, 2, 0.02), (0.6, 0.03, 1, -0.03)]
SECOND = [(-0.6, -0.05, 2, -0.03), (-0.34, 0.05, 1, 0.05), (-0.2, -0.07, 1, 0.03), (0.02, 0.04, 2, -0.04), (0.28, -0.06, 1, -0.02), (0.44, 0.06, 1, 0.04), (0.64, -0.04, 2, 0.02)]


def tiger(c, x, y, stripes):
    """The flank of a tiger: stripes from the back and from the belly, one or two together."""
    frame(c, x, y, tint(BROWN, 0.45))
    c.polygon([(x - A, y - B), (x + A, y - B), (x + A, y - 0.36), (x - A, y - 0.36)], fill=tint(BROWN, 0.8), color=None)
    for u, v, two, lean in stripes:
        for m in range(two):
            for sign, start, reach in ((1, 0.54, 0.46), (-1, 0.54, 0.34)):
                q = np.linspace(0, 1, 9)
                mid = u + 0.1 * m + lean * np.sin(5 * q + v * 20) + (0.05 if sign < 0 else 0)
                yy = sign * (start - (reach + v * sign - 0.05 * m) * q)
                half = 0.034 * (1 - q) ** 0.6
                pts = np.vstack([np.stack([x + mid - half, y + yy], axis=1), np.stack([x + mid + half, y + yy], axis=1)[::-1]])
                c.polygon(pts, fill="ink", color=None)
    edge(c, x, y)


def fin(c, x, y, notches):
    """The back fin of a dolphin over the water, the rear edge on the right."""
    frame(c, x, y, tint(BLUE, 0.85))
    c.polygon([(x - A, y - B), (x + A, y - B), (x + A, y - 0.3), (x - A, y - 0.3)], fill=tint(BLUE, 0.45), color=None)
    t = np.linspace(0, 1, 40)
    front = np.stack([-0.52 + 0.72 * t, -0.3 + 0.68 * np.sin(np.pi / 2 * t) ** 1.15], axis=1)
    back = np.stack([0.2 + 0.02 * t - 0.16 * np.sin(np.pi * t) + 0.1 * t ** 2, 0.38 - 0.68 * t], axis=1)
    for at, size in notches:
        for k, q in enumerate(t):
            gap = max(0.0, 1 - abs(q - at) / 0.055)
            back[k, 0] -= size * gap
    u = np.linspace(-A, A, 30)
    hump = -0.25 - 0.17 * (np.abs(u - 0.05) / A) ** 1.7
    c.polygon([(x - A, y - B), *zip(x + u, y + hump), (x + A, y - B)], fill=GREY, color=None)
    c.path(np.stack([x + u, y + hump], axis=1), color="ink", width=0.9)
    front = np.vstack([(-0.575, -0.36), front])
    c.polygon(np.vstack([front, back[1:], (0.24, -0.45), (-0.5, -0.45)]) + (x, y), fill=GREY, color=None)
    c.path(np.vstack([front, back[1:]]) + (x, y), color="ink", width=0.9)
    edge(c, x, y)


@figure("l5-13-natural-marks", size=(W, H), aspect="equal",
        alt="A drawing in three columns with two rows. The top row is the first picture and the bottom row the second. Left, pale spots of a whale shark, the same in both rows. Middle, dark"
            " stripes of a tiger, different in the two rows. Right, the back fin of a dolphin with two notches; the lower fin has the same two and a new third one. Signs between the rows read"
            " same, not the same, and same, with a new nick.")
def natural_marks(c):
    c.view(0, W, 0, H)
    shark(c, X[0], TOP)
    shark(c, X[0], BOTTOM, shift=(0.03, -0.02), angle=5)
    tiger(c, X[1], TOP, FIRST)
    tiger(c, X[1], BOTTOM, SECOND)
    fin(c, X[2], TOP, [(0.3, 0.07), (0.52, 0.05)])
    fin(c, X[2], BOTTOM, [(0.3, 0.07), (0.52, 0.05), (0.75, 0.09)])
    for x, name in zip(X, ("whale shark", "tiger", "dolphin")):
        say(c, x, 3.42, name)
    mid = (TOP + BOTTOM) / 2
    for x, words in zip(X, (["same"], ["not the same"], ["same,", "with a new nick"])):
        lines(c, x, mid + 0.083 * (len(words) - 1), words, color="accent")
    say(c, W / 2, 0.3, "above the first picture, below the second", color="mutedtext")
