"""F1, Chapter 1, fig:size-ladder. The ladder of sizes in one tall picture, from a water molecule at 0.1 nanometre to
a blue whale at tens of metres. Eleven things sit at their true heights on a logarithmic scale, so each step of one
rung is a factor of ten. Three brackets group the rungs into molecules, cells and whole bodies. A dashed line marks
where the unaided eye gives out, at about a tenth of a millimetre. Sizes from Cell Biology by the Numbers [milo2015]
and, for the whale, from [goldbogen2019].
"""

from _f1_01 import CODE, ladder_y, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 1e-10, 1e2            # 0.1 nm and 100 m, in metres
EYE = 1e-4                     # the unaided eye gives out near 0.1 mm
SPINE = 34
DECADES = [(1e2, "100 m"), (1e1, "10 m"), (1e0, "1 m"), (1e-1, "10 cm"), (1e-2, "1 cm"), (1e-3, "1 mm"),
           (1e-4, "0.1 mm"), (1e-5, "10 µm"), (1e-6, "1 µm"), (1e-7, "100 nm"), (1e-8, "10 nm"),
           (1e-9, "1 nm"), (1e-10, "0.1 nm")]
ITEMS = [(3e-10, "water molecule, 0.3 nm"), (2.5e-8, "ribosome, 25 nm"), (1e-7, "a virus, 100 nm"),
         (2e-6, "E. coli, 2 µm"), (1.5e-5, "an animal cell, 15 µm"), (3e-4, "an onion cell, 0.3 mm"),
         (1e-3, "a grain of sand, 1 mm"), (1.2e-2, "a honey bee, 1.2 cm"), (9e-2, "a mouse, 9 cm"),
         (1.7e0, "a person, 1.7 m"), (3e1, "a blue whale, 30 m")]
REGIONS = [(1e-10, 1e-7, "molecules"), (3e-7, 1e-3, "cells"), (3e-3, 1e2, "bodies")]
Y0, Y1 = 5, 96


@figure("f1-01-size-ladder", size=(w(1), 3.6), aspect="auto",
        alt="A tall ladder of sizes in powers of ten, from 0.1 nanometre at the bottom to 100 metres at the top, each"
            " rung ten times the one below. Eleven living things and molecules sit at their true heights: a water"
            " molecule at 0.3 nanometres, a ribosome at 25 nanometres, a virus at 100 nanometres, an Escherichia coli"
            " cell at 2 micrometres, an animal cell at 15 micrometres, an onion cell at 0.3 millimetre, a grain of"
            " sand at 1 millimetre, a honey bee at 1.2 centimetres, a mouse at 9 centimetres, a person at 1.7 metres"
            " and a blue whale at 30 metres. Three brackets on the left group the rungs: molecules at the bottom,"
            " cells in the middle, and whole bodies at the top. A dashed line across the ladder at about a tenth of a"
            " millimetre marks where the unaided eye gives out: everything below it needs a lens.")
def size_ladder(c):
    def Y(v):
        return ladder_y(v, LO, HI, Y0, Y1)

    # the brackets that group the rungs
    for lo, hi, name in REGIONS:
        yb, yt = Y(lo), Y(hi)
        c.brace((18, yb), (18, yt), name, math=False)

    # the spine with a tick and a label at each power of ten
    c.segment((SPINE, Y0), (SPINE, Y1), color="ink", width=1.2)
    for v, name in DECADES:
        y = Y(v)
        c.tick((SPINE, y), (-1, 0), length=3.0)
        c.text((SPINE - 2.5, y), name, pos="left", size="footnotesize", color="mutedtext")

    # the eye line: where the unaided eye gives out; no label stands on it
    ye = Y(EYE)
    c.segment((SPINE, ye), (100, ye), color="accent", width=1.0, dash="dashed")
    c.text((100, ye), "the eye stops here", pos="above left", size="footnotesize", color="accent", gap=1.5)

    # the items, each a dot at its true height with a leader to a label on the right; the labels of the things the
    # eye can see stand above the eye line, the others below it
    order = sorted(ITEMS, key=lambda item: -item[0])
    above = [item for item in order if item[0] > EYE]
    below = [item for item in order if item[0] < EYE]
    heights = [Y1 - 2 - i * (Y1 - 2 - ye - 4.5) / (len(above) - 1) for i in range(len(above))]
    heights += [ye - 6 - i * (ye - 6 - Y0 - 2) / (len(below) - 1) for i in range(len(below))]
    for (v, words), ay in zip(above + below, heights):
        c.point((SPINE, Y(v)), color="ink", r=1.6)
        c.polyline([(SPINE, Y(v)), (49, ay), (51, ay)], color="muted", width=0.5)
        c.text((52, ay), words, pos="right", size="footnotesize")
