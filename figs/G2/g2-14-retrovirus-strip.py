"""G2, Chapter 14, fig:g2-14-retrovirus-strip (section 3). How a retrovirus becomes a part of a chromosome."""

import numpy as np

from _g2_14 import CELL, ELEM, STRAND, enzyme, head, inch, lead, particle, rails, rna, say, w, wave
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.72
PANELS = 4
PW = W / 4
FLOOR = 0.52


def cell(c, x, y, bud=None):
    """The part of a cell below its membrane, from edge to edge of the panel. bud lifts the membrane."""
    pts = [(x - 0.61, y), (x - 0.40, y), (x - 0.2, y), (x, y), (x + 0.2, y), (x + 0.40, y), (x + 0.61, y)]
    if bud:
        pts = bud
    m = sh.spline(np.array(pts, float), 14)
    c.path(np.vstack([m, [(x + 0.61, FLOOR), (x - 0.61, FLOOR)]]), closed=True, fill=CELL, color=None)
    c.spline(m, color="membrane", width=2.4)


@figure("g2-14-retrovirus-strip", size=(W, H), aspect="equal",
        alt="Four panels. 1, enter: a round particle with an orange RNA thread and a plum enzyme joins with the membrane of a cell. 2, copy back: a blue strand of DNA grows on the orange RNA, with the "
            "enzyme at its 3' end. 3, join: a short double strand of DNA sits between two halves of a long grey-blue chromosome. 4, read out: orange RNA leaves the chromosome, and a new particle buds "
            "from the membrane.")
def strip(c):
    inch(c, W, H)
    for k, name in enumerate(("1  enter", "2  copy back", "3  join", "4  read out")):
        head(c, PW * (k + 0.5), H - 0.12, name)
        if k:
            c.path([(PW * k, 0.05), (PW * k, H - 0.05)], color="light", width=0.6)
    # 1
    x = PW * 0.5
    cell(c, x, 1.42)
    particle(c, x, 1.96, 0.30)
    c.arrow((x, 1.40), (x, 1.16), color="ink", width=1.3)
    rna(c, wave(x - 0.30, x + 0.30, 0.96, 0.03, 0.15), 2.0)
    c.circle((x + 0.12, 0.76), 0.055, n=24, fill="protein", color=None)
    c.circle((x - 0.12, 0.74), 0.055, n=24, fill="protein", color=None)
    say(c, x, 0.31, "RNA and enzymes")
    say(c, x, 0.11, "go in")
    # 2
    x = PW * 1.5
    c.path([(x - 0.61, FLOOR), (x + 0.61, FLOOR), (x + 0.61, 2.40), (x - 0.61, 2.40)], closed=True, fill=CELL, color=None)
    for y, a in ((1.86, 0.10), (1.02, -0.34)):
        rna(c, [(x - 0.52, y + 0.09), (x + 0.52, y + 0.09)], 2.4)
        for u in np.arange(x + a + 0.12, x + 0.50, 0.08):
            c.path([(u, y - 0.05), (u, y + 0.07)], color="muted", width=0.6)
        c.path([(x + a, y - 0.07), (x + 0.52, y - 0.07)], color="dna", width=2.4)
        enzyme(c, x + a, y + 0.01, 0.13, 0.18)
        say(c, x - 0.52, y + 0.25, "5'")
        say(c, x + 0.52, y + 0.25, "3'")
        say(c, x + 0.52, y - 0.23, "5'")
    c.arrow((x, 1.56), (x, 1.36), color="ink", width=1.3)
    say(c, x - 0.08, 2.24, "RNA", color="rna")
    say(c, x + 0.18, 0.79, "DNA", color="dna")
    say(c, x, 0.31, "reverse")
    say(c, x, 0.11, "transcriptase")
    # 3
    x = PW * 2.5
    c.path([(x - 0.61, FLOOR), (x + 0.61, FLOOR), (x + 0.61, 2.40), (x - 0.61, 2.40)], closed=True, fill=CELL, color=None)
    rails(c, x - 0.30, x + 0.30, 2.06, color=ELEM)
    c.arrow((x, 1.90), (x, 1.70), color="ink", width=1.3)
    for a in (-0.30, 0.30):
        enzyme(c, x + a, 2.06, 0.10, 0.13)
    rails(c, x - 0.60, x - 0.30, 1.44)
    rails(c, x + 0.30, x + 0.60, 1.44)
    c.arrow((x, 1.32), (x, 1.12), color="ink", width=1.3)
    rails(c, x - 0.60, x - 0.30, 0.86)
    rails(c, x - 0.30, x + 0.30, 0.86, color=ELEM)
    rails(c, x + 0.30, x + 0.60, 0.86)
    say(c, x, 0.31, "integrase joins it")
    say(c, x, 0.11, "to a chromosome")
    # 4
    x = PW * 3.5
    bud = [(x - 0.61, 1.72), (x - 0.38, 1.72), (x - 0.25, 1.76), (x - 0.25, 1.92), (x - 0.27, 2.10), (x - 0.12, 2.30), (x + 0.12, 2.30), (x + 0.27, 2.10), (x + 0.25, 1.92), (x + 0.25, 1.76), (x + 0.38, 1.72), (x + 0.61, 1.72)]
    cell(c, x, 1.72, bud)
    c.circle((x, 2.05), 0.17, n=40, fill="white", color="protein", width=1.0)
    for m in (-0.05, 0.05):
        rna(c, wave(x - 0.10, x + 0.10, 2.05 + m, 0.018, 0.08), 1.4)
    m = sh.spline(np.array(bud, float), 14)
    out = sh.normals(m)
    for a in np.linspace(0.28, 0.72, 7):
        p, d = m[int(a * len(m))], out[int(a * len(m))]
        d = d if (p + d - (x, 2.05)) @ (p + d - (x, 2.05)) > (p - (x, 2.05)) @ (p - (x, 2.05)) else -d
        c.path([p, p + 0.065 * d], color="protein", width=0.9)
        c.circle(tuple(p + 0.075 * d), 0.028, n=14, fill="protein", color=None)
    rails(c, x - 0.60, x - 0.30, 0.78)
    rails(c, x - 0.30, x + 0.30, 0.78, color=ELEM)
    rails(c, x + 0.30, x + 0.60, 0.78)
    c.arrow((x - 0.12, 0.90), (x - 0.12, 1.12), color="ink", width=1.3)
    rna(c, wave(x - 0.32, x + 0.32, 1.22, 0.03, 0.15), 2.0)
    rna(c, wave(x - 0.24, x + 0.40, 1.36, 0.03, 0.15), 2.0)
    c.arrow((x, 1.50), (x, 1.80), color="ink", width=1.3)
    say(c, x, 0.31, "RNA, proteins,")
    say(c, x, 0.11, "new particles")
