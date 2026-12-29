"""P1, Chapter 5, fig:p1-05-summary (summary.md). Search, let in, hold."""

import numpy as np

from _p1_05 import GREEN, GREY, SOFT, SOIL, STEM, XYLEM, band, head, line, oval, ray, say, thread, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.70
EDGES = [(0.02, 1.74), (1.82, 3.54), (3.62, W - 0.02)]


def search(c, x):
    c.polygon([(x - 0.80, 1.14), (x + 0.80, 1.14), (x + 0.80, 1.72), (x - 0.80, 1.72)], fill=tint("series1", 0.72), color=None)
    p = sh.spline([(x, 2.36), (x + 0.02, 1.8), (x - 0.02, 1.2), (x, 0.76)], 14)
    for y in np.linspace(1.25, 1.69, 9):
        for s in (-1, 1):
            line(c, (x, y), (x + s * 0.30, y - 0.02), (x + s * 0.62, y - 0.08), color="ink", width=0.8)
    for y in (2.22, 2.00):
        for s in (-1, 1):
            line(c, (x, y), (x + s * 0.12, y - 0.02), (x + s * 0.22, y - 0.06), color="ink", width=0.8)
    for y in np.linspace(0.90, 1.08, 4):
        for s in (-1, 1):
            c.path([(x, y), (x + s * 0.17, y)], color="ink", width=0.7)
    n = sh.normals(p)
    half = 0.065 * np.sqrt(np.clip((1 - np.linspace(0, 1, len(p))) * 9, 0, 1))[:, None]
    c.polygon(np.vstack([p + n * half, (p - n * half)[::-1]]), fill="white", color="ink", width=0.9)
    c.polygon(oval(x, 0.79, 0.075, 0.06), fill=GREY, color="ink", width=0.8)
    say(c, x, 0.42, "more side roots in")
    say(c, x, 0.20, "a rich spot")


def let_in(c, x):
    y = 1.52
    c.polygon(oval(x, y, 0.76, n=80), fill=SOFT, color="ink", width=1.0)
    m = 14
    for k in range(m):
        c.polygon(band(x, y, 0.30, 0.48, 360 / m * (k + 0.5), 360 / m * (k + 1.5), n=5), fill="white", color="ink", width=0.7)
        a = 360 / m * (k + 0.5)
        c.path([ray((x, y), a, 0.33), ray((x, y), a, 0.45)], color="ink", width=3.2)
    c.polygon(oval(x, y, 0.295), fill="white", color=None)
    c.circle((x, y), 0.15, fill=XYLEM, color="ink", width=0.8)
    c.arrow((x + 0.81, y), (x + 0.17, y), color="water", width=1.3)
    say(c, x, 0.42, "past the seal only")
    say(c, x, 0.20, "through a cell")


def hold(c, x):
    top = 1.62
    c.polygon([(x - 0.80, 0.68), (x + 0.80, 0.68), (x + 0.80, top), (x - 0.80, top)], fill=SOIL, color=None)
    c.path([(x - 0.80, top), (x + 0.80, top)], color="ink", width=1.0)
    y = top + 0.08
    for u in np.linspace(-1, 1, 11):
        d = 0.92 * (1 - 0.35 * abs(u) ** 1.5)
        thread(c, [(x + 0.08 * u, y), (x + 0.38 * u, y - 0.5 * d), (x + 0.66 * u, y - d)], 1.5)
    for u in np.linspace(-1, 1, 7):
        line(c, (x + 0.06 * u, y - 0.02), (x + 0.16 * u, y + 0.20), (x + 0.44 * u, y + 0.40 - 0.10 * abs(u)), color=GREEN if int(round(3 * u)) % 2 else STEM, width=2.2)
    c.arrow((x, y + 0.36), (x, y + 0.66), color="ink", width=2.4)
    say(c, x, 0.42, "many ropes, tight")
    say(c, x, 0.20, "at the same time")


@figure("p1-05-summary", size=(W, H), aspect="equal",
        alt="Three panels. Search: a root tip with cap and hairs, and side roots that are dense in a rich spot. Let in: a ring of cells with dark bands around a strand, with an arrow "
            "that passes through a cell. Hold: a tuft of roots pulled upwards like ropes.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("Search", "Let in", "Hold"), (search, let_in, hold), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
