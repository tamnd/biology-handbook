"""B1, Chapter 16, fig:b1-16-sewage-plant (section 3). A sewage plant cut from the side, and one flake of its sludge."""

import numpy as np

from _b1_16 import FAINT, GREY, WATER, bell, bubbles, flake, head, lead, rod, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
PANELS = 5           # one panel for each step of mech:b1-16-way-of-the-drop
Y = 2.98                                   # the level of the water
UM = 1.65 / 150                            # panel (b): inches for one micrometre
MUD = tint("ink", 0.40)


def pool(c, x0, x1, low):
    m = (x0 + x1) / 2
    p = [(x0, Y + 0.08), (x0, Y - 0.38), (m - 0.10, low), (m + 0.10, low), (x1, Y - 0.38), (x1, Y + 0.08)]
    c.polygon([(x0, Y), *p[1:-1], (x1, Y)], fill=WATER, color=None)
    h = low + 0.16
    f = (h - low) / (Y - 0.38 - low)
    a, b = (m - 0.10) + (x0 - m + 0.10) * f, (m + 0.10) + (x1 - m - 0.10) * f
    c.polygon([(a, h), (m - 0.10, low), (m + 0.10, low), (b, h)], fill=MUD, color=None)
    c.path(p, color="ink", width=1.3)
    c.segment((x0, Y), (x1, Y), color="ink", width=0.7)
    return m


@figure("b1-16-sewage-plant", size=(W, H), aspect="equal",
        alt="Panel a: a sewage plant cut from the side, with the numbers 1 to 5. A rake, a first pool where flakes sink, a long basin with air bubbles, a second "
            "pool where flakes sink, and clear water that leaves at the right. An arrow runs from the floor of the second pool back to the basin. Panel b: one "
            "flake of rods, balls and threads, with three bell shaped ciliates on stalks. A scale bar shows 50 micrometres.")
def plant(c):
    c.view(0, W, 0, H)
    head(c, 0.02, H - 0.12, "(a)", pos="right")
    low = 2.18
    # inlet with a rake
    c.path([(0.02, Y - 0.22), (0.44, Y - 0.22), (0.62, Y - 0.22)], color="ink", width=1.3)
    c.polygon([(0.02, Y - 0.20), (0.62, Y - 0.20), (0.62, Y), (0.02, Y)], fill=tint("ink", 0.62), color=None)
    for d in np.linspace(0, 0.10, 4):
        c.path([(0.26 + d, Y - 0.20), (0.34 + d, Y + 0.14)], color="ink", width=0.9)
    c.arrow((0.05, Y + 0.10), (0.24, Y + 0.10), color="ink", width=1.2)
    pool(c, 0.62, 1.46, low)
    # basin
    x0, x1 = 1.74, 3.46
    c.polygon([(x0, low + 0.24), (x1, low + 0.24), (x1, Y), (x0, Y)], fill=WATER, color=None)
    rs = sh.rng("b1-16", "basin")
    for k in range(16):
        flake(c, x0 + 0.13 + 0.099 * k, rs.uniform(low + 0.38, Y - 0.12), 0.13, f"s{k}", 5, 2.2)
    bubbles(c, x0 + 0.08, x1 - 0.08, low + 0.32, Y - 0.05, 40, "air", 0.018)
    c.path([(x0, Y + 0.08), (x0, low + 0.24), (x1, low + 0.24), (x1, Y + 0.08)], color="ink", width=1.3)
    c.segment((x0, Y), (x1, Y), color="ink", width=0.7)
    m2 = pool(c, 3.74, 4.70, low)
    for a, b in ((1.46, 1.74), (3.46, 3.74), (4.70, W - 0.02)):
        c.arrow((a + 0.02, Y - 0.05), (b - 0.02 if b < 5 else b, Y - 0.05), color="ink", width=1.3)
    c.path([(m2, low - 0.02), (m2, low - 0.18), (1.88, low - 0.18)], color="accent", width=1.7)
    c.arrow((1.88, low - 0.18), (1.88, low + 0.22), color="accent", width=1.7)
    for x, y, k in ((0.74, Y + 0.30, 1), (1.98, Y + 0.30, 2), (3.74, Y + 0.30, 3), (2.24, low - 0.36, 4), (W - 0.44, Y - 0.24, 5)):
        head(c, x, y, str(k), pos="left" if k == 5 else "center")
    say(c, 0.34, Y + 0.30, "rake")
    say(c, 1.10, Y + 0.30, "slow pool")
    say(c, 2.60, Y + 0.30, "basin with air")
    say(c, 4.22, Y + 0.30, "slow pool")
    say(c, W - 0.02, Y - 0.24, "to the", pos="left")
    say(c, W - 0.02, Y - 0.42, "river", pos="left")
    say(c, 3.05, low - 0.36, "the flakes go back")
    # (b)
    head(c, 0.02, 1.52, "(b)", pos="right")
    fx, fy = 2.55, 0.60
    for x, y, a, s in ((2.10, 0.92, 118, 0.27), (2.52, 1.00, 94, 0.27), (3.00, 0.92, 58, 0.27)):
        bell(c, x, y, s, a, 1.05)
    flake(c, fx, fy, 1.45, "large", 170, 0.9)
    for x, y, a in ((3.70, 1.42, 20), (1.45, 1.18, 80), (3.75, 0.42, 140), (1.32, 0.42, 10)):
        rod(c, x, y, 0.08, 0.03, a, fill=GREY, color=None)
    say(c, 4.38, 1.10, "ciliate on a stalk")
    lead(c, (3.78, 1.12), (3.42, 1.18))
    say(c, 4.38, 0.70, "bacteria, glue")
    lead(c, (3.84, 0.70), (3.10, 0.58))
    say(c, 0.62, 0.80, "free cells")
    lead(c, (0.98, 0.86), (1.38, 1.13))
    c.segment((4.10, 0.24), (4.10 + 50 * UM, 0.24), color="ink", width=2.2)
    say(c, 4.10 + 25 * UM, 0.10, r"$50\ \mu\mathrm{m}$")
