"""A1, Chapter 8, fig:a1-08-bristle-worms (section 4). Three bristle worms: a hunter, a filterer and a worm with bacteria. Not to one scale."""

import math

import numpy as np

from _a1_08 import FAINT, GREY, PALE, SHADE, curve, head, lead, line, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55


def hunter(c):
    n = 200
    p = curve([(0.50, 0.42), (0.98, 0.72), (0.96, 1.25), (0.48, 1.62), (0.50, 2.12), (0.80, 2.50)], n)
    nr = sh.normals(p)
    t = np.linspace(0, 1, n)
    v = 0.20 * np.clip(t / 0.35, 0.03, 1) ** 0.5
    for u in np.linspace(0.03, 0.965, 34):
        k = int(u * (n - 1))
        d = (p[min(k + 1, n - 1)] - p[k - 1])
        d = d / np.hypot(*d)
        for m in (1, -1):
            a = p[k] + m * nr[k] * v[k] * 0.45
            b = p[k] + m * nr[k] * (v[k] * 0.5 + 0.10 * min(1, 0.3 + 2 * u)) - d * 0.02
            c.polygon([a + d * 0.024, b + d * 0.008, b - d * 0.012, a - d * 0.024], fill=SHADE, color="ink", width=0.5)
            c.path([b, b + m * nr[k] * 0.045 - d * 0.02], color="ink", width=0.5)
    c.polygon(sh.tube(p, v), fill=PALE, color="ink", width=0.8)
    for u in np.linspace(0, 1, 36)[1:-1]:
        k = int(u * (n - 1))
        c.path([p[k] + nr[k] * v[k] / 2, p[k] - nr[k] * v[k] / 2], color="ink", width=0.45)
    e, a = p[-1], 42.0
    q = lambda pts: sh.place(pts, e, a, 1.0)
    for m in (1, -1):
        for pts in ([(0.05, 0.10), (0.05, 0.26), (-0.10, 0.36)], [(0.10, 0.10), (0.20, 0.22), (0.18, 0.36)], [(0.20, 0.03), (0.30, 0.05), (0.38, 0.07)]):
            line(c, *q([(x, m * y) for x, y in pts]), width=1.1)
    c.polygon(q(sh.blob(0.14, 0.13, 0, n=40, power=2.4) + np.array([0.08, 0])), fill=SHADE, color="ink", width=0.9)
    for m in (1, -1):
        for x in (0.06, 0.14):
            c.circle(q([(x, m * (0.05 if x < 0.1 else 0.06))])[0], 0.018, fill="ink", color=None)
    say(c, 1.02, 3.08, "feelers", pos="center")
    lead(c, (1.02, 2.97), (1.02, 2.85))
    say(c, 0.02, 1.02, "paddles", pos="right")
    lead(c, (0.56, 1.02), (0.88, 1.02))


def filterer(c):
    x, y0 = 2.55, 1.32
    c.polygon([(1.86, 0.40), (3.30, 0.40), (3.30, y0), (1.86, y0)], fill=FAINT, color=None)
    c.segment((1.86, y0), (3.30, y0), color="ink", width=1.0)
    c.polygon([(x - 0.085, 0.50), (x + 0.085, 0.50), (x + 0.085, 2.02), (x - 0.085, 2.02)], fill="white", color="ink", width=1.0)
    c.polygon([(x - 0.05, 0.56), (x + 0.05, 0.56), (x + 0.05, 2.08), (x - 0.05, 2.08)], fill=PALE, color="ink", width=0.7)
    for y in np.arange(0.62, 2.06, 0.06):
        c.segment((x - 0.05, y), (x + 0.05, y), color="ink", width=0.4)
    for m in (1, -1):
        for a in np.linspace(18, 82, 9):
            r = 0.72 - 0.05 * abs(a - 50) / 32
            t = math.radians(a)
            p = curve([(x + m * 0.03, 2.08), (x + m * (0.03 + 0.25 * r * math.cos(t) * 0.8), 2.08 + 0.42 * r * math.sin(t) + 0.05), (x + m * (0.03 + r * math.cos(t) * 0.92), 2.08 + r * math.sin(t) + 0.06)], 30)
            c.path(p, color="ink", width=1.0)
            nr = sh.normals(p)
            for k in range(9, 30, 3):
                c.path([p[k] + nr[k] * 0.022, p[k] - nr[k] * 0.022], color="accent", width=1.2)
    say(c, 1.90, 1.66, "tube", pos="right")
    lead(c, (2.20, 1.66), (x - 0.10, 1.66))
    say(c, 2.55, 3.08, "crown")


