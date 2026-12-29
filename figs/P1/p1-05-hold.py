"""P1, Chapter 5, fig:p1-05-hold (section 6). Three ways to hold: hairs, ropes, boards."""

import numpy as np

from _p1_05 import GREEN, GREY, PALE, SOIL, STEM, grains, line, oval, say, thread, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95
PW, PH = 1.72, 2.62


def seedling(c):
    x, top = 0.86, 2.02
    c.polygon([(0, 0), (PW, 0), (PW, top), (0, top)], fill=SOIL, color=None)
    c.path([(0, top), (PW, top)], color="ink", width=1.0)
    grains(c, [(0.26, 1.78, 0.14), (0.40, 1.36, 0.15), (0.24, 0.98, 0.14), (0.44, 0.66, 0.13), (1.44, 1.80, 0.13), (1.32, 1.42, 0.14), (1.50, 1.04, 0.15), (1.28, 0.70, 0.13), (0.22, 0.40, 0.14), (1.46, 0.36, 0.15), (0.56, 0.22, 0.12)], "hold")
    p = sh.spline([(x, top + 0.06), (x + 0.01, 1.5), (x - 0.01, 1.0), (x, 0.52)], 10)
    for s in (-1, 1):
        for k, y in enumerate(np.linspace(1.12, 1.76, 8)):
            line(c, (x + s * 0.05, y), (x + s * 0.18, y + 0.02 * (-1) ** k), (x + s * (0.31 - 0.03 * (k % 2)), y - 0.02), color="ink", width=2.0)
            line(c, (x + s * 0.05, y), (x + s * 0.18, y + 0.02 * (-1) ** k), (x + s * (0.30 - 0.03 * (k % 2)), y - 0.02), color="white", width=1.0)
    n = sh.normals(p)
    half = 0.075 * np.sqrt(np.clip((1 - np.linspace(0, 1, len(p))) * 6, 0, 1))[:, None]
    c.polygon(np.vstack([p + n * half, (p - n * half)[::-1]]), fill="white", color="ink", width=0.9)
    c.polygon(oval(x, top + 0.14, 0.17, 0.12), fill=PALE, color="ink", width=0.9)
    c.arrow((x, 0.46), (x, 0.10), color="ink", width=2.4)


def tuft(c):
    x, top = 0.86, 1.52
    c.polygon([(0, 0), (PW, 0), (PW, top), (0, top)], fill=SOIL, color=None)
    c.path([(0, top), (PW, top)], color="ink", width=1.0)
    y = top + 0.10
    for u in np.linspace(-1, 1, 11):
        d = 1.18 * (1 - 0.35 * abs(u) ** 1.5)
        thread(c, [(x + 0.08 * u, y), (x + 0.40 * u, y - 0.5 * d), (x + 0.68 * u, y - d)], 1.5)
    for u in np.linspace(-1, 1, 9):
        line(c, (x + 0.07 * u, y - 0.02), (x + 0.18 * u, y + 0.36), (x + 0.46 * u, y + 0.62 - 0.14 * abs(u)), color=GREEN if int(round(4 * u)) % 2 else STEM, width=2.2)
    c.arrow((x, y + 0.62), (x, PH - 0.02), color="ink", width=2.4)


def tree(c):
    x, top = 0.92, 0.78
    c.polygon([(0, 0), (PW, 0), (PW, top), (0, top)], fill=SOIL, color=None)
    c.path([(0, top), (PW, top)], color="ink", width=1.0)
    for s in (-1, 1):
        thread(c, [(x + s * 0.34, top - 0.02), (x + s * 0.52, top - 0.14), (x + s * 0.70, top - 0.30)], 2.4)
        thread(c, [(x + s * 0.34, top - 0.02), (x + s * 0.42, top - 0.28), (x + s * 0.40, top - 0.52)], 2.0)
    thread(c, [(x, top), (x + 0.01, top - 0.3), (x, top - 0.58)], 3.0)
    c.polygon([(x - 0.56, top), *sh.spline([(x - 0.56, top + 0.02), (x - 0.26, top + 0.18), (x - 0.11, top + 0.52), (x - 0.085, top + 0.95)], 8), *sh.spline([(x + 0.085, top + 0.95), (x + 0.11, top + 0.52), (x + 0.26, top + 0.18), (x + 0.56, top + 0.02)], 8), (x + 0.56, top)], fill=GREY, color="ink", width=0.9)
    for s in (-1, 1):
        c.path([(x + s * 0.03, top + 0.02), (x + s * 0.045, top + 0.60)], color="ink", width=0.6)
    c.polygon(sh.blob(0.62, 0.40, rough=0.07, rs=sh.rng("p1-05", "crown"), n=60, modes=(5, 9)) + [x, 2.10], fill=GREEN, color="ink", width=0.8)
    c.arrow((0.01, 1.55), (0.42, 1.55), color="ink", width=2.4)
    c.arrow((x - 0.62, top + 0.06), (x - 0.62, top + 0.42), color="ink", width=1.6)
    c.arrow((x + 0.62, top + 0.42), (x + 0.62, top + 0.06), color="ink", width=1.6)
    say(c, 0.02, 1.36, "wind", pos="right")


@figure("p1-05-hold", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three panels. Panel a: a seedling root in soil; hairs behind the tip grip the grains, and an arrow at the tip points down. Panel b: a tuft of grass is pulled up by an "
            "arrow, and its many roots are stretched like ropes. Panel c: a tree with roots like boards at the foot of its trunk is pushed by the wind from the left; the roots on the "
            "left are pulled upwards, and those on the right are pressed into the soil.")
def hold(a, b, d):
    for c in (a, b, d):
        c.view(0, PW, 0, PH)
    seedling(a)
    tuft(b)
    tree(d)
    a.caption = "hairs grip"
    b.caption = "ropes"
    d.caption = "boards"
