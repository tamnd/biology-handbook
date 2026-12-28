"""Helpers shared by the figures of A1, Chapter 10, "Joint-legged animals". One unit of a drawing is one inch on the page. The animals
are simple outlines: they show the parts that the text speaks of, and not the fine detail."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
SHADE = tint("accent", 0.82)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48, power=2.0):
    return sh.blob(a, b or a, rough=0, n=n, power=power) + np.array([x, y])


def put(x, y, s, flip=False, angle=0.0):
    """A function that places points of a drawing of the length 1 with its middle at (x, y) and the length s."""
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


# ------------------------------------------------------------------------------------------------ the woodlouse from above
CUTS = [0.345, 0.255, 0.170, 0.085, 0.0, -0.085, -0.165, -0.240, -0.285, -0.325, -0.362, -0.396, -0.428]  # the front edges of the plates; 7 of the body, 5 of the tail
SPLIT = 4  # the front half ends after the fourth of the seven body plates


def _half(u):
    return 0.232 * max(0.0, 1 - abs((u + 0.02) / 0.50) ** 2.5) ** 0.5


def _plate(u0, u1, q):
    """The outline of one plate from its front edge u0 to its rear edge u1, with corners that point back."""
    t = np.linspace(-1, 1, 15)
    a, b = _half(u0), _half(u1)
    front = [(u0 + 0.012 * (1 - v * v), a * v) for v in t]
    rear = [(u1 - 0.030 * v * v, b * v * (1.03 if abs(v) == 1 else 1)) for v in t[::-1]]
    return q(np.array(front + rear))


def woodlouse(c, x, y, s, front=GREY, back=GREY, edge="white", width=0.6, legs=True, limb="ink", angle=0.0, flip=False, dots=False, dash="solid"):
    """From above with the head to the right: a head, seven body plates each with a pair of legs, five short tail plates. front or back = None
    leaves that half out."""
    q = put(x, y, s, flip, angle)
    if legs:
        for k in range(7):
            if (front if k < SPLIT else back) is None:
                continue
            u = (CUTS[k] + CUTS[k + 1]) / 2
            lean = 0.075 - 0.03 * k
            v = _half(u)
            for m in (1, -1):
                line(c, *q([(u, m * v * 0.9), (u + lean * 0.5, m * (v + 0.035)), (u + lean, m * (v + 0.055)), (u + lean * 1.25, m * (v + 0.085))]), color=limb, width=max(0.6, 1.0 * s))
    if front is not None:
        for m in (1, -1):
            line(c, *q([(0.42, m * 0.06), (0.47, m * 0.15), (0.55, m * 0.17), (0.62, m * 0.25)]), color=limb, width=max(0.7, 1.4 * s))
    if back is not None:
        for m in (1, -1):
            c.polygon(q([(-0.43, m * 0.035), (-0.44, m * 0.085), (-0.545, m * 0.062), (-0.535, m * 0.045)]), fill=back, color=edge if edge != "white" else back, width=width, dash=dash)
    for k in range(len(CUTS) - 2, -1, -1):
        f = front if k < SPLIT else back
        if f is None:
            continue
        c.polygon(_plate(CUTS[k], CUTS[k + 1] - 0.012, q), fill=f, color=edge, width=width, dash=dash)
    if back is not None:
        c.polygon(q([(-0.425, 0.06), (-0.50, 0.0), (-0.425, -0.06)]), fill=back, color=edge, width=width, dash=dash)
    if front is not None:
        c.polygon(q([(0.335, 0.150), (0.375, 0.152), (0.435, 0.095), (0.455, 0.0), (0.435, -0.095), (0.375, -0.152), (0.335, -0.150), (0.347, 0.0)]), fill=front, color=edge, width=width, dash=dash)
        for m in (1, -1):
            c.polygon(sh.place(sh.blob(0.017, 0.026, 0, n=20), q([(0.385, m * 0.115)])[0], angle, s), fill="muted" if front == "white" else "ink", color=None)
    if dots:
        rs = sh.rng("a1-10", "tubercles")
        for k in range(len(CUTS) - 1):
            f = front if k < SPLIT else back
            if f is None:
                continue
            um = (CUTS[k] + CUTS[k + 1]) / 2 - 0.012
            n = 9 if k < 7 else 5
            for v in np.linspace(-0.82, 0.82, n):
                p = q([(um - 0.022 * v * v + rs.uniform(-0.006, 0.006), v * _half(um) + rs.uniform(-0.006, 0.006))])[0]
                c.circle(p, 0.006 * s, fill="ink", color=None)


# ------------------------------------------------------------------------------------------------ small animals of the other groups
def spider(c, x, y, s, color=GREY):
    """From above with the head to the right: two body parts, eight legs, and the two short feelers of the mouth."""
    q = put(x, y, s)
    for m in (1, -1):
        for a in ([(0.14, 0.07), (0.30, 0.24), (0.36, 0.30), (0.52, 0.34)], [(0.10, 0.09), (0.18, 0.31), (0.21, 0.38), (0.30, 0.50)], [(0.04, 0.09), (-0.02, 0.31), (-0.05, 0.38), (-0.14, 0.50)],
                  [(0.0, 0.07), (-0.16, 0.26), (-0.24, 0.30), (-0.44, 0.40)]):
            line(c, *q([(u, m * v) for u, v in a]), color=color, width=max(0.8, 1.5 * s))
        line(c, *q([(0.20, m * 0.03), (0.27, m * 0.055), (0.31, m * 0.03)]), color=color, width=max(0.7, 1.4 * s))
    c.polygon(sh.place(sh.blob(0.23, 0.18, 0, n=36), q([(-0.22, 0)])[0], 0, s), fill=color, color=color, width=0.3)
    c.polygon(sh.place(sh.blob(0.13, 0.10, 0, n=30), q([(0.10, 0)])[0], 0, s), fill=color, color="white", width=0.5)


def beetle(c, x, y, s, color=GREY):
    """From above with the head to the right: six legs and one pair of feelers."""
    q = put(x, y, s)
    for m in (1, -1):
        for a in ([(0.20, 0.12), (0.30, 0.24), (0.42, 0.27)], [(0.02, 0.14), (0.0, 0.27), (-0.08, 0.33)], [(-0.12, 0.14), (-0.20, 0.26), (-0.34, 0.31)]):
            line(c, *q([(u, m * v) for u, v in a]), color=color, width=max(0.8, 1.5 * s))
        line(c, *q([(0.44, m * 0.04), (0.53, m * 0.10), (0.62, m * 0.09)]), color=color, width=max(0.7, 1.1 * s))
    c.polygon(sh.place(sh.blob(0.33, 0.165, 0, n=40, power=2.5), q([(-0.17, 0)])[0], 0, s), fill=color, color=color, width=0.3)
    c.polygon(sh.place(sh.blob(0.105, 0.15, 0, n=30, power=3), q([(0.27, 0)])[0], 0, s), fill=color, color="white", width=0.6)
    c.polygon(sh.place(sh.blob(0.075, 0.09, 0, n=30), q([(0.415, 0)])[0], 0, s), fill=color, color="white", width=0.5)
    c.path(q([(0.15, 0), (-0.49, 0)]), color="white", width=0.7)


def centipede(c, x, y, s, color=GREY, n=15, wide=0.05):
    """From above with the head to the right: one pair of legs on each of n rings. The last pair points back."""
    q = put(x, y, s)
    us = np.linspace(0.36, -0.42, n)
    d = us[0] - us[1]
    for k, u in enumerate(us):
        for m in (1, -1):
            r = 0.105 + 0.03 * k / n
            a = [(u, m * wide * 0.8), (u - 0.015 - 0.02 * k / n, m * (wide + r * 0.6)), (u - 0.05 - 0.05 * k / n, m * (wide + r))]
            if k == n - 1:
                a = [(u, m * wide * 0.7), (u - 0.09, m * 0.075), (u - 0.19, m * 0.13)]
            line(c, *q(a), color=color, width=max(0.7, 1.3 * s))
    for m in (1, -1):
        line(c, *q([(0.46, m * 0.025), (0.55, m * 0.07), (0.66, m * 0.12)]), color=color, width=max(0.7, 1.2 * s))
    for k, u in list(enumerate(us))[::-1]:
        h = wide * (1.0 if k < n - 2 else 0.8)
        c.polygon(q([(u + d * 0.47, h * 0.92), (u + d * 0.2, h), (u - d * 0.45, h * 0.95), (u - d * 0.45, -h * 0.95), (u + d * 0.2, -h), (u + d * 0.47, -h * 0.92)]), fill=color, color="white", width=0.4)
    c.polygon(sh.place(sh.blob(0.045, 0.055, 0, n=30), q([(0.435, 0)])[0], 0, s), fill=color, color="white", width=0.4)


def millipede(c, x, y, s, color=GREY, n=24):
    """From the side with the head to the right: a round body of n rings; three front rings with one pair of legs or none, the others with two."""
    q = put(x, y, s)
    us = np.linspace(0.40, -0.47, n)
    d = us[0] - us[1]
    for k, u in enumerate(us):
        for j in ([0.0] if k in (1, 2, 3) else [] if k in (0, n - 1) else [d * 0.24, -d * 0.24]):
            line(c, *q([(u + j, -0.03), (u + j + 0.006, -0.085), (u + j + 0.016, -0.125)]), color=color, width=max(0.6, 0.75 * s))
    for k, u in list(enumerate(us))[::-1]:
        h = 0.055 * min(1, 0.72 + 0.1 * k, 0.55 + 0.15 * (n - 1 - k))
        c.polygon(q([(u + d * 0.50, h * 0.9), (u, h), (u - d * 0.50, h * 0.96), (u - d * 0.50, -h * 0.96), (u, -h), (u + d * 0.50, -h * 0.9)]), fill=color, color="white", width=0.4)
    c.polygon(sh.place(sh.blob(0.032, 0.043, 0, n=30), q([(0.435, -0.008)])[0], 0, s), fill=color, color="white", width=0.4)
    line(c, *q([(0.455, -0.005), (0.49, -0.02), (0.515, -0.06)]), color=color, width=max(0.7, 1.2 * s))


# ------------------------------------------------------------------------------------------------ limbs, hanging down from (x, y), about 1 long before the scale s
def limb(c, x, y, s, kind, fill=GREY, edge="ink", width=0.6):
    """One limb of a crustacean from the side. kind: feeler, small feeler, jaw, plate, jaw leg, claw, leg, paddle, fan."""
    q = lambda pts: np.asarray(pts, float) * s + np.array([x, y])  # noqa: E731

    def chain(pts, wide):
        p = np.asarray(pts, float)
        for a, b, h0, h1 in zip(p[:-1], p[1:], wide[:-1], wide[1:], strict=True):
            t = (b - a) / np.hypot(*(b - a))
            m = np.array([-t[1], t[0]])
            c.polygon(q([a + m * h0 / 2, b + m * h1 / 2, b - m * h1 / 2, a - m * h0 / 2]), fill=fill, color=edge, width=width)

    if kind == "small feeler":
        chain([(0, 0), (0, -0.14), (0.0, -0.26)], [0.12, 0.10, 0.09])
        for e in (-0.09, 0.09):
            line(c, *q([(e * 0.3, -0.26), (e, -0.45), (e * 1.5, -0.62)]), color=edge, width=1.0)
    elif kind == "feeler":
        chain([(0, 0), (0, -0.16), (0.0, -0.32)], [0.17, 0.14, 0.10])
        line(c, *q([(0, -0.32), (0.05, -0.6), (-0.04, -0.85), (0.03, -1.1)]), color=edge, width=1.3)
    elif kind == "jaw":
        c.polygon(q([(-0.12, 0), (0.12, 0), (0.15, -0.20), (0.11, -0.30), (0.07, -0.25), (0.03, -0.33), (-0.02, -0.27), (-0.06, -0.33), (-0.13, -0.22)]), fill=fill, color=edge, width=width)
    elif kind == "plate":
        c.polygon(q([(-0.05, 0), (0.05, 0), (0.13, -0.15), (0.12, -0.33), (0.03, -0.27), (-0.03, -0.38), (-0.12, -0.28), (-0.10, -0.12)]), fill=fill, color=edge, width=width)
    elif kind == "jaw leg":
        chain([(0, 0), (0.0, -0.15), (0.03, -0.32), (0.0, -0.47), (-0.05, -0.58)], [0.17, 0.15, 0.12, 0.09, 0.04])
        chain([(-0.09, -0.06), (-0.12, -0.32)], [0.05, 0.03])
    elif kind == "claw":
        chain([(0, 0), (0.0, -0.13), (0.07, -0.34), (0.04, -0.50)], [0.15, 0.16, 0.17, 0.15])
        c.spline(q([(-0.05, -0.50), (0.12, -0.50), (0.17, -0.70), (0.12, -0.95), (0.05, -1.12), (0.04, -0.88), (-0.02, -0.80), (-0.06, -0.92), (-0.04, -1.10), (-0.13, -0.95), (-0.13, -0.70)]),
                 closed=True, fill=fill, color=edge, width=width)
    elif kind == "leg":
        chain([(0, 0), (0.0, -0.12), (0.08, -0.42), (0.03, -0.62), (-0.02, -0.86), (-0.05, -1.02)], [0.13, 0.12, 0.11, 0.09, 0.07, 0.02])
    elif kind == "paddle":
        chain([(0, 0), (0, -0.22)], [0.10, 0.09])
        for m in (1, -1):
            c.polygon(sh.place(sh.blob(0.055, 0.15, 0, n=26), q([(m * 0.065, -0.35)])[0], m * 12, s), fill=fill, color=edge, width=width)
    elif kind == "fan":
        chain([(0, 0), (0, -0.12)], [0.12, 0.12])
        for m in (1, -1):
            c.polygon(sh.place(sh.blob(0.085, 0.19, 0, n=26), q([(m * 0.09, -0.30)])[0], m * 20, s), fill=fill, color=edge, width=width)