def partner(c):
    x = 4.10
    c.segment((3.52, 0.42), (4.72, 0.42), color="ink", width=1.0)
    wall = tint("muted", 0.70)
    for m in (1, -1):
        c.polygon([(x + m * 0.20, 0.44), (x + m * 0.27, 0.44), (x + m * 0.27, 2.42), (x + m * 0.20, 2.42)], fill=wall, color="ink", width=0.7)
    c.polygon([(x - 0.20, 0.44), (x + 0.20, 0.44), (x + 0.20, 0.50), (x - 0.20, 0.50)], fill=wall, color="ink", width=0.7)
    plume = sh.spline([(x - 0.06, 2.50), (x - 0.17, 2.68), (x - 0.18, 2.90), (x - 0.07, 3.06), (x, 3.08), (x + 0.07, 3.06), (x + 0.18, 2.90), (x + 0.17, 2.68), (x + 0.06, 2.50)], 8)
    c.polygon(plume, fill=SHADE, color="accent", width=1.0)
    for y in np.arange(2.60, 3.02, 0.055):
        for m in (1, -1):
            c.path([(x, y), (x + m * 0.13, y + 0.045)], color="accent", width=0.7)
    c.segment((x, 2.50), (x, 3.05), color="accent", width=1.4)
    c.polygon([(x - 0.15, 0.92), (x + 0.15, 0.92), (x + 0.15, 2.26), (x - 0.15, 2.26)], fill="white", color="ink", width=0.8)
    rs = sh.rng("a1-08", "bacteria")
    pts = [(x + u + rs.uniform(-0.012, 0.012), y + rs.uniform(-0.012, 0.012)) for j, y in enumerate(np.arange(0.99, 2.22, 0.062)) for u in (np.arange(-0.105, 0.12, 0.07) + (0.02 if j % 2 else -0.01))]
    c.stipple(pts, 0.032, color="accent", layer=2)
    c.polygon([(x - 0.17, 2.24), (x + 0.17, 2.24), (x + 0.19, 2.50), (x - 0.19, 2.50)], fill=GREY, color="ink", width=0.8)
    for k in range(6):
        h = 0.12 - 0.012 * k
        y = 0.92 - 0.058 * (k + 1)
        for m in (1, -1):
            c.path([(x + m * h, y + 0.03), (x + m * (h + 0.035), y + 0.02)], color="ink", width=0.6)
        c.rounded_rect(x - h, y, x + h, y + 0.058, 0.015, fill=PALE, color="ink", width=0.7)
    for y, words, u in ((2.82, "plume", 0.19), (2.36, "collar", 0.18), (1.55, "trunk", 0.16), (0.72, "tail", 0.12)):
        lead(c, (x + u, y), (4.52, y))
        say(c, 4.54, y, words, pos="right")


@figure("a1-08-bristle-worms", size=(W, H), aspect="equal",
        alt="Three panels. Panel a, a hunter: a ragworm from above with a head with feelers and four eyes and many rings with paddles. Panel b, a filterer: a "
            "peacock worm in an upright tube in the mud, with a crown of feathers in two halves above the tube. Panel c, a worm with partners: a giant tube worm "
            "with a plume, a short collar and a long trunk filled with dots for bacteria, and a short tail piece with narrow rings at the bottom of its tube.")
def worms(c):
    c.view(0, W, 0, H)
    hunter(c)
    filterer(c)
    partner(c)
    for x, words in ((0.80, "(a) hunter"), (2.55, "(b) filterer"), (4.30, "(c) with bacteria")):
        head(c, x, H - 0.12, words)
    for x, words in ((0.80, "Alitta"), (2.55, "Sabella"), (4.30, "Riftia")):
        say(c, x, 0.14, r"\textit{" + words + "}")
