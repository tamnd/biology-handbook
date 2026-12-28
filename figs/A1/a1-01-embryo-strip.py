"""A1, Chapter 1, fig:a1-01-embryo-strip (04-a-ball-of-cells-that-moves.md). The start of a sponge of the reef in the four
steps of mech:a1-01-young-sponge. Our own drawing after published pictures; the panels are not to one scale."""

import numpy as np

from _a1_01 import BROWN, CODE, RED, cell, ellipse, hair, packed, room, tube, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:a1-01-young-sponge

W, H = 2.55, 1.6
X, Y = 1.28, 0.85


def coat(c, x, y, a, b, n, r, dark=()):
    """A layer of small cells on the outline of an ellipse."""
    t = np.linspace(0, 2 * np.pi, 721)
    p = np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    for k in range(n):
        q = np.interp(s[-1] * k / n, s, t)
        cell(c, x + a * np.cos(q), y + b * np.sin(q), r, "series3", seed=k, nucleus=False, light=0.5)


def larva(c, x, y, a, b):
    c.polygon(ellipse(a, b, x=x, y=y), fill=tint(RED, 0.85), color=None)
    for k, (px, py) in enumerate(packed(x, y, a - 0.11, b - 0.11, 0.15)):
        if abs(py - y) < b - 0.13:
            cell(c, px, py, 0.074, seed=k)


@figure("a1-01-embryo-strip", size=(w(1), 3.55), panels=PANELS, cols=2,
        alt="Four panels. A round ball packed with cells; an oval with small cells outside and larger cells inside; the oval with"
            " short hairs and a dark ring at its rear end; a flat mat with two round rooms and an opening with an arrow.")
def embryo(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, W, 0, H)
    a.circle((X, Y), 0.53, color=tint(RED, 0.05), width=0.9, fill=tint(RED, 0.85))
    for k, (x, y) in enumerate(packed(X, Y, 0.46, 0.46, 0.18)):
        cell(a, x, y, 0.087, seed=k)
    a.caption = "a solid ball"
    larva(b, X, Y, 0.72, 0.5)
    coat(b, X, Y, 0.72, 0.5, 48, 0.042)
    b.caption = "layers"
    for k in range(44):
        t = 2 * np.pi * k / 44
        p = (X + 0.76 * np.cos(t), Y + 0.45 * np.sin(t))
        hair(d, *p, np.degrees(np.arctan2(np.sin(t) / 0.45, np.cos(t) / 0.76)), 0.14, amp=0.014, waves=1, width=0.6)
    larva(d, X, Y, 0.75, 0.44)
    coat(d, X, Y, 0.75, 0.44, 48, 0.042)
    t = np.linspace(-0.34, 0.34, 12)
    ring = [(X - 0.67 + 0.05 * np.cos(4.5 * q), Y + q * 0.72) for q in t]
    d.path(ring, color="ink", width=4.0)
    d.path([(X + 0.3, 1.5), (X + 0.85, 1.5)], color="ink", width=1.4, arrow="->")
    d.text((0.4, 1.5), "\\strut dark ring")
    d.segment((0.42, 1.4), (0.6, 1.08), color="muted", width=0.6)
    d.caption = "a swimmer"
    e.polygon([(0.1, 0.12), (2.45, 0.12), (2.45, 0.34), (1.9, 0.37), (1.2, 0.33), (0.6, 0.38), (0.1, 0.33)], fill=tint("ink", 0.75), color=None)
    e.spline([(0.25, 0.37), (0.35, 0.56), (0.7, 0.7), (1.05, 0.72), (1.18, 0.88), (1.38, 0.88), (1.51, 0.72), (1.86, 0.7), (2.2, 0.56), (2.3, 0.37),
              (1.9, 0.36), (1.2, 0.34), (0.6, 0.38)], closed=True, fill=tint(RED, 0.6), color=tint(RED, 0.05), width=0.9)
    wet = tint("water", 0.8)
    tube(e, [(X, 0.92), (X, 0.62), (X, 0.47)], 0.14, wet)
    for m in (-1, 1):
        x = X + m * 0.5
        tube(e, [(x + m * 0.17, 0.7), (x + m * 0.09, 0.6)], 0.04, wet)
        tube(e, [(x, 0.52), (X, 0.52)], 0.08, wet)
        room(e, x, 0.52, 0.12, n=10, skip=((180, 50) if m > 0 else (0, 130)))
    e.path([(X, 0.72), (X, 1.3)], color="water", width=2.0, arrow="->")
    e.text((X + 0.15, 1.25), "\\strut water out", pos="right", gap=0)
    e.caption = "a crust"
