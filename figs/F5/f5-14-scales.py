"""F5, Chapter 14, fig:f5-14-scales (08-fitting-across-scales.md). Four systems in which one kind of data fixes a mix of
two rates: an enzyme, virus in the blood, a flock of cranes and a tree of species. Our own drawings, not to scale."""

import math

from _f5_14 import CODE, crane, sheet, smooth, w, words  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.tikz import FILL

SIZE = (w(1), 2.35)
WIDE = 1.29


def enzyme(c, x, y):
    out = [(x + 0.34 * math.cos(a) * (1 + 0.05 * math.sin(3 * a)), y + 0.32 * math.sin(a) * (1 + 0.04 * math.cos(2 * a)))
           for a in (math.radians(28 + 304 * k / 60) for k in range(61))]
    notch = [(x + 0.2, y - 0.1), (x + 0.13, y), (x + 0.2, y + 0.1)]
    c.polygon(out + notch, fill=tint("accent", 0.75), color="ink", width=0.9)
    hexagon(c, x + 0.44, y + 0.24)


def hexagon(c, x, y, r=0.065):
    c.polygon([(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)],
              fill="white", color="ink", width=0.8)


def virus(c, x, y, r=0.05):
    for k in range(8):
        a = 2 * math.pi * k / 8
        c.segment((x + r * math.cos(a), y + r * math.sin(a)), (x + 1.6 * r * math.cos(a), y + 1.6 * r * math.sin(a)),
                  width=0.6)
    c.circle((x, y), r, fill=tint("accent", 0.5), color="ink", width=0.6)


def blood(c, x, y):
    c.polygon(smooth([(x, y + 0.42), (x + 0.12, y + 0.18), (x + 0.24, y - 0.06), (x + 0.2, y - 0.27), (x, y - 0.36),
                      (x - 0.2, y - 0.27), (x - 0.24, y - 0.06), (x - 0.12, y + 0.18)]), fill="white", color="ink",
              width=0.9, layer=FILL)
    for dx, dy in ((0, 0.13), (-0.11, -0.05), (0.1, -0.08), (-0.02, -0.22)):
        virus(c, x + dx, y + dy)
    c.segment((x - 0.56, y - 0.08), (x - 0.27, y - 0.08), width=1.1, arrow="->")
    c.segment((x + 0.27, y - 0.08), (x + 0.56, y - 0.08), width=1.1, arrow="->")


def flock(c, x, y):
    for dx in (-0.42, -0.14, 0.14):
        crane(c, x + dx, y - 0.34, 0.68, width=0.5)
    crane(c, x + 0.42, y - 0.34, 0.5, width=0.5, fill=tint("accent", 0.35))


def tree(c, x, y):
    def fork(x0, y0, x1, tops):
        c.segment((x0, min(tops)), (x0, max(tops)), width=0.9)
        return [(x0, q) for q in tops]
    edge = x + 0.5
    c.segment((x - 0.55, y - 0.02), (x - 0.4, y - 0.02), width=0.9)
    fork(x - 0.4, y, 0, (y + 0.2, y - 0.24))
    c.segment((x - 0.4, y + 0.2), (x - 0.1, y + 0.2), width=0.9)
    fork(x - 0.1, y, 0, (y + 0.34, y + 0.08))
    c.segment((x - 0.1, y + 0.34), (edge, y + 0.34), width=0.9)
    c.segment((x - 0.1, y + 0.08), (edge, y + 0.08), width=0.9)
    c.segment((x - 0.4, y - 0.24), (x + 0.12, y - 0.24), width=0.9)
    fork(x + 0.12, y, 0, (y - 0.14, y - 0.34))
    c.segment((x + 0.12, y - 0.14), (edge, y - 0.14), width=0.9)
    c.segment((x + 0.12, y - 0.34), (edge, y - 0.34), width=0.9)
    for pts in ([(x + 0.1, y + 0.34), (x + 0.1, y + 0.21), (x + 0.36, y + 0.21)],
                [(x - 0.22, y - 0.24), (x - 0.22, y - 0.06), (x + 0.2, y - 0.06)]):
        c.path(pts, width=0.9, dash="dashed", color="accent")


CASES = [(enzyme, "a molecule", "$V_\\mathrm{max}/K_\\mathrm{M}$", "+ thick sugar"),
         (blood, "a body", "$k/g$", "+ a block"),
         (flock, "a flock", "$b - d$", "+ brown young"),
         (tree, "a tree of species", "a mix of rates", "+ fossils")]


@figure("f5-14-scales", size=SIZE,
        alt="Four small drawings in a row: an enzyme with an empty notch and one sugar, a drop of blood with virus"
            " particles and an arrow in and out, three white cranes and a small brown one, and a tree of species with"
            " two dashed twigs. Under each stand two short lines.")
def scales(c):
    sheet(c, *SIZE)
    for k, (draw, name, first, second) in enumerate(CASES):
        x = WIDE * (k + 0.5) + 0.01
        words(c, x, 2.12, name)
        draw(c, x, 1.4)
        words(c, x, 0.68, first)
        words(c, x, 0.42, second, color="accent")
        if k:
            c.segment((WIDE * k, 0.3), (WIDE * k, 2.1), color="light", width=0.6)
