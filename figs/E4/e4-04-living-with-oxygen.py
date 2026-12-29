"""E4, Chapter 4, fig:e4-04-living-with-oxygen (07-living-with-oxygen.md). Oxygen in mud, and what it does in a cell. After Imlay (2013)."""

import math

from _e4_04 import CODE, GAS, RUST, SEA_PALE, curve, oval, rect, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.3
BRIM, BROWN, BLACK = 2.5, 2.02, 0.42       # the surface of the mud, the foot of the brown layer, the foot of the drawing


def mud(c):
    x0, x1 = 0.04, 2.3
    c.polygon(rect(x0, BROWN, x1, 3.2), fill=SEA_PALE, color=None)
    brim = curve([(x0, BRIM), (0.5, BRIM + 0.02), (1.0, BRIM - 0.01), (1.6, BRIM + 0.02), (x1, BRIM)])
    c.polygon([(x0, BROWN), *brim, (x1, BROWN)], fill="#C8A27A", color=None)
    c.polygon(rect(x0, BLACK, x1, BROWN), fill="#4A4644", color=None)
    c.path(brim, color="ink", width=0.9)
    c.segment((x0, 3.2), (x1, 3.2), color="water", width=1.2)
    rng = sh.rng("e4-04-mud", 5)
    for _ in range(26):
        x, y = x0 + 0.05 + 2.1 * rng.rand(), BLACK + 0.06 + 1.4 * rng.rand()
        if not (0.05 < x < 1.35 and 1.0 < y < 1.75):
            c.circle((x, y), 0.012 + 0.012 * rng.rand(), fill="#6E6865", color=None, n=10)
    # the amount of oxygen
    c.path([(1.42, 3.12), (1.42, BROWN)], color="ink", width=0.7)
    c.path(curve([(2.12, 3.12), (2.12, 2.8), (2.08, 2.56), (1.86, 2.36), (1.6, 2.2), (1.46, 2.1), (1.42, 2.03)]), color="plastid", width=2.2)
    say(c, x0 + 0.08, 2.98, "water", pos="right", gap=0)
    say(c, x0 + 0.08, 2.26, "brown mud", pos="right", gap=0)
    say(c, x0 + 0.08, 1.6, ["black mud,", "no oxygen"], pos="right", gap=0, color="white")
    say(c, 1.49, 2.8, "oxygen", pos="right", gap=0, color="plastid")
    c.arrow((2.38, BROWN), (2.38, BRIM), both=True, width=0.8)
    c.polygon(rect(x0, BLACK, x1, 3.2), fill=None, color="ink", width=0.8)


def gas(c, x, y, r=0.062):
    for s in (-0.78, 0.78):
        c.circle((x + s * r, y), r, fill="white", color="plastid", width=1.0, n=28)


def cluster(c, x, y, lost=False):
    """Four iron and four sulfur atoms, drawn flat; with lost one iron atom is gone."""
    p = [(math.cos(math.radians(45 * k + 22.5)) * 0.15, math.sin(math.radians(45 * k + 22.5)) * 0.15) for k in range(8)]
    gone = 7 if lost else None
    for k in range(8):
        if gone not in (k, (k + 1) % 8):
            c.segment((x + p[k][0], y + p[k][1]), (x + p[(k + 1) % 8][0], y + p[(k + 1) % 8][1]), color="ink", width=0.8)
    for k, (dx, dy) in enumerate(p):
        if k != gone:
            c.circle((x + dx, y + dy), 0.05, fill=RUST if k % 2 else "#E3C25A", color="ink", width=0.6, n=24)
    if lost:
        c.arrow((x + 0.19, y - 0.09), (x + 0.36, y - 0.17), width=0.8)
        c.circle((x + 0.43, y - 0.2), 0.05, fill=RUST, color="ink", width=0.6, n=24)


def cell(c):
    x0, x1 = 2.86, W - 0.03
    c.rounded_rect(x0, BLACK, x1, 2.9, 0.32, fill=tint("rna", 0.88), color="ink", width=1.4)
    x = 3.36
    gas(c, x, 3.12)
    say(c, x + 0.17, 3.12, "oxygen", pos="right", gap=0)
    c.arrow((x, 3.02), (x, 2.55), color="plastid", width=1.4)
    say(c, x + 0.1, 2.66, "by accident", pos="right", gap=0, color="mutedtext")
    say(c, x, 2.42, "superoxide")
    c.arrow((x, 2.28), (x, 1.78), width=1.2)
    say(c, x + 0.1, 2.03, "enzyme 1", pos="right", gap=0, color="mutedtext")
    say(c, x + 0.02, 1.65, ["hydrogen", "peroxide"])
    c.arrow((x, 1.34), (x, 0.86), width=1.2)
    say(c, x + 0.1, 1.1, "enzyme 2", pos="right", gap=0, color="mutedtext")
    say(c, x + 0.02, 0.73, ["water and", "oxygen"])
    c.arrow((3.78, 2.42), (4.36, 2.3), color="accent", width=1.4)
    cluster(c, 4.62, 2.2, lost=True)
    say(c, 4.72, 1.76, ["iron and", "sulfur lose", "an iron atom"])


@figure("e4-04-living-with-oxygen", size=(W, H), aspect="equal",
        alt="Panel a: a cut through the edge of a pond, with water, a thin brown layer of mud and a thick black one. A curve shows that oxygen falls to zero within a few millimetres. Panel b:"
            " a cell. Oxygen enters and by accident becomes superoxide. One enzyme turns it into hydrogen peroxide, and a second turns this into water and oxygen. An arrow leads from"
            " superoxide to a cluster of iron and sulfur that loses an iron atom.")
def living(c):
    c.view(0, W, 0, H)
    mud(c)
    cell(c)
    say(c, 2.46, 2.36, ["a few", "mm"], pos="right", gap=0)
    say(c, 1.2, 0.17, "(a)~the edge of a pond")
    say(c, 4.05, 0.17, "(b)~a cell in air")
