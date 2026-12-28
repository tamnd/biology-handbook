"""A1, Chapter 14, fig:a1-14-three-swimmers (07-one-shape-three-times.md). Tuna, ichthyosaur and dolphin with their bones, and their tails from behind."""

import numpy as np

from _a1_14 import CODE, DOLPHIN, ICHTHYO, MANY, ONE, SKIN, TUNA, TWO, bone, curve, fill_of, lead, oval, put, say, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.6
S = 2.75
X = 1.05


def spine(c, pts, n):
    p = sh.resample(curve(pts), n=n + 1)
    c.path(p, color="ink", width=1.1)
    for a, d in zip(p[1:-1], sh.normals(p)[1:-1], strict=True):
        c.segment(a - d * 0.032, a + d * 0.032, color="ink", width=1.5)


def paddle(c, root, turn, s, plates, two=True):
    """One, two and many bones along a paddle that points down and back. plates are the points of the small bones."""
    q = lambda pts: put(pts, *root, s, turn)  # noqa: E731
    bone(c, *q([(0.02, 0), (0.2, 0)]), 0.11 * s, ONE, width=0.5)
    bone(c, *q([(0.25, 0.055), (0.4, 0.06)]), 0.075 * s, TWO, width=0.5)
    bone(c, *q([(0.25, -0.055), (0.4, -0.06)]), 0.075 * s, TWO, width=0.5)
    for p, a, b in plates:
        c.polygon(put(oval(*p, a, b, n=20), *root, s, turn), fill=fill_of(MANY), color="ink", width=0.4)


def body(c, y, main, others, eye):
    q = lambda pts: put(pts, X, y, S)  # noqa: E731
    c.polygon(q(sh.union([curve(main, closed=True), *others], grain=0.004)), fill=SKIN, color="ink", width=0.9)
    c.circle(q([eye])[0], 0.03, fill="ink", color=None, n=20)
    return q


@figure("a1-14-three-swimmers", size=(W, H), aspect="equal",
        alt="Three swimmers one below the other from the side, with the backbone and the bones of the front fin. Top, a tuna: the backbone ends at the middle of an upright sickle tail, and the"
            " front fin has rays and no arm bones. Middle, an ichthyosaur: the backbone bends down into the lower half of an upright tail fin; the paddle has one bone, two bones and many small"
            " plates. Bottom, a dolphin: the backbone runs straight to a fluke that lies flat; the flipper has one bone, two bones and finger bones. At the right each tail from behind with"
            " arrows: left and right for tuna and ichthyosaur, up and down for the dolphin.")
