"""E4, Chapter 11, fig:e4-11-giants (03-giant-wings-and-the-air.md). Giants of the coal age at two scales.

Spans of Meganeura monyi (about 70 cm) and Petalura ingentissima (14 cm): Cannell (2018). Arthropleura: a found piece 76 cm long and
36 cm wide with twelve to fourteen plates, a body worked out as 55 cm wide and up to 2.63 m long (Davies and co-workers 2021); eyes on
stalks after Lheritier and co-workers (2024). The number of the restored plates is a choice."""

import numpy as np

from _e4_11 import CODE, PALE, curve, dragon, lead, oval, put, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import bodies
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
K = 2.1 / 70                    # inches for one centimetre on the left
Q = 3.0 / 263                   # inches for one centimetre on the right


def arm(c, x, y):
    """An arm held out to the right, 70 cm from the shoulder at (x, y) to the tips of the fingers."""
    s = 70 * K
    part = [sh.tube(curve([(0.0, -0.01), (0.2, -0.005), (0.42, -0.012), (0.72, 0.0)], n=8), np.interp(np.linspace(0, 1, 25), [0, 0.2, 0.55, 0.65, 1], [0.15, 0.13, 0.095, 0.1, 0.06]))]
    part.append(sh.tube(np.array([(0.71, 0.0), (0.79, 0.004), (0.85, 0.004)]), np.array([0.062, 0.095, 0.09])))
    for v, long, tilt in ((0.036, 0.97, 0.03), (0.013, 1.0, 0.01), (-0.011, 0.985, -0.012), (-0.034, 0.95, -0.034)):
        part.append(sh.tube(np.array([(0.83, v), (long - 0.012, v + tilt)]), np.array([0.021, 0.015])))
    part.append(sh.tube(np.array([(0.75, 0.03), (0.81, 0.075), (0.865, 0.088)]), np.array([0.035, 0.028, 0.02])))
    c.polygon(put(sh.union(part, grain=0.003), x, y, s), fill=PALE, color="ink", width=0.8)


def arthropleura(c, x, y):
    """The animal from above, the head up; (x, y) is the tip of the tail."""
    full = 263 * Q
    edges = [0.03]
    while edges[-1] < 0.945:
        edges.append(edges[-1] + 6.33 / 263)
    n = len(edges) - 1
    first = 13
    half = lambda t: 27.5 * Q * np.interp(t, [0, 0.03, 0.12, 0.3, 0.75, 0.9, 1.0], [0.2, 0.45, 0.82, 1.0, 1.0, 0.86, 0.5])  # noqa: E731
    c.polygon(oval(x, y + 0.02 * full, 0.3 * half(0.05), 0.02 * full), fill=PALE, color="muted", width=0.7)
    # head, eyes on stalks, feelers
    top = y + 0.955 * full
    for s in (-1, 1):
        c.spline([(x + 0.05 * s, top + 0.06), (x + 0.13 * s, top + 0.15), (x + 0.24 * s, top + 0.16)], color="muted", width=0.8)
        c.segment((x + 0.08 * s, top + 0.03), (x + 0.135 * s, top + 0.055), color="muted", width=0.9)
        c.circle((x + 0.145 * s, top + 0.06), 0.017, fill=tint("ink", 0.4), color=None, n=16)
    c.polygon(oval(x, top + 0.03, 0.1, 0.07), fill=PALE, color="muted", width=0.7)
    for j in range(n):
        lo, hi = edges[j], edges[j + 1]
        a, b = half(lo), half(hi)
        found = first <= j < first + 12
        y0, y1 = y + lo * full, y + hi * full
        for s in (-1, 1):
            for tip in (0.32, 0.72):
                v = y0 + tip * (y1 - y0)
                c.segment((x + 0.93 * s * a, v), (x + s * a + 0.035 * s, v - 0.012), color="muted", width=0.5)
        plate = np.array([(-a, y0 + 0.004), (-b * 1.0, y1 - 0.016), (-0.9 * b, y1), (0.9 * b, y1), (b, y1 - 0.016), (a, y0 + 0.004)])
        plate[:, 0] += x
        c.polygon(plate, fill=PALE, color="muted", width=0.55, dash="solid")
        for s in (-1, 1):
            c.segment((x + 0.42 * s * a, y0), (x + 0.42 * s * b, y1), color="muted", width=0.5)
        if found:       # the piece is 36 cm of the width of 55 cm: the middle lobe and one side
            u0, u1 = x - 27.5 * Q * 0.42, x - 27.5 * Q * 0.42 + 36 * Q
            c.polygon([(u0, y0), (u0, y1), (u1 - 0.004, y1), (u1, y1 - 0.012), (u1, y0)], fill=tint("membrane", 0.3), color="ink", width=0.7)
            c.segment((x + 0.42 * a, y0), (x + 0.42 * b, y1), color="ink", width=0.6)
            for t in (0.12, 0.3, 0.48, 0.74, 0.9):
                c.circle((u0 + t * (u1 - u0), (y0 + y1) / 2 + 0.008 * (-1) ** (int(20 * t) + j)), 0.006, fill="ink", color=None, n=10)
    mid = y + full * (edges[first] + edges[first + 12]) / 2
    return x - 27.5 * Q * 0.42, mid


@figure("e4-11-giants", size=(W, H), aspect="equal",
        alt="Two drawings with their own scales. Left: a griffinfly from above with four long veined wings, 70 centimetres from tip to tip, above an outstretched human arm of about the same"
            " length, and beside it a living petaltail dragonfly with a span of 14 centimetres. Right: a long flat animal like a millipede, 2.6 metres long, seen from above, beside a"
            " person of 1.7 metres. A block of twelve plates is drawn in full colour and labelled found; the rest is pale and labelled restored.")
def giants(c):
    c.view(0, W, 0, H)
    dragon(c, 1.16, 2.5, 70 * K, body=1.15)
    say(c, 1.16, 3.3, "griffinfly, 70 cm")
    arm(c, 0.2, 1.32)
    dragon(c, 0.5, 0.6, 14 * K, width=0.5, vein=0.15)
    say(c, 0.85, 0.68, ["living petaltail,", "14 cm"], pos="right")
    c.segment((2.42, 0.1), (2.42, 3.4), color="light", width=0.8)
    u, v = arthropleura(c, 3.72, 0.12)
    bodies.person(c, at=(4.72, 0.62), level=2, long=170 * Q)
    say(c, 2.55, 2.06, "found", pos="right")
    lead(c, (3.08, 1.99), (u + 0.06, v + 0.12))
    say(c, 2.55, 0.62, "restored", pos="right")
    lead(c, (3.2, 0.68), (3.5, 0.75))
    say(c, 3.72, 3.42, "2.63 m")
    say(c, 4.72, 2.78, "1.7 m")
