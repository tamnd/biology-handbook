"""L1, Chapter 10, fig:l1-10-root-fungus (section 6). Left: roots without and with the threads of a fungus. Right: nitrogen
per gram of phosphorus in the leaves of a grass at three sites, without and with fungi (Johnson and others 2010)."""

import numpy as np

from _l1_10 import CODE, ROOTS, SOIL, at, grass, lines, rect, roots, say, threads, tint, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.1
G = 1.98
DATA = [("Fermi", 26.6, 14.5), ("Konza", 24.8, 14.1), ("Cedar Creek", 6.3, 12.5)]


def phosphorus(c, x0, x1, y0, y1, plants, s, near=0.15):
    g = np.random.default_rng(4)
    curves = [at(sh.spline(np.array(r), n=20), x, y, s) for x, y in plants for r in ROOTS]
    pts = np.vstack(curves)
    kept = []
    for _ in range(1400):
        q = np.array([g.uniform(x0, x1), g.uniform(y0, y1)])
        if np.min(np.hypot(*(pts - q).T)) > near * s / 0.9 and all(np.hypot(*(q - k)) > 0.095 for k in kept):
            kept.append(q)
            c.circle(q, 0.016, fill="ink", color=None, n=8)


@figure("l1-10-root-fungus", size=(W, H), aspect="equal",
        alt="Left: a grass with bare roots and a band without phosphorus dots round each root, and a grass whose thin threads reach the dots; sugar goes down, phosphorus goes up. Right: grams of nitrogen per gram of"
            " phosphorus without fungi, 26.6, 24.8 and 6.3, and with fungi, 14.5, 14.1 and 12.5, for Fermi, Konza and Cedar Creek.")
def chart(c):
    c.view(0, W, 0, H)
    rect(c, 0.03, 0.42, 2.92, G, fill=SOIL, color=None)
    c.segment((0.03, G), (2.92, G), color="ink", width=1.0)
    a, b, s = (0.66, G), (2.03, G), 1.12
    phosphorus(c, 0.08, 2.87, 0.48, G - 0.07, [a, b], s)
    threads(c, *b, s, reach=0.36, width=0.8)
    for x, y in (a, b):
        roots(c, x, y, s, width=2.2)
        grass(c, x, y, 0.72)
    c.path([(1.46, G + 0.42), (1.46, G + 0.10)], color="ink", width=1.3, arrow="->")
    say(c, 1.46, G + 0.54, "sugar")
    c.path([(2.68, G + 0.10), (2.68, G + 0.42)], color="ink", width=1.3, arrow="->")
    say(c, 2.66, G + 0.54, "phosphorus")
    say(c, 0.66, 0.27, "roots only")
    say(c, 2.03, 0.27, "with fungus")
    c.circle((0.98, 0.08), 0.020, fill="ink", color=None, n=8)
    say(c, 1.05, 0.08, "phosphorus", pos="right")
    # the chart
    x0, k, base = 3.30, 1.80 / 30, 0.62
    c.path([(x0, base), (x0 + 30 * k + 0.08, base)], color="ink", width=1.0)
    for t in (0, 10, 20, 30):
        c.segment((x0 + t * k, base), (x0 + t * k, base - 0.05), color="ink", width=0.9)
        say(c, x0 + t * k, base - 0.15, str(t), size="footnotesize")
    lines(c, x0 + 15 * k, 0.27, ["grams of nitrogen for", "one gram of phosphorus"], color="mutedtext")
    for j, (name, without, with_) in enumerate(DATA):
        y = 2.05 - 0.55 * j
        c.segment((x0, y), (x0 + 30 * k, y), color="light", width=0.8)
        c.path([(x0 + without * k + (0.07 if with_ > without else -0.07), y), (x0 + with_ * k + (-0.08 if with_ > without else 0.08), y)], color="ink", width=1.0, arrow="->")
        c.circle((x0 + without * k, y), 0.052, fill="white", color="ink", width=1.1, n=24)
        c.circle((x0 + with_ * k, y), 0.052, fill="accent", color="accent", width=1.0, n=24)
        say(c, x0 - 0.05, y + 0.19, name, pos="right")
    c.circle((x0 + 0.06, 2.92), 0.052, fill="white", color="ink", width=1.1, n=24)
    say(c, x0 + 0.16, 2.92, "without fungi", pos="right")
    c.circle((x0 + 0.06, 2.70), 0.052, fill="accent", color="accent", width=1.0, n=24)
    say(c, x0 + 0.16, 2.70, "with fungi", pos="right")
