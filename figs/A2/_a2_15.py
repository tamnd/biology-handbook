"""Shared parts of the figures of A2, Chapter 15: numbers of steps, egg cells, sperm, balls of cells, testis, ovary, uterus, lungs, alveoli and a foetus.
Each drawing is a simple teaching diagram; the centre and the scale of a part are its arguments."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A2"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
ROSE = tint("accent", 0.66)
RED, BLUE, VIOLET = "#B8203F", "#2156C9", "#7A3E9D"
WOLFF, MULLER = "#2156C9", "#C0620B"


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    c.path(list(pts), color="ink", width=0.6)


def num(c, x, y, k):
    """The number of a step in a small white disc."""
    c.circle((x, y), 0.098, fill="white", color="ink", width=0.9)
    c.text((x, y), r"\textbf{" + str(k) + "}", pos="center")


def oval(x, y, a, b=0.0, n=48, tilt=0.0):
    p = sh.blob(a, b or a, rough=0, n=n)
    return sh.place(p, (x, y), tilt, 1.0, False)


def put(x, y, s, flip=False, angle=0.0):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


def curve(pts, n=160):
    p = sh.spline(pts, 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


def closed(pts, n=10):
    return sh.spline(pts, n, closed=True)


def egg(c, x, y, r, coat=True, nucleus=True, fill=SHADE):
    """An egg cell with its clear coat."""
    if coat:
        c.circle((x, y), r * 1.22, fill="white", color="ink", width=0.7)
    c.circle((x, y), r, fill=fill, color="ink", width=1.0)
    if nucleus:
        c.circle((x + 0.15 * r, y + 0.1 * r), 0.34 * r, fill="white", color="ink", width=0.6)


def sperm(c, x, y, s, angle=0.0, color="ink", width=0.9):
    """A sperm of the length s; the head points along `angle` in degrees. The head is a tenth of the whole."""
    f = put(x, y, s, angle=angle)
    t = np.linspace(0, 1, 40)
    c.path(f(np.stack([-0.08 - 0.86 * t, 0.055 * np.sin(2.2 * np.pi * t) * (0.4 + t)], axis=1)), color=color, width=width)
    c.polygon(f(sh.blob(0.085, 0.052, rough=0, n=24)), fill=color, color=color, width=0.4)


def ball(c, x, y, r, n):
    """A ball of n cells inside the clear coat, drawn from the side that shows most of them."""
    c.circle((x, y), r * 1.16, fill="white", color="ink", width=0.7)
    if n == 4:
        spots, q = [(-0.46, 0.44), (0.46, 0.44), (-0.46, -0.46), (0.46, -0.46)], 0.47
    else:
        spots = [(0.68 * np.cos(a), 0.68 * np.sin(a)) for a in np.radians(np.arange(0, 360, 45))]
        spots += [(0.27 * np.cos(a), 0.27 * np.sin(a)) for a in np.radians((20, 140, 260))]
        q = 0.31
    for u, v in spots:
        c.circle((x + r * u, y + r * v), r * q, fill=SHADE, color="ink", width=0.7)


def blastocyst(c, x, y, r, turn=0.0, coat=False):
    """A hollow ball: a thin wall and a small heap of cells at one side, which `turn` points to."""
    if coat:
        c.circle((x, y), r * 1.17, fill="white", color="ink", width=0.7)
    c.circle((x, y), r, fill=SHADE, color="ink", width=0.9)
    c.circle((x, y), r * 0.80, fill="white", color="ink", width=0.6)
    a = np.radians(turn)
    for d, e in ((0.62, -0.38), (0.62, 0.0), (0.62, 0.38), (0.40, -0.2), (0.40, 0.2)):
        c.circle((x + r * d * np.cos(a + e), y + r * d * np.sin(a + e)), r * 0.155, fill="accent", color="white", width=0.4)


def testis(c, x, y, s, flip=False, tubes=True):
    """A testis of the height s with coiled tubes and the epididymis at its back."""
    f = put(x, y, s, flip)
    c.polygon(f(closed([(0.22, 0.52), (0.40, 0.44), (0.42, 0.15), (0.34, -0.20), (0.22, -0.46), (0.12, -0.40), (0.24, 0.0), (0.20, 0.30)])), fill=ROSE, color="ink", width=0.8)
    c.polygon(f(sh.blob(0.34, 0.46, rough=0, n=40)), fill=SHADE, color="ink", width=1.0)
    if tubes:
        for y0 in (0.24, 0.0, -0.24):
            half = 0.22 if y0 else 0.27
            t = np.linspace(-half, half, 30)
            c.path(f(np.stack([t, y0 + 0.055 * np.sin(t * 40)], axis=1)), color="accent", width=0.8)


def ovary(c, x, y, a, b, tilt=0.0, follicles=True, ripe=False):
    """An ovary with follicles of three sizes; `ripe` draws a large one with an egg at the right."""
    f = put(x, y, 1.0, angle=tilt)
    c.polygon(f(sh.blob(a, b, rough=0.03, n=40)), fill=SHADE, color="ink", width=1.0)
    if follicles:
        for u, v, r in ((-0.62, 0.05, 0.10), (-0.42, 0.42, 0.12), (-0.38, -0.40, 0.09), (-0.05, -0.55, 0.12), (-0.12, 0.05, 0.17), (0.0, 0.55, 0.08), (0.30, -0.42, 0.10)):
            p = f([(u * a, v * b)])[0]
            c.circle(p, r * a, fill="white", color="ink", width=0.6)
            c.circle(p, r * a * 0.42, fill="accent", color="accent", width=0.3)
    if ripe:
        p = f([(0.52 * a, 0.12 * b)])[0]
        c.circle(p, 0.27 * a, fill="white", color="ink", width=0.8)
        c.circle(p, 0.10 * a, fill="accent", color="accent", width=0.3)


UTERUS = [(0.0, 0.46), (0.22, 0.45), (0.36, 0.36), (0.37, 0.20), (0.28, 0.0), (0.17, -0.22), (0.13, -0.42), (0.10, -0.50),
          (-0.10, -0.50), (-0.13, -0.42), (-0.17, -0.22), (-0.28, 0.0), (-0.37, 0.20), (-0.36, 0.36), (-0.22, 0.45)]


def foetus(c, x, y, s, flip=False, angle=0.0, fill=ROSE):
    """A curled foetus from the side, a plain outline: head, back, one arm and one leg."""
    f = put(x, y, s, flip, angle)
    c.polygon(f(closed([(0.10, 0.12), (0.26, 0.02), (0.31, -0.18), (0.20, -0.36), (0.0, -0.41), (-0.14, -0.32), (-0.13, -0.12), (-0.06, 0.06)])), fill=fill, color="ink", width=0.9)
    c.polygon(f(sh.tube(sh.spline([(-0.02, -0.33), (-0.22, -0.16), (-0.12, -0.36), (-0.24, -0.41)], 8), 0.10)), fill=fill, color="ink", width=0.8)
    c.polygon(f(sh.tube(sh.spline([(0.08, 0.0), (-0.06, -0.12), (-0.21, -0.01)], 8), 0.075)), fill=fill, color="ink", width=0.8)
    c.polygon(f(closed([(-0.02, 0.44), (0.17, 0.38), (0.24, 0.22), (0.14, 0.08), (0.0, 0.07), (-0.13, 0.08), (-0.19, 0.18), (-0.18, 0.32)])), fill=fill, color="ink", width=0.9)
    c.path(f(sh.spline([(-0.13, 0.22), (-0.10, 0.205), (-0.07, 0.22)], 6)), color="ink", width=0.8)


def lungs(c, x, y, s, fill=SHADE, pipe=True):
    """Two lungs and the windpipe, seen from the front."""
    half = [(0.06, 0.30), (0.17, 0.43), (0.33, 0.30), (0.45, 0.0), (0.49, -0.33), (0.40, -0.41), (0.22, -0.33), (0.09, -0.24), (0.07, 0.0)]
    if pipe:
        c.path([(x, y + 0.62 * s), (x, y + 0.18 * s)], color="ink", width=4.6)
        c.path([(x, y + 0.625 * s), (x, y + 0.17 * s)], color="white", width=2.9)
    for flip in (False, True):
        c.polygon(put(x, y, s, flip)(closed(half)), fill=fill, color="ink", width=1.0)


def alveolus(c, x, y, r, squeeze=1.0, n=12, cells=SHADE, room="white"):
    """A hollow ball of milk cells with thin muscle cells around it."""
    a, b = r * squeeze, r
    c.polygon(oval(x, y, a, b), fill=cells, color="ink", width=0.9)
    inner = 0.62
    for t in np.linspace(0, 2 * np.pi, n, endpoint=False):
        c.segment((x + a * inner * np.cos(t), y + b * inner * np.sin(t)), (x + a * np.cos(t), y + b * np.sin(t)), color="ink", width=0.6)
        m = t + np.pi / n
        c.circle((x + a * 0.81 * np.cos(m), y + b * 0.81 * np.sin(m)), 0.075 * r, fill=GREY, color=GREY, width=0.2)
    c.polygon(oval(x, y, a * inner, b * inner), fill=room, color="ink", width=0.7)


def drop(c, x, y, s, fill="white", color="ink"):
    c.polygon(put(x, y, s)(closed([(0.0, 0.55), (0.10, 0.28), (0.30, -0.02), (0.30, -0.30), (0.0, -0.48), (-0.30, -0.30), (-0.30, -0.02), (-0.10, 0.28)])), fill=fill, color=color, width=0.9)
