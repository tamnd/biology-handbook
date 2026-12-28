"""F12, Chapter 1, fig:f12-01-milk-sets (04-milk-that-sets.md). Three steps from milk to yoghurt, with the grains of casein enlarged."""

import numpy as np

from _f12_01 import FAINT, bowl, chain, oval, say, under, view, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 3
W, H = w(1), 2.72
R, G = 0.66, 0.030                 # the round view, and a grain of casein
X = [0.80, 2.64, 4.48]
Y = 1.68
MILK = "white"


def grain(c, x, y):
    c.polygon(oval(x, y, G, n=16), fill="muted", color=None)


def free(rs, taken, r, gap):
    while True:
        p = rs.uniform(-r, r, 2)
        if np.hypot(*p) < r and all(np.hypot(*(p - q)) > d + gap for q, d in taken):
            return p


def dish(c, x, hole):
    y = 0.50
    c.polygon(under(x, y, 0.92, 0.34), fill=FAINT, color=None)
    if hole:
        c.polygon([(x - 0.12, y + 0.02), (x - 0.10, y - 0.15), (x + 0.02, y - 0.19), (x + 0.12, y - 0.14), (x + 0.15, y + 0.02)], fill="white", color=None)
        c.path([(x - 0.46, y), (x - 0.12, y), (x - 0.10, y - 0.15), (x + 0.02, y - 0.19), (x + 0.12, y - 0.14), (x + 0.15, y), (x + 0.46, y)], width=1.0)
    else:
        c.path([(x - 0.46, y), (x + 0.46, y)], width=1.0)
    bowl(c, x, y + 0.08, 1.02, 0.45)
    dx, dy = (0.56, 0.12) if hole else (0.10, -0.08)          # the spoon leans in the milk, or lies beside the hole
    p = np.array([(x + dx, y + dy), (x + dx + 0.24, y + dy + 0.26)])
    c.path(p, width=2.0)
    c.polygon(sh.place(sh.blob(0.10, 0.06, rough=0), p[0], 47), fill="white", color="ink", width=1.0)


@figure("f12-01-milk-sets", size=(W, H), aspect="equal",
        alt="Three round views of milk, side by side. Panel a, milk: small round grains lie apart, with one chain of bacteria. Panel b, sour: more bacteria, and the "
            "grains lie in small groups. Panel c, set: the grains form a net of chains with open meshes, and bacteria lie in the meshes. Under each view is a bowl with a "
            "spoon. In the first two the milk is level. In the third the spoon has left a hole.")
def milk_sets(c):
    c.view(0, W, 0, H)
    for x, name in zip(X, ("(a)~milk", "(b)~sour", "(c)~set"), strict=True):
        say(c, x - R, H - 0.12, name, pos="right")
        view(c, x, Y, R, fill=MILK)
        dish(c, x, name.startswith("(c)"))
    rs = sh.rng("milk")
    # (a) grains apart
    x = X[0]
    taken = [(np.array([u, 0.05 + 0.4 * u]), 0.05) for u in np.linspace(-0.2, 0.2, 5)]
    chain(c, x, Y + 0.05, 4, 0.05, 22)
    for _ in range(72):
        p = free(rs, taken, R - 0.05, 0.045)
        taken.append((p, G))
        grain(c, x + p[0], Y + p[1])
    # (b) small groups, three chains
    x = X[1]
    chains = [(-0.18, 0.28, 5, 15), (0.24, 0.02, 4, 70), (-0.12, -0.26, 5, -25)]
    taken = []
    for u, v, n, a in chains:
        chain(c, x + u, Y + v, n, 0.05, a)
        d = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        taken += [(np.array([u, v]) + d * t, 0.05) for t in np.linspace(-0.26, 0.26, 7)]
    for _ in range(12):
        p = free(rs, taken, R - 0.12, 0.085)
        taken.append((p, 0.075))
        a0 = rs.uniform(0, 60)
        for k in range(6):
            q = np.radians(a0 + 60 * k)
            if k:
                grain(c, x + p[0] + 2 * G * np.cos(q), Y + p[1] + 2 * G * np.sin(q))
        grain(c, x + p[0], Y + p[1])
    # (c) a net: the edges of a honeycomb with moved corners, as chains of grains
    x = X[2]
    s = 0.235
    knots, edges = {}, set()
    for i in range(-5, 6):
        for j in range(-5, 6):
            cx, cy = s * np.sqrt(3) * (i + j / 2), s * 1.5 * j
            ring = []
            for k in range(6):
                q = np.radians(60 * k + 30)
                key = (round(cx + s * np.cos(q), 3), round(cy + s * np.sin(q), 3))
                key = next((o for o in knots if abs(o[0] - key[0]) + abs(o[1] - key[1]) < 0.01), key)
                knots.setdefault(key, np.array(key) + rs.uniform(-0.045, 0.045, 2))
                ring.append(key)
            edges |= {tuple(sorted((ring[k], ring[(k + 1) % 6]))) for k in range(6)}
    seen = []
    for a, b in sorted(edges):
        p, q = knots[a], knots[b]
        n = max(int(np.hypot(*(q - p)) / (1.75 * G)), 1)
        for t in np.linspace(0, 1, n + 1):
            z = p + t * (q - p) + rs.uniform(-0.006, 0.006, 2)
            if np.hypot(*z) < R - 0.045 and all(np.hypot(*(z - o)) > 1.3 * G for o in seen):
                seen.append(z)
                grain(c, x + z[0], Y + z[1])
    for i, j, n, a in ((0, 0, 3, 20), (1, 0, 3, -50), (-1, 0, 3, 80), (0, 1, 3, -15), (0, -1, 2, 60), (-1, 1, 3, 40), (1, -1, 3, 10)):
        cx, cy = s * np.sqrt(3) * (i + j / 2), s * 1.5 * j
        chain(c, x + cx, Y + cy, n, 0.045, a)
    for a, b in ((X[0], X[1]), (X[1], X[2])):
        c.arrow((a + R + 0.10, Y), (b - R - 0.10, Y), width=1.6)
