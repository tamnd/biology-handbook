"""E4, Chapter 1, fig:e4-01-siccar-strip (01-red-rock-on-grey.md). Five steps to the cliff at Siccar Point."""

import numpy as np

from _e4_01 import CODE, GREY, RED, RED2, SEA, curve, rect, say, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 5
W, H = w(1), 3.5
PW, PH = 1.62, 1.16


def beds_flat(x0, y0, x1, tops):
    lo = y0
    for k, t in enumerate(tops):
        yield rect(x0, lo, x1, y0 + t), GREY[k % 5]
        lo = y0 + t


def steep(c, x0, y0, region, lean=0.14, gap=0.135):
    """Grey beds on end, cut to the region."""
    n = int(PW / gap) + 6
    shapes = []
    for k in range(-3, n):
        a = x0 + gap * k + 0.03 * np.sin(1.7 * k)
        b = x0 + gap * (k + 1) + 0.03 * np.sin(1.7 * (k + 1))
        bow = 0.05
        ys = np.linspace(0, PH + 0.1, 9)
        dx = lean * ys / PH + bow * np.sin(ys / PH * 3.0)
        left = np.stack([a + dx, y0 - 0.02 + ys], axis=1)
        right = np.stack([b + dx, y0 - 0.02 + ys], axis=1)
        shapes.append((np.concatenate([left, right[::-1]]), GREY[(k * 3) % 5]))
    for p, f in shapes:
        c.shapes([p], color="ink", width=0.4, fill=f, spline=False, clip=np.array(region, float))


def worn(x0, y0, high=0.5):
    """The worn surface: a wavy line across the panel."""
    xs = np.linspace(0, PW, 9)
    ys = y0 + high + np.array([0.02, 0.06, 0.01, -0.04, 0.03, 0.055, 0.0, -0.03, 0.02])
    return curve(np.stack([x0 + xs, ys], axis=1), n=6)


def rubble(c, line, n=9, turn=0.0):
    r = sh.rng("e4-01-rubble", 3)
    for k in range(n):
        j = int((k + 0.6) / n * (len(line) - 1))
        x, y = line[j]
        s = 0.028 + 0.018 * r.rand()
        a = 2 * np.pi * (np.arange(5) + 0.4 * r.rand(5)) / 5
        c.polygon(np.stack([x + s * 1.25 * np.cos(a), y + 0.055 + s * np.sin(a)], axis=1), fill=GREY[0], color="ink", width=0.4)


def one(c, x, y):
    c.polygon(rect(x, y, x + PW, y + 0.95), fill=SEA, color=None, width=0)
    for p, f in beds_flat(x, y, x + PW, (0.12, 0.2, 0.33, 0.41, 0.54)):
        c.polygon(p, fill=f, color="ink", width=0.4)
    c.path([(x, y + 0.95), (x + PW, y + 0.95)], color="water", width=1.1)
    r = sh.rng("e4-01-grains", 5)
    for _ in range(16):
        c.circle((x + 0.06 + (PW - 0.12) * r.rand(), y + 0.6 + 0.3 * r.rand()), 0.011, fill="ink", color=None, n=12)


def two(c, x, y):
    a, b = x + 0.3, x + PW - 0.3
    xs = np.linspace(a, b, 60)
    wave = 0.2 * np.sin(2 * np.pi * (xs - a) / 0.44 + 0.6)
    lines = [y + d + wave for d in (0.0, 0.14, 0.27, 0.42, 0.52, 0.68)]
    region = np.array(rect(a, y, b, y + PH), float)
    low = np.full_like(xs, y - 0.3)
    for k, top in enumerate(lines):
        base = low if k == 0 else lines[k - 1]
        p = np.concatenate([np.stack([xs, base], axis=1), np.stack([xs, top], axis=1)[::-1]])
        c.shapes([p], color="ink", width=0.4, fill=GREY[k % 5], spline=False, clip=region)
    c.arrow((x + 0.02, y + 0.4), (a - 0.03, y + 0.4), color="ink", width=2.0)
    c.arrow((x + PW - 0.02, y + 0.4), (b + 0.03, y + 0.4), color="ink", width=2.0)


