"""A1, Chapter 13, fig:a1-13-bend-strip (section 2). Muscle on both sides of a rod, in four steps."""

import numpy as np

from _a1_13 import DARK, MIDDLE, PALE, arc_line, band, rod, round_end, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.1
L, T = 2.1, 0.23


def body(c, angle, upper, lower):
    """A body with its middle line L long that turns by the angle; upper and lower are the fills of the two strips."""
    lift = L * angle / 8
    m = arc_line(L, angle, y=-lift * 0.5)
    t = np.linspace(0, 1, len(m))
    end = round_end(t, 0.10)
    c.polygon(sh.tube(m, 2 * T * end), fill=PALE, color="ink", width=0.9)
    inner = m[(t > 0.06) & (t < 0.94)]
    for lo, hi, fill in ((0.09, 0.195, upper), (-0.195, -0.09, lower)):
        c.polygon(band(inner, lo, hi), fill=fill, color="ink", width=0.8)
        if fill == MIDDLE:
            q = sh.resample(inner, n=26)
            nr = -sh.normals(q)
            c.stipple(np.vstack([q + nr * (lo + 0.035), q[:-1] + nr[:-1] * (hi - 0.035) + (q[1:] - q[:-1]) / 2]), 0.022, color="ink", layer=2)
    rod(c, m[(t > 0.03) & (t < 0.97)][::6], 0.105, step=0.085)


@figure("a1-13-bend-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four views from above of the same made-up body with a strip of muscle on each long side. Panel a: at rest, straight, with a rod with cross "
            "lines in the middle. Panel b: the upper strip is short and dark, and the body curves with its ends up. Panel c: the lower strip is short "
            "and dark, and the body curves with its ends down. Panel d: a body without a rod and with the same short upper strip. It is short, thick "
            "and folded, and two dashed lines show how long it was at rest.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-1.27, 1.27, -0.56, 0.56)
    body(a, 0.0, MIDDLE, MIDDLE)
    a.caption = "at rest"
    body(b, 1.5, DARK, MIDDLE)
    b.caption = "the upper strip pulls"
    body(d, -1.5, MIDDLE, DARK)
    d.caption = "the lower strip pulls"
    c = e
    for x in (-L / 2, L / 2):
        c.path([(x, -0.50), (x, 0.50)], color="ink", width=1.0, dash="dashed")
    x = np.linspace(-0.62, 0.62, 160)
    t = (x + 0.62) / 1.24
    end = round_end(t, 0.16)
    fold = 0.045 * np.cos(2 * np.pi * x / 0.31)
    up = np.stack([x, (0.38 + fold) * end], axis=1)
    lo = np.stack([x, -(0.38 + fold) * end], axis=1)
    c.polygon(np.vstack([up, lo[::-1]]), fill=PALE, color="ink", width=0.9)
    k = (t > 0.10) & (t < 0.90)
    for s, fill in ((1, DARK), (-1, MIDDLE)):
        f = fold[k]
        c.polygon(np.vstack([np.stack([x[k], s * (0.31 + f)], axis=1), np.stack([x[k], s * (0.14 + f)], axis=1)[::-1]]), fill=fill, color="ink", width=0.8)
    q = np.arange(-0.44, 0.46, 0.075)
    c.stipple([(u, -(0.225 + 0.045 * np.cos(2 * np.pi * u / 0.31)) + (0.035 if n % 2 else -0.035)) for n, u in enumerate(q)], 0.022, color="ink", layer=2)
    e.caption = "the same pull without a rod"
