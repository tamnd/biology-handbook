"""F4, Chapter 12, fig:chi-square-idea. The chi-square sum for the drug trial, cell by cell. Four terms, 1.5, 4.5,
1.5 and 4.5, add to 12, which sits far out in the tail of the chi-square curve for one degree of freedom.
"""

from _f4_12 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A diagram of the chi-square sum for the drug trial. Four small blocks sit in a row, one per table cell. Each"
       " block shows the observed count above the expected count, the gap between them as a short bar, and the term"
       " it contributes. The blocks read: forty-five against thirty-seven point five gives one point five, five"
       " against twelve point five gives four point five, thirty against thirty-seven point five gives one point"
       " five, twenty against twelve point five gives four point five. A plus sign sits between the blocks and an"
       " equals sign at the end, where the four terms add to twelve. Below, a small chi-square curve for one degree"
       " of freedom is shaded beyond the value twelve, far out in the tail, with the shaded area labelled p below"
       " zero point zero zero one.")

BLOCKS = [(1.3, "45", "37.5", "1.5"), (3.3, "5", "12.5", "4.5"),
          (5.3, "30", "37.5", "1.5"), (7.3, "20", "12.5", "4.5")]

CURVE = [(1.2, 1.55), (1.8, 1.15), (2.6, 0.82), (3.6, 0.58), (4.8, 0.44),
         (6.0, 0.36), (7.2, 0.31), (8.6, 0.28)]
YB = 0.2                 # baseline of the curve


@figure("f4-12-chi-square-idea", size=(w(0.9), 3.3), aspect="auto", alt=ALT)
def chi_square_idea(c):
    for i, (x, obs, exp, term) in enumerate(BLOCKS):
        c.rounded_rect(x - 0.55, 2.3, x + 0.55, 3.5, 0.04, color="ink", width=0.9, fill=tint("ink", 0.95))
        c.text((x, 3.2), obs, pos="center", size="footnotesize")
        c.segment((x, 2.95), (x, 2.75), color="accent", width=1.1)
        c.text((x, 2.55), exp, pos="center", size="footnotesize", color="mutedtext")
        c.text((x, 1.95), term, pos="center", size="footnotesize")
        if i < len(BLOCKS) - 1:
            c.text(((x + BLOCKS[i + 1][0]) / 2, 1.95), "+", pos="center", size="footnotesize")
    c.text((8.3, 1.95), "= 12", pos="center", size="footnotesize")

    c.text((4.3, 3.8), "each cell: observed over expected", pos="center", size="scriptsize", color="mutedtext")

    # the chi-square curve for one degree of freedom, with its tail shaded past the value 12
    c.segment((1.0, YB), (8.8, YB), color="mutedtext", width=0.9)
    c.spline(CURVE, color="ink", width=1.1)
    c.polygon([(7.2, YB), (7.2, 0.31), (7.6, 0.30), (8.0, 0.29), (8.6, 0.28), (8.6, YB)],
              color="accent", width=0.0, fill=tint("accent", 0.6))
    c.text((7.2, YB - 0.02), "12", pos="below", size="scriptsize")
    c.text((8.0, 0.55), "p below 0.001", pos="center", size="scriptsize", color="mutedtext")
    c.caption = "four terms add to 12, far out in the tail"