def three(c, x, y):
    line = worn(x, y)
    steep(c, x, y, np.concatenate([line, [(x + PW, y), (x, y)]]))
    c.path(line, color="ink", width=1.4)
    r = sh.rng("e4-01-rain", 2)
    for i in range(9):
        for j in range(3):
            px, py = x + 0.1 + 0.175 * i + 0.05 * r.rand() + 0.04 * j, y + 0.68 + 0.16 * j + 0.03 * r.rand()
            c.segment((px, py), (px + 0.035, py + 0.085), color="water", width=0.9)


def four(c, x, y):
    line = worn(x, y)
    steep(c, x, y, np.concatenate([line, [(x + PW, y), (x, y)]]))
    top = y + 0.98
    c.polygon(np.concatenate([line, [(x + PW, top), (x, top)]]), fill=RED, color=None, width=0)
    c.polygon(rect(x, y + 0.72, x + PW, y + 0.86), fill=RED2, color=None, width=0)
    for t in (0.72, 0.86, 0.98):
        c.segment((x, y + t), (x + PW, y + t), color="ink", width=0.4)
    rubble(c, line)
    c.path(line, color="ink", width=1.4)


def five(c, x, y):
    sea = y + 0.2
    c.shapes([rect(x + 1.2, y, x + PW, sea)], fill=SEA, color=None, width=0, spline=False)
    c.segment((x + 1.37, sea), (x + PW, sea), color="water", width=1.1)
    tilt = lambda p: np.asarray(p, float) + np.stack([np.zeros(len(p)), 0.13 * (x + 0.6 - np.asarray(p, float)[:, 0])], axis=1)  # noqa: E731
    face = np.array([(x, y), (x + 1.4, y), (x + 1.36, y + 0.17), (x + 1.27, y + 0.24), (x + 1.29, y + 0.42), (x + 1.17, y + 0.52), (x + 1.2, y + 0.72), (x + 1.12, y + 0.8), (x + 1.1, y + 0.93),
                     (x + 0.8, y + 0.99), (x + 0.4, y + 1.05), (x, y + 1.08)])
    line = tilt(worn(x, y))
    steep(c, x, y, face)
    red = np.concatenate([line, [(x + PW, y + 1.3), (x, y + 1.3)]])
    c.shapes([red], color=None, width=0, fill=RED, spline=False, clip=face)
    band = tilt(rect(x, y + 0.72, x + PW, y + 0.86))
    c.shapes([band], color="ink", width=0.4, fill=RED2, spline=False, clip=face)
    rubble(c, line[line[:, 0] < x + 1.16], n=7)
    c.shapes([line], color="ink", width=1.4, spline=False, closed=False, clip=face)
    c.polygon(face, fill=None, color="ink", width=0.9)


TITLES = [["beds settle"], ["beds are folded"], ["the top is worn away"], ["red sand comes"], ["tilted, lifted, cut"]]


@figure("e4-01-siccar-strip", size=(W, H), aspect="equal",
        alt="Five drawings: flat grey beds under water, folded beds, a worn surface under rain, a flat red bed on it with grey pieces, and a cliff by the sea.")
def strip(c):
    c.view(0, W, 0, H)
    gap = (W - 3 * PW) / 2 - 0.005
    xs = [0.005 + k * (PW + gap) for k in range(3)]
    mid = (W - 2 * PW - 0.35) / 2
    places = [(xs[0], 2.24), (xs[1], 2.24), (xs[2], 2.24), (mid, 0.4), (mid + PW + 0.35, 0.4)]
    for k, ((x, y), draw, t) in enumerate(zip(places, (one, two, three, four, five), TITLES, strict=True)):
        draw(c, x, y)
        say(c, x + PW / 2, y - 0.17, f"{k + 1}~~{t[0]}")
