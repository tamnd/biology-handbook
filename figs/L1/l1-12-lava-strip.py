"""L1, Chapter 12, fig:l1-12-lava-strip. One piece of Surtsey in four steps, which end in a meadow. Our own drawing; the
panels match mech:l1-12-lava-steps."""

import numpy as np

from _l1_12 import CODE, LAVA, SEA, SOIL, cushion, gull, lump, rect, tuft, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
PW, PH = 1.24, 1.02
SAND = tint("ink", 0.72)
TOP = 0.42


def island(c):
    """Sea behind, rough lava with a sheet of dark sand in front."""
    rect(c, 0, TOP - 0.06, PW, 0.72, fill=SEA, color=None)
    c.segment((0, 0.72), (PW, 0.72), color="water", width=0.8)
    g = sh.rng("lava", 3)
    xs = np.linspace(0, PW, 17)
    top = [(x, TOP + g.uniform(-0.035, 0.045)) for x in xs]
    c.polygon([(0, 0), *top, (PW, 0)], fill=LAVA, color=None)
    c.path(top, color="ink", width=1.0)
    c.polygon(lump(0.62, 0.17, 0.50, 0.105, "sand"), fill=SAND, color=None)
    for k, (x, y) in enumerate(((0.10, 0.27), (0.40, 0.33), (0.88, 0.32), (1.10, 0.12), (0.18, 0.06))):
        c.path([(x - 0.06, y), (x - 0.01, y + 0.045), (x + 0.03, y + 0.01), (x + 0.08, y + 0.035)], color="ink", width=0.8)


CUSHIONS = ((0.30, 0.10), (0.66, 0.21), (1.00, 0.13))


@figure("l1-12-lava-strip", size=(w(1), 1.5), panels=4, cols=4, aspect="equal",
        alt="Four panels from left to right of the same piece of dark lava beside the sea. Panel a, bare lava: rough black rock and sand with no plant. Panel b, beach plants: three low green"
            " cushions stand far apart in the sand. Panel c, gulls nest: two white gulls with grey wings sit between the cushions, and tufts of grass stand near them. Panel d, a meadow: a"
            " closed cover of grass on a brown layer of soil on the left half, with one gull, while the right half stays bare black lava.")
def lava_strip(p1, p2, p3, p4):
    for p, name in ((p1, "bare lava"), (p2, "beach plants"), (p3, "gulls nest"), (p4, "a meadow")):
        p.view(0, PW, 0, PH)
        p.caption = name
        island(p)
    for k, (x, y) in enumerate(CUSHIONS):
        cushion(p2, x, y, 0.13, 0.11, key=k)
    for k, (x, y) in enumerate(CUSHIONS):
        cushion(p3, x, y, 0.13, 0.11, key=k)
    for x, y, s in ((0.10, 0.12, 0.20), (0.46, 0.24, 0.19), (0.52, 0.06, 0.20), (0.84, 0.26, 0.19), (0.80, 0.06, 0.20), (1.16, 0.20, 0.19)):
        tuft(p3, x, y, s)
    gull(p3, 0.34, 0.27, 0.42)
    gull(p3, 0.96, 0.27, 0.42, mirror=True)
    half = 0.66
    p4.polygon([(0, 0.16), (0, TOP + 0.09), (0.30, TOP + 0.10), (half - 0.06, TOP + 0.06), (half + 0.05, TOP - 0.02), (half, 0.16)], fill=SOIL, color="ink", width=0.9)
    gull(p4, 0.33, TOP + 0.15, 0.42)
    for k in range(17):
        x = 0.02 + 0.0385 * k
        tuft(p4, x, TOP + (0.07 if x < 0.55 else 0.02) - 0.02 * (k % 2), 0.13 + 0.03 * (k % 3), n=4)
