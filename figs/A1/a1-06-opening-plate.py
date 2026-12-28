"""A1, Chapter 6, fig:a1-06-opening-plate (index.md). The flatworm Dugesia gonocephala under its stone, and in large from above
and from the side. In the large views 0.128 inch is one millimetre: length 24 mm, width 5 mm, thickness 0.45 mm."""

import numpy as np

from _a1_06 import DARK, bar, flat_outline, flatworm, lead, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95
MM = 0.128


@figure("a1-06-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing in two parts. On the left the bed of a stream: a stone lies tilted, and three dark flat worms sit on its lower side. On the right one worm in "
            "large, seen from above, with a triangular head and two eyes. Below it a thin dark line shows the same worm from the side, with an arrow for the direction "
            "in which it glides. A bar gives five millimetres.")
def plate(c):
    c.view(0, W, 0, H)
    x1, y0, y1 = 1.84, 0.30, 2.62
    c.polygon([(0.02, y0), (x1, y0), (x1, y1), (0.02, y1)], fill=tint("muted", 0.90), color=None)
    c.spline([(0.02, y1), (0.4, y1 + 0.03), (0.9, y1 - 0.02), (1.4, y1 + 0.03), (x1, y1)], color="muted", width=0.9)
    c.polygon([(0.02, y0), *sh.spline([(0.02, 0.72), (0.5, 0.66), (1.0, 0.74), (1.5, 0.66), (x1, 0.72)], 8).tolist(), (x1, y0)], fill=tint("ink", 0.80), color=None)
    rs = sh.rng("a1-06-bed")
    for x, y, a in ((0.24, 0.70, 0.17), (0.56, 0.58, 0.13), (0.90, 0.52, 0.15), (1.24, 0.56, 0.12), (1.66, 0.66, 0.16), (0.30, 0.44, 0.12), (1.52, 0.44, 0.13), (0.64, 0.40, 0.08), (1.18, 0.40, 0.09)):
        c.polygon(sh.blob(a, a * 0.68, 0.08, rs, n=36) + (x, y), fill=tint("ink", 0.66), color="ink", width=0.5)
    # the stone stands on its edge and turns its lower side to us
    back = np.array([(0.30, 0.86), (0.26, 1.50), (0.46, 2.10), (0.88, 2.40), (1.34, 2.32), (1.56, 1.96), (1.50, 1.30), (1.34, 0.76), (0.80, 0.66)])
    c.spline(back + (0.10, 0.04), closed=True, fill=tint("ink", 0.45), color="ink", width=0.9)
    c.spline(back, closed=True, fill=tint("ink", 0.74), color="ink", width=0.9)
    for x, y, s, a in ((0.72, 1.92, 0.60, 35), (1.16, 1.50, 0.62, -70), (0.70, 1.16, 0.56, 160)):
        flatworm(c, x, y, s, color=DARK, angle=a)
    say(c, (0.02 + x1) / 2, 0.14, "the lower side of a stone")
    # the worm in large
    x, y, s = 3.62, 1.96, 24 * MM
    q = put(x, y, s)
    c.polygon(q(flat_outline(14)), fill=DARK, color="ink", width=0.6)
    for sg in (1, -1):
        c.circle(q([(0.385, sg * 0.036)])[0], 0.055, fill="white", color=None, n=40)
        c.circle(q([(0.385, sg * 0.029)])[0], 0.026, fill="ink", color=None, n=30)
    e = q([(0.385, 0.036)])[0]
    lead(c, e + (0.02, 0.06), (e[0] + 0.20, 2.60))
    say(c, e[0] + 0.20, 2.68, "eyes")
    say(c, x - 0.40, 2.68, "from above")
    # the worm from the side: 0.45 mm thick, with the head a little lifted
    ys = 1.02
    t = np.linspace(0, 1, 40)
    p = np.stack([x - s / 2 + s * t, ys + 0.10 * np.clip((t - 0.86) / 0.14, 0, 1) ** 2], axis=1)
    c.polygon(sh.tube(p, 0.45 * MM * np.clip(np.minimum(t * 10, (1 - t) * 9), 0.35, 1)), fill=DARK, color=None)
    c.segment((x - s / 2 - 0.05, ys - 0.034), (x + s / 2 + 0.05, ys - 0.034), color="muted", width=0.8)
    say(c, x - 0.40, 1.22, "from the side")
    c.arrow((x + 0.62, 1.24), (x + 1.22, 1.24), width=1.2)
    bar(c, x - 2.5 * MM, x + 2.5 * MM, 0.62, "5 mm")
