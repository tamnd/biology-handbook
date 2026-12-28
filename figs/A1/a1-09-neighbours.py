"""A1, Chapter 9, fig:a1-09-neighbours (section 7). A velvet worm, a horsehair worm beside a cricket, a priapulid and a mud dragon. Not at one scale."""

import numpy as np

from _a1_09 import SHADE, STONE, WATER, cricket, hair_worm, line, mud_dragon, priapulid, say, velvet_worm, w
from bhb.figlib import figure

W, H = w(1), 3.5
XS, YS = (0.02, W / 2 + 0.05), (0.02, H / 2 + 0.03)
BW, BH = W / 2 - 0.07, H / 2 - 0.05


@figure("a1-09-neighbours", size=(W, H), aspect="equal",
        alt="Four drawings in two rows. A velvet worm with many soft legs and two feelers shoots two wavy threads of slime from beside its mouth. A horsehair worm lies in loops "
            "in water, long and thin like a hair, beside a cricket. A priapulid stands half in the mud, a thick body with rings of small knobs at its wide front end and a bushy tail. "
            "A mud dragon has eleven plates behind a round head with rings of spines.")
def neighbours(c):
    c.view(0, W, 0, H)
    names = (("a velvet worm", XS[0], YS[1]), ("a horsehair worm and a cricket", XS[1], YS[1]), ("a priapulid", XS[0], YS[0]), ("a mud dragon", XS[1], YS[0]))
    for words, x, y in names:
        c.rounded_rect(x, y, x + BW, y + BH, 0.08, color="muted", width=0.8, fill="white")
        say(c, x + BW / 2, y + 0.14, words)
    # the velvet worm
    x, y = XS[0], YS[1]
    c.segment((x + 0.10, y + 0.50), (x + BW - 0.10, y + 0.50), color="muted", width=0.9)
    q = velvet_worm(c, x + 0.86, y + 0.645, 1.42, fill=SHADE, edge="accent", width=0.9, arch=0.012)
    for up, ph, f in ((0.72, 0.0, 17), (0.42, 2.6, 13)):
        t = np.linspace(0, 1, 40)
        a = q([(0.505, -0.012)])[0]
        p = np.stack([a[0] + 0.90 * t, a[1] + up * t - 0.25 * t**2 + 0.10 * t**0.6 * np.sin(f * t + ph)], axis=1)
        c.path(p, color="ink", width=0.9)
    # the horsehair worm
    x, y = XS[1], YS[1]
    c.polygon([(x + 0.08, y + 0.32), (x + BW - 0.08, y + 0.32), (x + BW - 0.08, y + 0.92), (x + 0.08, y + 0.92)], fill=WATER, color=None)
    c.spline([(x + 0.08, y + 0.92), (x + 0.7, y + 0.94), (x + 1.3, y + 0.92), (x + 1.9, y + 0.94), (x + BW - 0.08, y + 0.92)], color="muted", width=0.9)
    hair_worm(c, x + 1.28, y + 0.62, 1.85, color="accent", width=1.8)
    c.spline([(x + 0.22, y + 0.98), (x + 0.5, y + 1.08), (x + 1.0, y + 1.07), (x + 1.36, y + 0.95), (x + 1.2, y + 0.90), (x + 0.24, y + 0.90)], closed=True, fill=STONE, color="ink", width=0.7)
    cricket(c, x + 0.66, y + 1.285, 0.72)
    # the priapulid
    x, y = XS[0], YS[0]
    priapulid(c, x + BW / 2, y + 0.98, 1.28, fill=SHADE, edge="accent", width=0.9)
    c.spline([(x + 0.08, y + 0.96), (x + 0.5, y + 0.99), (x + BW / 2 - 0.18, y + 0.95)], color="ink", width=1.0)
    c.spline([(x + BW / 2 + 0.18, y + 0.95), (x + 2.0, y + 0.99), (x + BW - 0.08, y + 0.96)], color="ink", width=1.0)
    rs = np.random.default_rng(7)
    pts = np.stack([rs.uniform(x + 0.10, x + BW - 0.10, 420), rs.uniform(y + 0.30, y + 0.93, 420)], axis=1)
    pts = pts[np.abs(pts[:, 0] - x - BW / 2) > np.where(pts[:, 1] > y + 0.68, 0.18, 0.31)]
    c.stipple(pts, 0.016, color="muted", layer=2)
    # the mud dragon
    x, y = XS[1], YS[0]
    mud_dragon(c, x + BW / 2 + 0.05, y + 0.93, 1.95, fill=SHADE, edge="accent", width=0.9)
