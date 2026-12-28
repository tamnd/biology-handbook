"""Helpers shared by the figures of F12, Chapter 12, "Move, breathe, sweat". One unit of a drawing is one inch on the page.

A person is one unit tall, stands with the feet at y = 0 and looks to the right; `put` moves, mirrors and scales them.
"""

import numpy as np

from _f12_11 import face
from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "F12"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
SOFT = tint("ink", 0.62)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.45)

REST = 72                       # the pulse at rest of the made-up example
TOP = 128                       # at the end of the climb


def after(t):
    """The made-up pulse t minutes after the top of the stairs."""
    return REST + (TOP - REST) * np.exp(-np.asarray(t, float) / 1.4)


assert [round(float(after(t))) for t in (0, 1, 2, 3)] == [128, 99, 85, 79]


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def tube(c, q, pts, a, b, fill="white", width=0.9, n=10):
    """An arm or a leg from the thick end a to the thin end b."""
    p = sh.spline(list(pts), n)
    c.polygon(q(sh.tube(p, np.linspace(a, b, len(p)))), fill=fill, color="ink", width=width)


def shoe(c, q, ankle, turn=0.0, k=1.0):
    pts = sh.place(closed((-0.035, 0.02), (-0.03, -0.03), (0.03, -0.035), (0.10, -0.035), (0.10, -0.012), (0.04, 0.015), n=6), ankle, turn, 1.0)
    c.polygon(q(pts), fill="ink", color="ink", width=0.6 * k)


def person(c, q, hip, neck, front_arm, back_arm, front_leg, back_leg, skull, tilt=0.0, mouth=False, shirt=RED, k=1.0, carry=None, feet=(0.0, 0.0), legs=GREY):
    """A person from the side. Arms are (elbow, hand), legs (knee, ankle); `carry` draws what the front hand holds, before the hand."""
    shoulder = (neck[0] - 0.012, neck[1] - 0.045)
    tube(c, q, [shoulder, *back_arm], 0.055, 0.036, "white", 0.8 * k)
    tube(c, q, [hip, *back_leg], 0.105, 0.052, SOFT, 0.8 * k)
    shoe(c, q, back_leg[-1], feet[1], k)
    tube(c, q, [hip, *front_leg], 0.110, 0.055, legs, 0.9 * k)
    shoe(c, q, front_leg[-1], feet[0], k)
    h = lambda pts: q(sh.place(pts, skull, tilt, 0.155, True))  # noqa: E731
    face(c, h, "open", 0.75 * k)
    if mouth:
        c.polygon(h(oval(-0.345, -0.235, 0.050, 0.055, n=20)), fill="ink", color=None)
    c.polygon(h(closed((-0.39, 0.24), (-0.28, 0.45), (-0.04, 0.56), (0.24, 0.51), (0.43, 0.32), (0.48, 0.08), (0.42, -0.16), (0.28, -0.22), (0.20, -0.04), (0.10, 0.12), (-0.06, 0.24), (-0.26, 0.25), n=6)),
              fill="ink", color="ink", width=0.6 * k)
    a, b = np.array(hip, float), np.array(neck, float)
    d = (b - a) / np.hypot(*(b - a))
    m = np.array([d[1], -d[0]])
    at = lambda u, v: tuple(a + d * u * np.hypot(*(b - a)) + m * v)  # noqa: E731
    c.polygon(q(closed(at(-0.10, 0.055), at(0.30, 0.058), at(0.72, 0.075), at(0.97, 0.040), at(1.05, 0.0), at(0.96, -0.052), at(0.70, -0.072), at(0.30, -0.058), at(-0.10, -0.060), n=6)), fill=shirt,
              color="ink", width=0.9 * k)
    if carry:
        carry()
    p = sh.spline([shoulder, *front_arm], 10)
    c.polygon(q(sh.tube(p, np.linspace(0.062, 0.038, len(p)))), fill="white", color="ink", width=0.9 * k)
    cut = max(4, int(0.36 * len(p)))
    c.polygon(q(sh.tube(p[:cut], np.linspace(0.080, 0.072, cut))), fill=shirt, color="ink", width=0.9 * k)


