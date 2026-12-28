"""F1, Chapter 1, fig:summary. The chapter on one picture. A short ladder of sizes with four anchor points, a bracket
that counts the factors of ten from a water molecule to a blue whale, and the line where the unaided eye gives out.
"""

from _f1_01 import CODE, ladder_y, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 1e-10, 1e2
EYE = 1e-4
SPINE = 40
Y0, Y1 = 6, 94
DECADES = [(1e2, "100 m"), (1e0, "1 m"), (1e-2, "1 cm"), (1e-4, "0.1 mm"), (1e-6, "1 µm"), (1e-8, "10 nm"),
           (1e-10, "0.1 nm")]
ANCHORS = [(3e-10, "water molecule"), (2e-6, "E. coli"), (1.7e0, "a person"), (3e1, "a blue whale")]


@figure("f1-01-summary", size=(w(0.7), 3.4), aspect="auto",
        alt="A ladder of sizes in powers of ten from 0.1 nanometre to 100 metres, marked in decades. Four"
            " points are labelled: a water molecule near the bottom, an Escherichia coli cell, a person, and a"
            " blue whale near the top. A tall bracket beside the ladder runs from the water molecule to the blue"
            " whale and reads about eleven factors of ten. A dashed line near a tenth of a millimetre marks"
            " where the unaided eye gives out; everything below it needs a lens.")
def summary(c):
    def Y(v):
        return ladder_y(v, LO, HI, Y0, Y1)

    c.segment((SPINE, Y0), (SPINE, Y1), color="ink", width=1.2)
    for v, name in DECADES:
        y = Y(v)
        c.tick((SPINE, y), (-1, 0), length=3.0)
        c.text((SPINE - 2.5, y), name, pos="left", size="footnotesize", color="mutedtext")

    ye = Y(EYE)
    c.segment((SPINE, ye), (98, ye), color="accent", width=1.0, dash="dashed")
    c.text((98, ye), "the eye stops here", pos="above left", size="footnotesize", color="accent")

    for v, name in ANCHORS:
        y = Y(v)
        c.point((SPINE, y), color="ink", r=2.0)
        c.text((SPINE + 3, y), name, pos="right", size="footnotesize")

    c.brace((15, Y(3e-10)), (15, Y(3e1)), "about 11 factors of ten", math=False)
