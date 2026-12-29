"""G2, Chapter 1, fig:g2-01-phage-in-section (section 3). Phage T2 cut open on the wall of a bacterium, and the places of the two labels."""

import numpy as np

from _g2_01 import CELL, FAINT, PROT, head, head_shape, inch, lead, packed, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.56


def limb(c, pts, wide):
    c.path(sh.tube(np.array(pts), wide), closed=True, fill=PROT, color="protein", width=0.7)


@figure("g2-01-phage-in-section", size=(W, H), aspect="equal",
        alt="Left: a phage cut open. A six-sided head with a wall of protein, filled with a folded thread of DNA, then a hollow tail in its sheath, a plate at the lower end and six bent fibres that "
            "stand on the wall of a bacterium. Labels: head, DNA, tail, tail fibre, wall of the cell. Right, two small panels. Above: a piece of protein chain in which one bead of twenty carries a "
            "letter S. Below: a piece of DNA in which each bead carries a letter P.")
def section(c):
    inch(c, W, H)
    x, floor, s = 1.52, 0.60, 1.42
    # the bacterium
    c.path([(0.05, 0.16), (3.0, 0.16), (3.0, floor), (0.05, floor)], closed=True, fill=tint("wall", 0.84), color=None)
    c.path([(0.05, floor - 0.13), (3.0, floor - 0.13), (3.0, floor), (0.05, floor)], closed=True, fill=CELL, color=None)
    c.path([(0.05, floor), (3.0, floor)], color="ink", width=1.4)
    c.path([(0.05, floor - 0.13), (3.0, floor - 0.13)], color="ink", width=0.7)
    # six fibres: three pairs, the far ones paler
    plate = floor + 0.10
    for m in (-1, 1):
        for knee, foot, up, wide in ((0.40, 0.56, 0.60, 0.028), (0.66, 0.92, 0.72, 0.032), (0.92, 1.28, 0.66, 0.036)):
            limb(c, [(x + m * 0.13, plate + 0.05), (x + m * knee, floor + up)], wide)
            limb(c, [(x + m * knee, floor + up), (x + m * foot, floor + 0.02)], wide)
            c.circle((x + m * knee, floor + up), 0.028, fill="protein", color=None)
    # the tail: a sheath of rings round a hollow tube
    y0, y1 = plate + 0.08, floor + 1.24
    c.path([(x - 0.13, y0), (x + 0.13, y0), (x + 0.13, y1), (x - 0.13, y1)], closed=True, fill=PROT, color="protein", width=1.0)
    for y in np.linspace(y0, y1, 20)[1:-1]:
        for m in (-1, 1):
            c.path([(x + m * 0.045, y), (x + m * 0.13, y)], color="protein", width=0.5)
    c.path([(x - 0.045, y0 - 0.06), (x + 0.045, y0 - 0.06), (x + 0.045, y1 + 0.10), (x - 0.045, y1 + 0.10)], closed=True, fill="white", color="protein", width=0.8)
    c.path([(x - 0.22, y0), (x - 0.045, y0), (x - 0.045, y0 - 0.11), (x - 0.16, y0 - 0.11)], closed=True, fill=tint("protein", 0.35), color="protein", width=0.8)
    c.path([(x + 0.22, y0), (x + 0.045, y0), (x + 0.045, y0 - 0.11), (x + 0.16, y0 - 0.11)], closed=True, fill=tint("protein", 0.35), color="protein", width=0.8)
    c.path([(x - 0.18, y1 + 0.0), (x + 0.18, y1 + 0.0), (x + 0.18, y1 + 0.05), (x - 0.18, y1 + 0.05)], closed=True, fill=tint("protein", 0.35), color="protein", width=0.7)
    # the head
    base = np.array([x, y1 + 0.05])
    hs = head_shape(s)
    inner = (hs - [0, s / 2]) * [0.87, 0.90] + [0, s / 2]
    c.path(hs + base, closed=True, fill=PROT, color="protein", width=1.2)
    c.path(inner + base, closed=True, fill="white", color="protein", width=0.6)
    c.spline(packed(s, 0.095, 15) + base, color="dna", width=2.0, cap="round")
    # labels
    say(c, 0.0, 3.40, "head", "right")
    lead(c, (0.40, 3.38), (x - 0.42, 3.10))
    say(c, 0.0, 2.72, "DNA", "right")
    lead(c, (0.36, 2.72), (x - 0.34, 2.66))
    say(c, 0.0, 1.62, "tail", "right")
    lead(c, (0.40, 1.62), (x - 0.13, 1.56))
    say(c, 2.24, 1.62, "tail fibre", "right")
    lead(c, (2.46, 1.52), (x + 0.96, floor + 0.67))
    say(c, x, 0.31, "wall of the cell")
    # the two labels
    for y0, y1 in ((1.90, H - 0.02), (0.10, 1.74)):
        c.rounded_rect(3.24, y0, W, y1, 0.07, fill=FAINT, color=None)
    head(c, 4.26, H - 0.16, "a piece of protein")
    say(c, 4.26, 2.06, r"${}^{35}$S marks the coat")
    pts = np.array([(3.44 + 0.182 * k if j % 2 == 0 else 3.44 + 0.182 * (9 - k), (2.98, 2.50)[j] + 0.055 * (-1) ** k) for j in range(2) for k in range(10)])
    c.path(pts, color="protein", width=1.0)
    for k, p in enumerate(pts):
        c.circle(p, 0.092, fill="white" if k != 13 else tint("protein", 0.72), color="protein", width=0.8 if k != 13 else 1.4)
    say(c, *pts[13], "S")
    head(c, 4.26, 1.58, "a piece of DNA")
    say(c, 4.26, 0.27, r"${}^{32}$P marks the DNA")
    for k in range(8):
        u = 3.565 + 0.199 * k
        c.path([(u, 0.72), (u, 1.22)], color=tint("dna", 0.55), width=3.2)
        c.path([(u - 0.05, 0.97), (u + 0.05, 0.97)], color="white", width=1.4)
    for y, k in ((1.22, 0.62), (0.72, 0.80)):
        c.path([(3.565, y), (3.565 + 0.199 * 7, y)], color="dna", width=1.0)
        for j in range(8):
            c.circle((3.565 + 0.199 * j, y), 0.092, fill=tint("dna", k), color="dna", width=0.8)
            say(c, 3.565 + 0.199 * j, y, "P")
        for u, m in ((3.375, "5'" if y > 1 else "3'"), (3.565 + 0.199 * 7 + 0.19, "3'" if y > 1 else "5'")):
            say(c, u, y, m)