def three(c):
    c.view(0, W, 0, H)
    ya, yb, yd = 2.86, 1.72, 0.56
    # tuna
    sickle = [(0.13, 0.012), (0.07, 0.05), (-0.01, 0.155), (0.012, 0.05), (0.03, 0.0), (0.012, -0.05), (-0.01, -0.155), (0.07, -0.05), (0.13, -0.012)]
    q = body(c, ya, TUNA, [np.array(sickle), curve([(0.72, 0.1), (0.65, 0.19), (0.64, 0.14), (0.58, 0.12)]), curve([(0.5, 0.12), (0.41, 0.215), (0.43, 0.13), (0.42, 0.1)]),
                           curve([(0.48, -0.1), (0.39, -0.2), (0.41, -0.12), (0.4, -0.09)])], (0.915, 0.02))
    for u in (0.2, 0.25, 0.3, 0.35):
        for d in (-1, 1):
            e = np.interp(u, [0.10, 0.25, 0.42], [0.012, 0.053, 0.108])
            c.polygon(q([(u + 0.012, d * e), (u - 0.02, d * (e + 0.028)), (u - 0.008, d * (e - 0.004))]), fill=SKIN, color="ink", width=0.5)
    spine(c, q([(0.82, 0.045), (0.6, 0.045), (0.35, 0.02), (0.06, 0.0)]), 30)
    fin = q([(0.775, -0.005), (0.67, -0.045), (0.53, -0.1), (0.6, -0.1), (0.7, -0.085), (0.775, -0.055)])
    c.polygon(curve(fin, n=6), fill="white", color="ink", width=0.7)
    for t in np.linspace(0.1, 0.9, 6):
        c.path([q([(0.75, -0.015 - 0.034 * t)])[0], q([(0.565 + 0.05 * t, -0.079 - 0.014 * t)])[0]], color="muted", width=0.6)
    for k in range(3):
        c.polygon(oval(*q([(0.766, -0.017 - 0.0135 * k)])[0], 0.022, 0.015, n=16), fill=fill_of(MANY), color="ink", width=0.4)
    # ichthyosaur
    tail = curve([(0.13, 0.02), (0.08, 0.08), (0.03, 0.17), (-0.02, 0.2), (0.015, 0.06), (0.03, 0.0), (0.0, -0.08), (-0.045, -0.165), (0.0, -0.15), (0.06, -0.08), (0.13, -0.035)], n=6, closed=True)
    q = body(c, yb, ICHTHYO, [tail, curve([(0.58, 0.1), (0.5, 0.2), (0.45, 0.205), (0.46, 0.1)]), curve([(0.36, -0.07), (0.28, -0.15), (0.26, -0.13), (0.3, -0.06)]),
                              curve([(0.74, -0.07), (0.66, -0.15), (0.54, -0.2), (0.5, -0.185), (0.53, -0.14), (0.63, -0.08)])], (0.8, 0.018))
    c.circle(q([(0.8, 0.018)])[0], 0.05, fill="white", color="ink", width=0.8, n=24)
    c.circle(q([(0.8, 0.018)])[0], 0.024, fill="ink", color=None, n=20)
    c.path(q([(0.99, -0.004), (0.85, -0.012)]), color="ink", width=0.7)
    spine(c, q([(0.75, 0.03), (0.58, 0.05), (0.35, 0.03), (0.15, -0.01), (0.07, -0.05), (0.0, -0.12), (-0.03, -0.155)]), 36)
    plates = [((0.47 + 0.095 * i, -0.1 + 0.066 * j + 0.012 * i), 0.043 - 0.004 * i, 0.029 - 0.002 * i) for i in range(5) for j in range(4) if not (i == 4 and j in (0, 3))]
    paddle(c, q([(0.7, -0.07)])[0], 213, 0.58, plates)
    # dolphin
    fluke = curve([(0.09, 0.012), (0.03, 0.022), (-0.045, 0.024), (-0.02, 0.0), (-0.045, -0.016), (0.03, -0.014), (0.09, -0.008)], closed=True)
    q = body(c, yd, DOLPHIN, [fluke, curve([(0.56, 0.10), (0.50, 0.15), (0.425, 0.19), (0.43, 0.14), (0.44, 0.09)]),
                              curve([(0.77, -0.05), (0.72, -0.13), (0.62, -0.195), (0.585, -0.2), (0.6, -0.15), (0.67, -0.06)])], (0.835, 0.018))
    c.path(q([(0.985, 0.0), (0.92, -0.004), (0.87, -0.012)]), color="ink", width=0.7)
    spine(c, q([(0.78, 0.04), (0.6, 0.05), (0.35, 0.03), (0.15, 0.006), (0.0, 0.002)]), 34)
    fingers = [((0.46, v), 0.03, 0.028) for v in (-0.065, 0.0, 0.065)] + [((0.545 + 0.085 * i, v + (0.012 + 0.012 * v / 0.06) * i), 0.034, 0.018) for v, n in ((-0.075, 2), (-0.025, 4), (0.028, 5), (0.075, 2)) for i in range(n)]
    paddle(c, q([(0.725, -0.055)])[0], 222, 0.56, fingers)
    # names and tails from behind
    for y, t in ((ya, ["tuna"]), (yb, ["ichthyosaur"]), (yd, ["dolphin"])):
        say(c, 0.02, y + 0.42, t, pos="right")
    x = 4.72
    say(c, x, 3.5, "tail from behind")
    for y in (ya, yb):
        c.polygon(oval(x, y, 0.035, 0.42 if y == ya else 0.46), fill=SKIN, color="ink", width=0.8)
        c.polygon(oval(x, y, 0.075, 0.075), fill=SKIN, color="ink", width=0.8)
        c.arrow((x - 0.14, y), (x - 0.44, y), color="muted", width=1.6)
        c.arrow((x + 0.14, y), (x + 0.44, y), color="muted", width=1.6)
    c.polygon(oval(x, yd, 0.5, 0.032), fill=SKIN, color="ink", width=0.8)
    c.polygon(oval(x, yd, 0.075, 0.075), fill=SKIN, color="ink", width=0.8)
    c.arrow((x, yd + 0.13), (x, yd + 0.42), color="muted", width=1.6)
    c.arrow((x, yd - 0.13), (x, yd - 0.42), color="muted", width=1.6)
