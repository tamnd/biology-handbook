"""B1, Chapter 6, fig:b1-06-biofilm-strip (section 6). A biofilm in four steps: a cell lands, a group, a mound with channels, cells leave."""

import numpy as np

from _b1_06 import CODE, GREY, rod, say, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 3.5
VW, VH = 2.52, 1.42
JELLY = tint("series2", 0.72)
AIRY, DARK = "white", tint("ink", 0.30)
L, D = 0.20, 0.085


def ground(c):
    c.view(0, VW, 0, VH)
    c.polygon([(0, 0.02), (VW, 0.02), (VW, 0.16), (0, 0.16)], fill=GREY, color=None)
    c.segment((0, 0.16), (VW, 0.16), color="ink", width=1.2)


def mound(c, x0, half, high, dents, gap=None):
    """The jelly of the mound in pieces between the channels, and the cells in it: pale near the water, dark inside."""
    cuts = [-half, *dents, half]
    for a, b in zip(cuts[:-1], cuts[1:], strict=True):
        a = a + (0.055 if a != -half else 0)
        b = b - (0.055 if b != half else 0)
        xs = np.linspace(a, b, 60)
        ys = [high * np.sqrt(max(0.0, 1 - (x / half) ** 2)) for x in xs]
        if gap:
            ys = [min(y, gap[2] + 0.10 * abs(x - gap[0]) / gap[1]) if abs(x - gap[0]) < gap[1] else y for x, y in zip(xs, ys, strict=True)]
        c.polygon([(x0 + a, 0.16), *[(x0 + x, 0.16 + y) for x, y in zip(xs, ys, strict=True)], (x0 + b, 0.16)], fill=JELLY, color="series2", width=0.8)
    rng = np.random.default_rng(3)
    for j, y in enumerate(np.arange(0.07, high, 0.115)):
        for x in np.arange(-half + 0.08 + 0.12 * (j % 2), half, 0.235):
            if any(abs(x - d) < 0.165 for d in dents):
                continue
            room = high * np.sqrt(max(0.0, 1 - ((abs(x) + 0.10) / half) ** 2)) if abs(x) + 0.10 < half else 0
            if y > room - 0.045:
                continue
            if gap and abs(x - gap[0]) < gap[1] and y > gap[2]:
                continue
            c_dark = room - y > 0.30 and abs(x) < half - 0.30
            rod(c, x0 + x, 0.16 + y, L, D, rng.uniform(-14, 14), fill=DARK if c_dark else AIRY, width=0.7)


@figure("b1-06-biofilm-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels, each a side view of a surface under water. Panel a: three rod-shaped cells with a tail swim, and one cell lies on the surface. Panel b: a "
            "small group of cells without tails lies on the surface in a pale jelly. Panel c: a high mound of many cells in jelly, with two water channels through "
            "it. Cells near the outside are light and cells deep inside are dark. Panel d: at the top of the mound the jelly is open, and three cells with tails "
            "swim away.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        ground(c)
    for x, y, t in ((0.55, 1.10, -18), (1.45, 1.18, 12), (2.05, 0.78, -35)):
        rod(a, x, y, L, D, t, fill=AIRY, tail=0.26)
    rod(a, 1.10, 0.16 + D / 2 + 0.005, L, D, 0, fill=AIRY)
    a.arrow((0.92, 0.72), (1.06, 0.36), color="ink", width=1.4)
    xs = np.linspace(-0.62, 0.62, 40)
    b.polygon([(1.26 - 0.62, 0.16), *[(1.26 + x, 0.16 + 0.34 * np.sqrt(max(0.0, 1 - (x / 0.62) ** 2))) for x in xs], (1.26 + 0.62, 0.16)], fill=JELLY, color="series2", width=0.8)
    for x, y, t in ((-0.40, 0.06, 0), (-0.14, 0.055, 4), (0.13, 0.06, -5), (0.39, 0.06, 0), (-0.26, 0.165, 8), (0.0, 0.17, -4), (0.26, 0.165, 5)):
        rod(b, 1.26 + x, 0.16 + y, L, D, t, fill=AIRY)
    say(b, 1.26, 0.72, "jelly")
    b.path([(1.26, 0.62), (1.26, 0.45)], color="ink", width=0.6)
    mound(d, 1.26, 1.12, 0.92, (-0.38, 0.40))
    say(d, 0.10, 1.24, "water channel", pos="right")
    d.path([(0.66, 1.14), (0.88, 0.80)], color="ink", width=0.6)
    mound(e, 1.26, 1.12, 0.80, (-0.38, 0.40), gap=(0.0, 0.19, 0.42))
    for x, y, t in ((1.27, 0.93, 84), (1.72, 1.24, 35), (0.70, 1.20, 150)):
        rod(e, x, y, L, D, t, fill=AIRY, tail=0.20)
    a.caption = "a cell lands"
    b.caption = "a group in its jelly"
    d.caption = "a thick film"
    e.caption = "some leave"
