"""B1, Chapter 8, fig:b1-08-soap-strip (section 5). Soap opens the lipid coat of a virus, in four steps."""

import math

import numpy as np

from _b1_08 import GREY, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 3.55
R = 0.50
N_OUT, N_IN = 38, 28


def lipid(c, x, y, a, tail=0.085):
    """A lipid with its head at (x, y) and two tails in the direction a."""
    u, v = math.cos(a), math.sin(a)
    for s in (0.016, -0.016):
        c.segment((x - v * s + u * 0.02, y + u * s + v * 0.02), (x - v * s + u * tail, y + u * s + v * tail), color="muted", width=0.8)
    c.circle((x, y), 0.027, fill="ink", color=None)


def soap(c, x, y, a, tail=0.10):
    u, v = math.cos(a), math.sin(a)
    c.segment((x + u * 0.03, y + v * 0.03), (x + u * tail, y + v * tail), color="accent", width=1.3)
    c.circle((x, y), 0.033, fill="white", color="accent", width=1.3)


def ring(c, x, y, r, gaps=(), wedges=()):
    """The double sheet as a ring. gaps are pairs of degrees with nothing in them, wedges are places in degrees with soap."""
    def free(d):
        return all(not (a <= d % 360 <= b) for a, b in gaps)
    for n, rr, inward in ((N_OUT, r, True), (N_IN, r - 0.185, False)):
        for k in range(n):
            d = 360 * k / n
            if not free(d):
                continue
            a = math.radians(d)
            px, py = x + rr * math.cos(a), y + rr * math.sin(a)
            if inward and any(abs((d - q + 180) % 360 - 180) < 5 for q in wedges):
                soap(c, px, py, a + math.pi)
            else:
                lipid(c, px, py, a + math.pi if inward else a)


def spikes(c, x, y, r, at):
    for d in at:
        a = math.radians(d)
        u, v = math.cos(a), math.sin(a)
        c.segment((x + (r + 0.02) * u, y + (r + 0.02) * v), (x + (r + 0.11) * u, y + (r + 0.11) * v), color="ink", width=1.4)
        c.circle((x + (r + 0.13) * u, y + (r + 0.13) * v), 0.032, fill=GREY, color="ink", width=0.6)


def coil(c, x, y, s=1.0):
    t = np.linspace(0, 6.5 * math.pi, 150)
    c.path([(x + s * 0.20 * math.cos(q) * (1 - 0.02 * q), y + s * (0.16 * math.sin(q) * (1 - 0.02 * q) + 0.02 * math.sin(0.3 * q))) for q in t], color="ink", width=1.1)


def ball(c, x, y, turn=0.0, n=8, mix=3):
    """A small ball of soap with a few lipids in it, tails inside."""
    r = 0.105
    for k in range(n):
        a = 2 * math.pi * k / n + turn
        if mix and k % mix == 0:
            lipid(c, x + r * math.cos(a), y + r * math.sin(a), a + math.pi, tail=0.075)
        else:
            soap(c, x + r * math.cos(a), y + r * math.sin(a), a + math.pi, tail=0.08)


SPIKE = (20, 66, 112, 158, 204, 250, 296, 342)


@figure("b1-08-soap-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. (a) A round virus cut open, with a double ring of lipids with two tails, short spikes and a coiled thread inside; soap molecules with one tail float outside. (b) Soap sits in the ring, and the ring has gaps. (c) The ring is broken into arcs, and small balls of soap and lipid float beside them. (d) Only balls, the thread and loose spikes are left, and arrows show the water carrying them off.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-1.28, 1.28, -0.74, 0.74)
    ring(a, 0, 0, R)
    spikes(a, 0, 0, R, SPIKE)
    coil(a, 0, 0)
    for x, y, t in ((-1.05, 0.45, 200), (-0.95, -0.10, 30), (-1.08, -0.52, 100), (1.05, 0.38, 330), (0.95, -0.15, 160), (1.10, -0.55, 60), (-0.82, 0.62, 270)):
        soap(a, x, y, math.radians(t))
    a.caption = "soap comes to the coat"
    ring(b, 0, 0, R, gaps=((32, 50), (212, 232)), wedges=tuple(360 * k / N_OUT for k in (1, 9, 12, 16, 20, 26, 29, 33)))
    spikes(b, 0, 0, R, (66, 112, 158, 250, 296, 342))
    coil(b, 0, 0)
    for x, y, t in ((-0.98, 0.42, 340), (-1.0, -0.40, 20), (1.02, 0.45, 200), (0.98, -0.42, 170)):
        soap(b, x, y, math.radians(t))
    b.caption = "wedges open gaps"
    ring(d, 0, 0, R, gaps=((10, 82), (128, 200), (238, 322)), wedges=tuple(360 * k / N_OUT for k in (10, 12, 23, 35)))
    spikes(d, 0, 0, R, (112, 342))
    coil(d, 0.05, 0.0, 1.05)
    ball(d, 0.92, 0.42)
    ball(d, -0.96, 0.02, 0.4)
    ball(d, 0.98, -0.45, 0.2)
    d.caption = "the coat breaks up"
    for x, y, t in ((-0.98, 0.42, 0), (-0.40, 0.18, 0.5), (-0.95, -0.12, 0.2), (0.18, 0.45, 0.3)):
        ball(e, x, y, t)
    coil(e, 0.12, -0.10)
    for x, y, g in ((-0.40, -0.22, 40), (-0.62, 0.50, 100)):
        q = math.radians(g)
        e.segment((x, y), (x + 0.10 * math.cos(q), y + 0.10 * math.sin(q)), color="ink", width=1.4)
        e.circle((x + 0.12 * math.cos(q), y + 0.12 * math.sin(q)), 0.032, fill=GREY, color="ink", width=0.6)
    e.arrow((-0.75, -0.55), (0.95, -0.55), color="accent", width=2.6)
    e.arrow((0.55, 0.15), (1.10, 0.15), color="accent", width=2.6)
    e.caption = "water takes the pieces away"
