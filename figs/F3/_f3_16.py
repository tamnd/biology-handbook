"""Helpers of the figures of F3, Chapter 16, "Who is it?"."""

import numpy as np
from bhb.figlib import tint

WAVE = r"$\text{wavenumber}/\mathrm{cm^{-1}}$"
SHIFT = r"$\text{shift}/\mathrm{ppm}$"
MASS = r"$m/z$"
PASCAL = {1: (1,), 2: (1, 1), 3: (1, 2, 1), 4: (1, 3, 3, 1)}


def scale(x0, x1, a, b):
    """From a value between a and b to a place between x0 and x1."""
    return lambda v: x0 + (x1 - x0) * (v - a) / (b - a)


def axis(c, x0, x1, y, at=None, ticks=(), label="", low=0.25):
    """A line under a chart with its ticks, and its words below them."""
    c.segment((x0, y), (x1, y), width=0.9)
    for v in ticks:
        c.segment((at(v), y), (at(v), y - 0.045), width=0.8)
        c.label((at(v), y - 0.07), str(v), pos="below", gap=0)
    if label:
        c.label(((x0 + x1) / 2, y - low), label, pos="below", gap=0)


def sticks(c, at, y, high, lines_, hi=(), width=2.2):
    """The lines of a mass spectrum: (mass, height from 0 to 100)."""
    for m, h in lines_:
        c.segment((at(m), y), (at(m), y + high * h / 100), width=width, color="accent" if m in hi else "ink")


def ring(c, p, r=0.09):
    """A round mark about the thing to look at."""
    c.circle(p, r, color="accent", width=1.2)


def light(c, at, y, high, dips, span=(4000, 500), width=1.2):
    """An infrared trace: the share of the light that passes. A dip is (place, depth from 0 to 1, half width)."""
    v = np.linspace(*span, 900)
    t = 1 - sum(d * np.exp(-(((v - p) / w) ** 2)) for p, d, w in dips)
    c.curve([(at(a), y + high * b) for a, b in zip(v, t, strict=True)], color="ink", width=width)


def signals(c, at, y, high, groups, gap=0.05, sharp=0.008, span=None, width=1.1):
    """An NMR trace. A signal is (shift, number of lines, area); the tall lines of a signal share its area."""
    x0, x1 = span
    x = np.linspace(x0, x1, 2400)
    s = np.zeros_like(x)
    for p, n, area in groups:
        k = PASCAL[n]
        for i, a in enumerate(k):
            s += area * a / sum(k) / (1 + ((x - at(p) - gap * (i - (n - 1) / 2)) / sharp) ** 2)
    keep = [0]
    for i in range(1, len(x) - 1):
        if abs(s[i] - s[keep[-1]]) > 0.004 or i % 40 == 0 or (s[i] - s[i - 1]) * (s[i + 1] - s[i]) < 0:
            keep.append(i)
    c.polyline([(x[i], y + high * s[i]) for i in [*keep, len(x) - 1]], width=width)


def column(c, p, wide=0.24, high=0.9, bands=((0.72, "rna"), (0.45, "plastid"), (0.2, "membrane")), thick=0.09):
    """A glass column with its bands; p is the middle of its foot, a band is (height as a share, colour)."""
    x, y = p
    c.rounded_rect(x - wide / 2, y, x + wide / 2, y + high, 0.05, fill="white", color="ink", width=1.0)
    for share, color in bands:
        yy = y + share * high
        c.path(
            [
                (x - wide / 2 + 0.01, yy - thick / 2),
                (x + wide / 2 - 0.01, yy - thick / 2),
                (x + wide / 2 - 0.01, yy + thick / 2),
                (x - wide / 2 + 0.01, yy + thick / 2),
            ],
            closed=True,
            fill=tint(color, 0.25),
            color=None,
        )
    c.segment((x, y), (x, y - 0.1), width=1.6)


def vial(c, p, s=1.0, mark=True):
    """A small vial of a clear liquid; p is its middle."""
    x, y = p
    c.path(
        [
            (x - 0.2 * s, y - 0.33 * s),
            (x + 0.2 * s, y - 0.33 * s),
            (x + 0.2 * s, y + 0.08 * s),
            (x - 0.2 * s, y + 0.08 * s),
        ],
        closed=True,
        fill=tint("water", 0.75),
        color=None,
    )
    c.path(
        [
            (x - 0.12 * s, y + 0.33 * s),
            (x - 0.12 * s, y + 0.24 * s),
            (x - 0.2 * s, y + 0.16 * s),
            (x - 0.2 * s, y - 0.33 * s),
            (x + 0.2 * s, y - 0.33 * s),
            (x + 0.2 * s, y + 0.16 * s),
            (x + 0.12 * s, y + 0.24 * s),
            (x + 0.12 * s, y + 0.33 * s),
        ],
        color="ink",
        width=1.2,
    )
    c.rounded_rect(
        x - 0.15 * s, y + 0.33 * s, x + 0.15 * s, y + 0.43 * s, 0.02, fill=tint("ink", 0.6), color="ink", width=0.9
    )
    if mark:
        c.text((x, y - 0.13 * s), "?", pos="center", color="accent")


BUTANONE = {
    "mass": ((15, 8), (29, 22), (43, 100), (57, 7), (72, 26)),
    "light": ((2980, 0.5, 60), (1715, 0.9, 28), (1365, 0.45, 28), (1170, 0.5, 30), (950, 0.2, 25)),
    "signals": ((2.45, 4, 2), (2.14, 1, 3), (1.06, 3, 3)),
}


def four_charts(c, kind, wide, high, words=True):
    """One of the four charts of butanone in a frame `wide` by `high` about (0, 0); its line is at the foot."""
    x0, x1, y = -wide / 2, wide / 2, -high / 2
    if kind == "mass":
        at = scale(x0, x1, 8, 80)
        axis(c, x0, x1, y, label=MASS if words else "", low=0.05)
        sticks(c, at, y, high * 0.95, BUTANONE["mass"], hi=(72,), width=2.0)
        ring(c, (at(72), y + high * 0.95 * 0.26), 0.075)
    elif kind == "light":
        at = scale(x0, x1, 4000, 500)
        axis(c, x0, x1, y, label=r"$\text{wavenumber}$" if words else "", low=0.05)
        light(c, at, y + 0.04, high * 0.86, BUTANONE["light"])
        ring(c, (at(1715), y + 0.04 + high * 0.13), 0.085)
    elif kind == "signals":
        at = scale(x0, x1, 3.0, 0.5)
        axis(c, x0, x1, y, label=r"$\text{shift}$" if words else "", low=0.05)
        signals(c, at, y + 0.02, high * 0.29, BUTANONE["signals"], gap=0.04, span=(x0, x1))
        for p, h in ((2.45, 0.2), (1.06, 0.36)):
            ring(c, (at(p), y + 0.02 + high * h), 0.105)
    else:
        column(c, (0, y), 0.24, high * 0.98)
