"""A1, Chapter 11, fig:a1-11-air-tubes (section 3). The main air tubes in a beetle, and one tube from the opening to a muscle cell."""

import numpy as np

from _a1_11 import FAINT, bare_beetle, curve, lead, line, oval, put, say, w
from _layers import MIDDLE, OUTER, dots
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95
AIR = tint("ink", 0.30)
HOLES = [(0.17, 0.145), (0.185, 0.045), (0.20, -0.105), (0.208, -0.165), (0.206, -0.225), (0.195, -0.285), (0.172, -0.345), (0.135, -0.405)]


def outline(p, wide):
    p = curve(p, 60)
    nr = sh.normals(p) * (np.broadcast_to(np.asarray(wide, float), (60,)) / 2)[:, None]
    return p, p + nr, p - nr


@figure("a1-11-air-tubes", size=(W, H), aspect="equal",
        alt="Left: a beetle from above with its lids taken away. Two long tubes run from front to rear, one on each side. Short tubes join them to eight openings on "
            "each side, and thin branches go to the middle. Right: one opening in the skin in large. A wide tube with rings in its wall goes to the right, splits "
            "into two and again into four, and the thin ends touch a dotted muscle cell. An arrow for oxygen points to the cell and an arrow for carbon dioxide "
            "points out.")
def tubes(c):
    c.view(0, W, 0, H)
    q = put(0.98, 1.50, 2.08)
    bare_beetle(c, q, fill=FAINT)
    for m in (1, -1):
        main = np.array([(0.05, 0.40), (0.075, 0.30), (0.10, 0.17), (0.115, 0.0), (0.13, -0.16), (0.12, -0.30), (0.075, -0.43)]) * [m, 1]
        line(c, *q(main), color=AIR, width=2.4)
        for x, y in HOLES:
            u = float(np.interp(-y, -main[:, 1], np.abs(main[:, 0])))
            c.path(q([(m * u, y + 0.012), (m * x, y)]), color=AIR, width=1.5)
            line(c, *q([(m * u, y + 0.012), (m * u * 0.6, y + 0.022), (m * 0.02, y - 0.004)]), color=AIR, width=0.8)
            line(c, *q([(m * u * 0.6, y + 0.022), (m * u * 0.35, y + 0.035)]), color=AIR, width=0.6)
            c.polygon(q(oval(m * x, y, 0.014, n=16)), fill="white", color="ink", width=1.0)
    # the opening in large
    x0 = 2.36
    skin = sh.spline([(x0, 2.44), (x0 + 0.02, 2.05), (x0, 1.78)], 8)
    c.polygon(np.vstack([skin, (skin + (0.13, 0))[::-1]]), fill=OUTER, color="ink", width=0.8)
    skin = sh.spline([(x0, 1.20), (x0 + 0.02, 0.92), (x0, 0.56)], 8)
    c.polygon(np.vstack([skin, (skin + (0.13, 0))[::-1]]), fill=OUTER, color="ink", width=0.8)
    # muscle cell
    cell = [(4.72, 0.58), (5.14, 0.58), (5.18, 1.50), (5.14, 2.42), (4.72, 2.42), (4.68, 1.50)]
    cell = sh.spline(cell, 10, closed=True)
    c.polygon(cell, fill=MIDDLE, color="ink", width=0.9)
    c.stipple(dots(cell, step=0.085, margin=0.03, seed="cell"), 0.024, color="series2", layer=2)
    trunk = outline([(x0 + 0.02, 1.49), (2.80, 1.49), (3.30, 1.49)], np.linspace(0.54, 0.40, 60))
    two = [outline([(3.24, 1.49 + 0.07 * m), (3.52, 1.49 + 0.24 * m), (3.92, 1.49 + 0.42 * m)], np.linspace(0.24, 0.15, 60)) for m in (1, -1)]
    four = [outline([(3.88, 1.49 + 0.41 * m), (4.14, 1.49 + (0.44 + 0.12 * n) * m), (4.71, 1.49 + (0.46 + 0.24 * n) * m)], np.linspace(0.10, 0.035, 60)) for m in (1, -1) for n in (1, -1)]
    for p, a, b in (trunk, *two, *four):
        c.path(a, color="ink", width=2.4)
        c.path(b, color="ink", width=2.4)
    for p, a, b in (trunk, *two, *four):
        c.polygon(np.vstack([a, b[::-1]]), fill="white", color=None)
    for (p, a, b), n in ((trunk, 11), (two[0], 9), (two[1], 9)):
        for i in np.linspace(6 if p[0][0] > 3 else 3, 56, n).astype(int):
            c.path([a[i], b[i]], color="muted", width=0.9)
    c.arrow((2.62, 1.58), (3.42, 1.58), color="ink", width=2.0)
    c.arrow((3.42, 1.40), (2.62, 1.40), color="muted", width=2.0)
    say(c, 3.30, 2.12, "oxygen in")
    lead(c, (3.18, 2.02), (3.06, 1.62))
    say(c, 3.24, 0.86, "carbon dioxide out")
    lead(c, (3.18, 0.96), (3.06, 1.36))
    say(c, x0 + 0.02, 0.36, "skin")
    say(c, 4.93, 0.36, "muscle cell")
    say(c, 0.98, 0.14, "main tubes")
    for m in (1, -1):
        lead(c, (0.98 + m * 0.22, 0.25), (0.98 + m * 0.165, 0.60))
    say(c, 3.70, 2.72, "from an opening to a cell")
