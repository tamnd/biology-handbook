"""L1, Chapter 4, fig:l1-04-sloping-bed (04-neighbours-shrink-the-niche.md). Two ways to make a slope from wet to dry: the ramp of
Ellenberg (refs/hector2012.yaml; soil from 50 to 200 cm, water at one level) and tubs with one thickness of soil, as in the
test of Bartelheimer and Poschlod (refs/bartelheimer2016.yaml). The heights of panel a are 2.4 times as large as true."""

from _l1_04 import CODE, w, words  # noqa: F401
from bhb.figlib import figure, tint

WET, DRY = tint("accent", 0.55), tint("ink", 0.82)
WATER = 0.58                # the level of the water in the tank, in metres above the floor


def grass(c, x, y, h=0.3, n=5):
    for k in range(n):
        d = (k - (n - 1) / 2) / n
        c.spline([(x + 0.05 * d, y), (x + 0.16 * d, y + 0.6 * h), (x + 0.42 * d, y + h * (1 - 0.5 * abs(d)))], color="ink",
                 width=0.7)


@figure("l1-04-sloping-bed", size=(w(0.95), 2.2), panels=2, cols=2, aspect="equal", share=False, ratios=(1.12, 1),
        alt="Two drawings in cut. Panel a, the ramp of 1953: a long tank with level water and soil that rises from 50"
            " centimetres at the left to 200 centimetres at the right, where the water is 140 centimetres below the"
            " surface. Panel b, the test of 2016: four tubs with the same thickness of soil, and a water level that is high"
            " in the first tub and lower in each next one. Grass stands on all of the soil.")
def sloping_bed(a, b):
    a.view(-0.75, 5.0, -0.5, 2.6)
    long = 4.1

    def top(x):
        return 0.5 + 1.5 * x / long
    xw = (WATER - 0.5) / 1.5 * long
    a.polygon([(0, 0), (long, 0), (long, WATER), (xw, WATER), (0, 0.5)], fill=WET, color=None)
    a.polygon([(xw, WATER), (long, WATER), (long, 2.0)], fill=DRY, color=None)
    a.polygon([(0, 0.5), (xw, WATER), (0, WATER)], fill=tint("accent", 0.8), color=None)
    a.segment((0, WATER), (long, WATER), color="accent", width=1.4, dash="dashed")
    a.segment((0, 0.5), (long, 2.0), color="ink", width=1.0)
    a.path([(0, 0.95), (0, 0), (long, 0), (long, 2.25)], color="ink", width=2.0)
    for k in range(9):
        x = 0.24 + 0.45 * k
        grass(a, x, top(x), 0.42)
    a.arrow((long - 0.32, WATER + 0.03), (long - 0.32, top(long - 0.32) - 0.03), color="ink", width=0.8, both=True)
    words(a, long - 0.42, 1.18, "140 cm", pos="left")
    words(a, -0.06, 0.25, "50 cm", pos="left")
    words(a, long + 0.06, 1.0, "200", "cm", step=0.32, pos="right")
    words(a, 1.9, 0.27, "water in the soil")
    words(a, 0.3, -0.3, "wet", color="mutedtext")
    words(a, long - 0.3, -0.3, "dry", color="mutedtext")
    a.caption = "the old tank"
    b.view(-0.1, 5.2, -0.5, 2.6)
    for k, level in enumerate((1.12, 0.84, 0.56, 0.28)):
        x = 0.05 + 1.3 * k
        b.polygon([(x, 0), (x + 1, 0), (x + 1, level), (x, level)], fill=WET, color=None)
        b.polygon([(x, level), (x + 1, level), (x + 1, 1.25), (x, 1.25)], fill=DRY, color=None)
        b.segment((x, level), (x + 1, level), color="accent", width=1.4, dash="dashed")
        b.segment((x, 1.25), (x + 1, 1.25), color="ink", width=1.0)
        b.path([(x, 1.5), (x, 0), (x + 1, 0), (x + 1, 1.5)], color="ink", width=2.0)
        for q in (0.28, 0.72):
            grass(b, x + q, 1.25, 0.42)
    words(b, 0.55, -0.3, "wet", color="mutedtext")
    words(b, 4.45, -0.3, "dry", color="mutedtext")
    b.caption = "the newer test"
