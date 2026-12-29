"""M2, Chapter 11, fig:m2-11-ketone. From the liver to brain and heart, and how much is in the blood.

The ranges are those of the text (Kolb and co-workers 2021; Puchalska and Crawford 2017). The scale is logarithmic."""

import math

from _m2_11 import FRONT, inch, lines
from bhb.figlib import BACK, figure, tint

RANGES = [("fed, or one night without food", 0.1, 0.4, False), ("one or two days without food", 1, 2, False),
          ("two weeks without food", 5, 7, False), ("diabetes with too little insulin", 3, 25, True)]


@figure(
    "m2-11-ketone",
    size=(5.35, 3.45),
    alt=(
        "Above: a liver and, across the blood, a brain and a heart. In the liver acetyl-CoA becomes acetoacetate and 3-hydroxybutyrate. An"
        " arrow through the blood leads to brain and heart, where both become acetyl-CoA again. A thin arrow from acetoacetate leads to"
        " acetone in the breath. Below: a logarithmic scale of the ketone bodies in the blood, in thousandths of a mole for each litre."
        " Fed or one night without food 0.1 to 0.4, one or two days without food 1 to 2, two weeks without food 5 to 7, and, coloured,"
        " diabetes with too little insulin 3 to 25."
    ))
def ketone(c):
    inch(c)
    liver = [(0.02, 0.02), (0.1, 0.5), (0.7, 0.62), (1.6, 0.6), (2.42, 0.42), (2.5, 0.2), (2.05, -0.06), (1.35, -0.3), (0.55, -0.52), (0.12, -0.42)]
    c.spline(liver, closed=True, fill=tint("protein", 0.82), color="ink", width=1.1, layer=BACK)
    c.text((0.55, 0.13), "acetyl-CoA")
    c.text((1.72, 0.32), "acetoacetate")
    c.text((1.22, -0.12), "3-hydroxybutyrate")
    c.arrow((0.9, 0.16), (1.28, 0.28), width=1.3)
    for s in (-0.02, 0.02):
        a, b = ((1.62 + s, 0.23), (1.5 + s, -0.03))
        c.arrow(a, b, width=0.9) if s < 0 else c.arrow(b, a, width=0.9)
    c.text((0.42, 0.75), "liver")
    # a brain and a heart
    brain = [(4.0, 0.3), (3.98, 0.55), (4.2, 0.74), (4.55, 0.78), (4.88, 0.66), (4.98, 0.42), (4.82, 0.28), (4.5, 0.3), (4.3, 0.18)]
    c.spline(brain, closed=True, fill="#EFE3DC", color="ink", width=1.1, layer=BACK)
    heart = [(4.5, -0.02), (4.3, 0.06), (4.06, -0.02), (4.02, -0.2), (4.2, -0.42), (4.55, -0.62), (4.82, -0.4), (4.92, -0.15), (4.8, 0.03), (4.62, 0.05)]
    c.spline(heart, closed=True, fill=tint("accent", 0.75), color="ink", width=1.1, layer=BACK)
    c.text((4.48, 0.52), "brain")
    c.text((4.48, -0.22), "heart")
    c.path([(2.5, 0.2), (3.4, 0.2), (3.95, 0.42)], width=1.8, arrow="->", color="accent")
    c.path([(3.1, 0.2), (3.4, 0.2), (3.95, -0.12)], width=1.8, arrow="->", color="accent")
    c.text((3.12, 0.36), "blood")
    c.path([(2.02, 0.42), (2.2, 0.8), (2.5, 0.8)], width=0.9, arrow="->", layer=FRONT)
    c.text((2.56, 0.8), "acetone, in the breath", pos="right")
    # the scale
    x0, k = 2.25, 1.22

    def X(v):
        return x0 + k * (math.log10(v) + 1)

    y0 = -2.32
    for v, big in ((0.1, 1), (1, 1), (10, 1), (0.2, 0), (0.5, 0), (2, 0), (5, 0), (20, 0)):
        c.segment((X(v), y0), (X(v), y0 + (1.35 if big else 0.05)), color="#C9CDD3" if big else "ink", width=0.7, layer=1)
        if big:
            c.text((X(v), y0 - 0.11), str(v))
    c.segment((X(0.1), y0), (X(30), y0), width=1.0)
    for i, (say, a, b, hot) in enumerate(RANGES):
        y = -1.11 - 0.32 * i
        c.rounded_rect(X(a), y - 0.075, X(b), y + 0.075, 0.03, fill="accent" if hot else "muted", color=None, layer=3)
        lines(c, (2.14, y), say, pos="left", align="right")
    c.text((2.65, y0 - 0.33), "ketone bodies in the blood, thousandths of a mole in a litre")
