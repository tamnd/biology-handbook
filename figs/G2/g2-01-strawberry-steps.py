"""G2, Chapter 1, fig:g2-01-strawberry-steps (section 4). What the mash, the soap, the salt and the alcohol do."""

import math

import numpy as np

from _g2_01 import WATER, double, head, inch, oval, say, tangle, thread, tube, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.70
PW = W / 4
WALL, SKIN = tint("wall", 0.45), "membrane"


def soap(c, x, y, angle, s=0.13):
    """One molecule of soap: a round head and a tail that points along the angle."""
    a = math.radians(angle)
    d = np.array([math.cos(a), math.sin(a)])
    n = np.array([-d[1], d[0]])
    p = np.array([x, y])
    c.path([p, p + d * 0.35 * s + n * 0.10 * s, p + d * 0.65 * s - n * 0.10 * s, p + d * s], color="accent", width=0.9)
    c.circle(p, 0.034, fill="accent", color="ink", width=0.4)


@figure("g2-01-strawberry-steps", size=(W, H), aspect="equal",
        alt="Four panels. 1, mash: a plant cell with a thick wall, a membrane and a nucleus with threads in it; the wall is torn. 2, soap: small soap molecules with a round head and a tail surround "
            "pieces of the membrane, and the threads leave the nucleus. 3, salt: a DNA thread with minus signs along it, and plus signs of sodium between two threads that lie close. 4, alcohol: the "
            "thread has folded into a white clump at the border between the red juice and the clear alcohol.")
def steps(c):
    inch(c, W, H)
    notes = (("the wall tears", ""), ("the membranes", "come apart"), ("sodium hides", "the charges"), ("DNA leaves", "the water"))
    for k, name in enumerate(("1  mash", "2  soap", "3  salt", "4  alcohol")):
        x = PW * (k + 0.5)
        head(c, x, H - 0.12, name)
        if k:
            c.path([(PW * k, 0.05), (PW * k, H - 0.05)], color="light", width=0.6)
        say(c, x, 0.40, notes[k][0])
        if notes[k][1]:
            say(c, x, 0.18, notes[k][1])
    y = 1.52
    # 1: a cell with a torn wall
    x = PW * 0.5
    ring = sh.place(sh.blob(0.53, 0.72, rough=0, n=120, power=3.6), (x, y))

    ring = np.vstack([ring[22:], ring[:8]])
    c.path(ring, color="ink", width=6.0)
    c.path(ring, color=WALL, width=4.4)
    inner = sh.place(sh.blob(0.42, 0.60, rough=0, n=60, power=3.2), (x, y))
    c.path(inner, closed=True, fill=tint("accent", 0.88), color=SKIN, width=1.4)
    c.circle((x - 0.03, y + 0.10), 0.26, fill="white", color=SKIN, width=1.4)
    knot(c, x - 0.03, y + 0.10, 0.19)
    c.path(oval(x + 0.06, y - 0.36, 0.25, 0.14), closed=True, fill=WATER, color="water", width=0.8)
    # 2: soap round pieces of the membrane
    x = PW * 1.5
    for px, py, ang in ((x - 0.34, y + 0.46, 25), (x + 0.32, y + 0.36, -50), (x + 0.02, y - 0.58, 5), (x - 0.43, y - 0.33, 75), (x + 0.45, y - 0.31, 100)):
        a = math.radians(ang)
        d, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
        for u in np.linspace(-0.09, 0.09, 4):
            for m in (-1, 1):
                p = np.array([px, py]) + d * u + n * m * 0.055
                c.path([p, p - n * m * 0.05], color=SKIN, width=1.0)
                c.circle(p, 0.024, n=16, fill=tint(SKIN, 0.4), color=SKIN, width=0.4)
        for m in (-1, 1):
            for v in (-0.03, 0.03):
                q = np.array([px, py]) + d * m * 0.235 + n * v
                soap(c, q[0], q[1], ang + (180 if m > 0 else 0), 0.11)
    for lo, hi in ((60, 165), (215, 320)):
        t = np.radians(np.linspace(lo, hi, 30))
        c.path(np.stack([x + 0.25 * np.cos(t), y + 0.02 + 0.25 * np.sin(t)], axis=1), color=SKIN, width=1.4)
    for q in ([(-0.10, 0.12), (0.02, 0.18), (0.04, 0.08), (-0.06, 0.02), (0.08, -0.02), (0.20, 0.08), (0.33, 0.07)], [(-0.35, 0.07), (-0.25, -0.02), (-0.12, -0.04), (-0.06, -0.14), (0.06, -0.12), (0.12, -0.08)]):
        c.spline(np.array(q) + [x, y], color="dna", width=2.0, cap="round")
    # 3: two threads with the ions between them
    x = PW * 2.5
    for dy in (0.36, -0.36):
        double(c, x - 0.56, x + 0.56, y + dy, 0.085, 0.40, 1.8)
        for m in (-1, 1):
            for k in range(5):
                u, v = x - 0.44 + 0.22 * k, y + dy + m * 0.175
                c.path([(u - 0.032, v), (u + 0.032, v)], color="ink", width=1.2)
    for k in range(5):
        u, v = x - 0.44 + 0.22 * k, y + (0.045 if k % 2 else -0.045)
        c.circle((u, v), 0.072, fill=tint("energy", 0.72), color="energy", width=0.7)
        c.path([(u - 0.036, v), (u + 0.036, v)], color="ink", width=1.0)
        c.path([(u, v - 0.036), (u, v + 0.036)], color="ink", width=1.0)
    # 4: the white clump at the border
    x = PW * 3.5
    tube(c, x, 0.70, 0.62, 1.66, 0.84, fill=WATER)
    r = 0.31
    t = np.linspace(math.pi, 2 * math.pi, 24)
    juice = 1.42
    c.path(np.vstack([[(x - r, juice)], np.stack([x + r * np.cos(t), 0.70 + r + r * np.sin(t)], axis=1), [(x + r, juice)]]), closed=True, fill=tint("accent", 0.55), color=None)
    c.path([(x - r, juice), (x + r, juice)], color="accent", width=0.8)
    c.path(np.vstack([[(x - r, 2.30)], np.stack([x + r * np.cos(t), 0.70 + r + r * np.sin(t)], axis=1), [(x + r, 2.30)]]), color="ink", width=1.0)
    tangle(c, x, juice + 0.14, 0.24, 0.15, seed=3, n=6, width=1.5)
    thread(c, [(x + 0.10, juice + 0.24), (x + 0.02, juice + 0.40), (x + 0.10, juice + 0.52)], 1.3)


def knot(c, x, y, r):
    rs = sh.rng("knot", 2)
    pts = sh.thread(sh.blob(r, rough=0, n=40), rs, total=1.9, step=0.03, turn=0.7)
    c.spline(np.array(pts)[::2] + [x, y], color="dna", width=1.3, cap="round")
