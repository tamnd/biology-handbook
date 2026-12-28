"""C1, Chapter 11, fig:basement-membrane. A cell anchored to the basement membrane: integrins tied to actin, and a
hemidesmosome tied to keratin, both gripping the woven mat below. One drawn unit is one nanometre, so the mat is to
scale. A drawing of our own.

Number [yurchenco2011]: the basement membrane is 50 nm to 100 nm thick."""


import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_11 import ACTIN, CELL, KERATIN, MATRIX, MEMBRANE, REACH, box, cell, integrin, lead, mat, skin_h

CODE = "C1"

THIN, THICK = 50, 100      # the basement membrane is 50 nm to 100 nm thick [yurchenco2011]
assert THIN == 50 and THICK == 100


@figure("c1-11-basement-membrane", size=(4.5, 3.0), alt="A cell sits on a thin mat drawn as two woven nets, one labelled collagen IV and one laminin. From the "
            "base of the cell, proteins cross the membrane: on the left a pair of integrins grip the laminin net "
            "outside and tie to a bundle of actin inside; on the right a cluster, the hemidesmosome, ties inside to a "
            "plaque and a keratin cable. A double arrow on the right marks the mat as 50 to 100 nanometres thick.")
def basement_membrane(c):
    inches(c, 4.5, 3.0)
    x0, x1, y0, y1, skin = 0.72, 3.2, 0.28, 1.08, 1.34
    c.polygon([(x0, skin), (x1, skin), (x1, 2.88), (x0, 2.88)], fill=CELL, color=None)
    # The mat: a net of collagen IV below, a net of laminin crosses above, the two woven together.
    box(c, x0, y0, x1, y1, fill=tint(MATRIX, 0.85), color=None)
    wire = tint(MATRIX, 0.1)
    for k, y in enumerate(np.arange(y0 + 0.08, y0 + 0.5, 0.13)):
        xs = np.arange(x0, x1 + 0.01, 0.155)
        c.polyline(np.stack([np.minimum(xs, x1), y + 0.032 * (-1.0) ** (np.arange(len(xs)) + k)], axis=1), color=wire, width=1.3)
        for x in xs[1 + k % 2:-1:2]:
            c.segment((x, y - 0.032), (x, y - 0.098 if k else y0), color=wire, width=1.3)
    for k in range(13):
        x, y = x0 + 0.14 + 0.185 * k, y1 - 0.12 - 0.17 * (k % 2)
        for a, long in ((90, 0.09), (200 + 25 * (k % 3), 0.12), (-20 - 25 * (k % 3), 0.12), (270, 0.17)):
            t = np.radians(a)
            c.segment((x, y), (x + long * np.cos(t), y + long * np.sin(t)), color="energy", width=1.5)
        c.circle((x, y - 0.17), 0.02, fill="energy", color="energy")
    skin_h(c, skin, x0, x1, 0.09)
    # Two integrins that tie to actin, and a hemidesmosome that ties to keratin.
    for x in (1.15, 1.45):
        integrin(c, x, y1 - 0.08, 1.62, 0.07, width=2.2)
        c.polygon(shape.place(shape.blob(0.1, 0.045), (x, 1.62)), fill=tint(REACH, 0.7), color=REACH, width=0.9)
    for k in range(4):
        c.path(shape.spline(np.array([(0.82, 1.98 + 0.045 * k), (1.15, 1.68 + 0.045 * k), (1.45, 1.68 + 0.045 * k), (1.8, 1.98 + 0.045 * k)])), color=ACTIN, width=1.4)
    t = np.linspace(-1, 1, 30)
    for u, high in ((2.32, 0.8), (2.56, 0.95)):
        c.polyline(np.stack([u + 0.16 * t, 1.62 + high * t ** 2], axis=1), color=KERATIN, width=2.2)
    for x in (2.24, 2.38, 2.52, 2.66):
        integrin(c, x, y1 - 0.08, 1.58, 0.05, width=1.8)
    box(c, 2.12, 1.56, 2.78, 1.68, fill=KERATIN, color=None)
    c.text((1.3, 2.3), "actin", pos="above", color=ACTIN, gap=0)
    for y, words, q, col in ((2.45, "keratin", (2.68, 2.24), KERATIN), (1.86, r"plaque of the\\hemidesmosome", (2.78, 1.64), KERATIN),
                             (1.32, "cell membrane", (3.16, 1.34), MEMBRANE), (0.94, "laminin", (3.06, 0.92), "energy"),
                             (0.42, "collagen IV", (3.1, 0.42), MATRIX)):
        lead(c, (3.26, y), q)
        lines(c, (3.28, y), words, pos="right", align="left", color=col, gap=0)
    lead(c, (0.68, 1.5), (1.12, 1.46))
    c.text((0.66, 1.5), "integrins", pos="left", color=REACH, gap=0)
    c.arrow((0.64, y0), (0.64, y1), color="accent", width=1.0, both=True)
    lines(c, (0.58, 0.68), r"50 to\\100 nm", pos="left", align="right", color="accent", gap=0)
