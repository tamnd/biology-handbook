"""F1, Chapter 1, fig:log-axis. A ruler marked in powers of ten. Equal steps along it are equal factors, not equal

amounts, so the gap from 1 to 10 is as wide as the gap from 100 to 1000. The midpoint between a low guess of 10 and a
high guess of 100 sits at their geometric mean, about 30, not at 55.
"""

from _f1_01 import CODE, ladder_x, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 1.0, 1000.0
X0, X1 = 6.0, 96.0
Y = 60.0
DECADES = [(1.0, "1"), (10.0, "10"), (100.0, "100"), (1000.0, "1000")]


@figure("f1-01-log-axis", size=(w(0.95), 1.7), aspect="auto",
        alt="A horizontal ruler marked with powers of ten: 1, 10, 100 and 1000, each the same distance apart, with"
            " fainter ticks for the numbers between. Equal steps are equal factors of ten. Below the ruler, a low"
            " guess of 10 and a high guess of 100 are marked, and their midpoint on the ruler is labelled as the"
            " geometric mean, about 30. An arithmetic mean of 55 is shown off to the side as the wrong middle, well"
            " to the right of 30.")
def log_axis(c):
    def X(v):
        return ladder_x(v, LO, HI, X0, X1)

    c.segment((X0 - 2, Y), (X1 + 2, Y), color="ink", width=1.2)
    # the minor ticks, the numbers between the powers of ten
    for d in (1.0, 10.0, 100.0):
        for k in range(2, 10):
            x = X(d * k)
            c.tick((x, Y), (0, 1), length=1.4)
    # the powers of ten, each with a long tick and a label above
    for v, name in DECADES:
        x = X(v)
        c.tick((x, Y), (0, 1), length=3.0)
        c.text((x, Y + 4), name, pos="above", size="footnotesize")
    c.text((X((1 * 1000) ** 0.5), Y + 13), "equal steps, equal factors of ten", pos="center",
           size="footnotesize", color="mutedtext")

    # the low and high guess and their geometric mean at the midpoint
    lo, hi = 10.0, 100.0
    gm = (lo * hi) ** 0.5
    for v, name in ((lo, "low, 10"), (hi, "high, 100")):
        c.point((X(v), Y), color="ink", r=1.8)
        c.text((X(v), Y - 6), name, pos="below", size="footnotesize")
    c.point((X(gm), Y), color="accent", r=2.2)
    c.segment((X(gm), Y), (X(gm), Y - 18), color="accent", width=1.0, dash="dashed")
    c.text((X(gm), Y - 20), "geometric mean, about 30", pos="below", size="footnotesize", color="accent")
