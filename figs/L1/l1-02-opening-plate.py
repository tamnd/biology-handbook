"""L1, Chapter 2, fig:l1-02-opening-plate. The rain of one year at Bilma (18.7 N, 13 mm) and at Thandwe (18.5 N, 5,384 mm),
as water in a tube beside a person of 1.7 m. One scale for the tubes, the persons and the bar."""

from _l1_02 import CODE, LEAF, PALE_LEAF, SAND, SOIL, WATER, lines, person, rect, sun, table, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.tikz import BACK

ROWS = {r["station"]: r for r in table("stations.csv")}
DRY, WET = (float(ROWS[k]["rain_mm"]) / 1000 for k in ("Bilma", "Thandwe"))
assert (round(1000 * DRY), round(1000 * WET)) == (13, 5384)
M = 0.42                 # inches for one metre
G = 0.62                 # the height of the ground


def tube(c, x, high):
    rect(c, x - 0.13, G, x + 0.13, G + max(high * M, 0.012), fill=WATER, color=None)
    c.path([(x - 0.13, G + 5.6 * M), (x - 0.13, G), (x + 0.13, G), (x + 0.13, G + 5.6 * M)], color="ink", width=1.0)


def big_leaf(c, x, y, long, turn, fill=LEAF):
    import math
    t = math.radians(turn)
    pts = [(0, 0), (0.25, 0.17), (0.6, 0.16), (1, 0), (0.6, -0.16), (0.25, -0.17)]
    at = [(x + long * (a * math.cos(t) - b * math.sin(t)), y + long * (a * math.sin(t) + b * math.cos(t))) for a, b in pts]
    c.spline(at, closed=True, fill=fill, color="ink", width=0.6)
    c.segment(at[0], at[3], color="ink", width=0.5)


@figure("l1-02-opening-plate", size=(w(1), 3.45), aspect="equal",
        alt="Two scenes at one scale. Left, Bilma in the Sahara: sand, a sun, a person, and a tall glass tube with a film"
            " of water at its foot, marked 13 mm. Right, Thandwe on the coast of Myanmar: the same person and tube"
            " between forest trunks and large leaves, with water up to 5,384 mm, about three times the height of the"
            " person.")
def plate(c):
    W, H = w(1), 3.45
    c.view(0, W, 0, H)
    # the dry place
    c.spline([(0.06, G), (0.45, G + 0.16), (0.95, G + 0.30), (1.5, G + 0.10), (2.0, G + 0.20), (2.42, G)], color="muted",
             width=0.8, fill=SAND, layer=BACK)
    rect(c, 0.06, G - 0.16, 2.42, G, fill=SAND, color=None)
    c.segment((0.06, G), (2.42, G), color="ink", width=0.9)
    sun(c, 0.5, 2.85, r=0.13)
    person(c, 0.98, G, 1.7 * M)
    tube(c, 1.62, DRY)
    c.path([(1.66, G + 0.03), (1.90, G + 0.36)], color="ink", width=0.6)
    c.text((1.90, G + 0.36), "13 mm", pos="above right", gap=1)
    lines(c, 1.24, 0.31, ["Bilma, Niger", "18.7° N, 27.5 °C"])
    # the wet place
    x0 = 2.86
    for x, a in ((3.02, 0.10), (3.52, 0.05), (4.80, 0.12), (5.10, 0.05)):
        c.polygon([(x - 1.5 * a, G), (x + 1.5 * a, G), (x + a, G + 0.35), (x + a, H - 0.06), (x - a, H - 0.06),
                   (x - a, G + 0.35)], fill=SOIL, color="ink", width=0.8)
    for x, y, long, turn, fill in ((3.02, 3.15, 0.55, 20, LEAF), (3.52, 2.72, 0.45, 150, PALE_LEAF),
                                   (3.52, 2.35, 0.42, 25, LEAF), (4.80, 2.25, 0.32, 160, PALE_LEAF),
                                   (4.80, 3.2, 0.42, 30, LEAF), (3.52, 1.95, 0.42, 160, LEAF),
                                   (3.10, 0.62, 0.55, 62, LEAF), (3.10, 0.62, 0.5, 105, PALE_LEAF),
                                   (4.93, 0.62, 0.5, 100, LEAF), (4.93, 0.62, 0.42, 62, PALE_LEAF)):
        big_leaf(c, x, y, long, turn, fill)
    rect(c, x0, G - 0.16, W - 0.04, G, fill=SOIL, color=None)
    c.segment((x0, G), (W - 0.04, G), color="ink", width=0.9)
    person(c, 3.80, G, 1.7 * M)
    tube(c, 4.33, WET)
    c.text((4.33, G + 5.6 * M), "5,384 mm", pos="above", gap=3, halo=True)
    lines(c, 4.05, 0.31, ["Thandwe, Myanmar", "18.5° N, 26.3 °C"])
    # the scale
    c.segment((2.64, G), (2.64, G + M), color="ink", width=2.2)
    c.text((2.64, G + M), "1 m", pos="above", gap=3)