def heart(c, x, y, s, fill="accent", k=1.0):
    """The sign of a heart, s wide."""
    t = np.delete(np.linspace(0, 2 * np.pi, 60, endpoint=False), 30)  # without the tip, which would get a spike
    p = np.stack([16 * np.sin(t) ** 3, 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t) + 2.5], axis=1) / 32
    c.polygon(sh.place(p, (x, y), 0, s), fill=fill, color="ink", width=0.9 * k)


def drop(c, x, y, s, fill="white", angle=0.0, k=1.0):
    """A falling drop, s tall, with its middle at (x, y)."""
    p = closed((0.0, 0.5), (0.13, 0.15), (0.27, -0.16), (0.19, -0.42), (0.0, -0.5), (-0.19, -0.42), (-0.27, -0.16), (-0.13, 0.15), n=6)
    c.polygon(sh.place(p, (x, y), angle, s), fill=fill, color="ink", width=0.9 * k)


def shopping(c, q, x, y):
    """A full shopping bag whose handle hangs at (x, y): a cabbage, a leek and a bottle look out."""
    r = lambda pts: q(np.asarray(pts, float) + np.array([x, y]))  # noqa: E731
    c.polygon(r([(0.045, -0.06), (0.045, 0.0), (0.055, 0.03), (0.075, 0.03), (0.085, 0.0), (0.085, -0.06)]), fill="white", color="ink", width=0.8)
    for u in (-0.075, -0.055):
        line(c, *r([(u, -0.07), (u - 0.012, 0.0), (u - 0.035, 0.05)]), width=1.3, color="ink")
    c.polygon(r(oval(-0.005, -0.055, 0.052, 0.042)), fill=PALE, color="ink", width=0.8)
    line(c, *r([(-0.04, -0.04), (-0.005, -0.03), (0.03, -0.045)]), width=0.6)
    c.polygon(r([(-0.105, -0.07), (0.105, -0.07), (0.088, -0.27), (-0.088, -0.27)]), fill=SOFT, color="ink", width=0.9)
    line(c, *r([(-0.065, -0.07), (-0.04, -0.015), (0.0, 0.0), (0.04, -0.015), (0.065, -0.07)]), width=1.2)


def climbing(c, x, y, s, k=1.0):
    """Two legs on a stair, the upper one bent, with the muscle of its thigh in colour. (x, y) is the edge of the upper step."""
    q = put(x, y, s)
    c.polygon(q([(-0.75, -0.42), (0.0, -0.42), (0.0, 0.0), (0.72, 0.0), (0.72, -0.56), (-0.75, -0.56)]), fill=FAINT, color="ink", width=1.0 * k)
    tube(c, q, [(-0.30, 1.02), (-0.30, 0.45), (-0.38, -0.33)], 0.26, 0.13, SOFT, 0.9 * k)
    c.polygon(q(sh.place(closed((-0.035, 0.02), (-0.03, -0.03), (0.03, -0.035), (0.10, -0.035), (0.10, -0.012), (0.04, 0.015), n=6), (-0.38, -0.34), 0, 2.3)), fill="ink", color="ink", width=0.6)
    tube(c, q, [(-0.27, 0.98), (0.10, 0.86), (0.33, 0.66), (0.28, 0.36), (0.20, 0.09)], 0.28, 0.13, "white", 1.0 * k)
    c.polygon(q(closed((-0.20, 1.02), (0.02, 0.99), (0.20, 0.87), (0.27, 0.74), (0.08, 0.78), (-0.10, 0.86), n=6)), fill="accent", color="ink", width=0.8 * k)
    c.polygon(q(sh.place(closed((-0.035, 0.02), (-0.03, -0.03), (0.03, -0.035), (0.10, -0.035), (0.10, -0.012), (0.04, 0.015), n=6), (0.20, 0.08), 0, 2.3)), fill="ink", color="ink", width=0.6)
    return q
