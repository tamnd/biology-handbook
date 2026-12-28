"""F1, Chapter 2, fig:ruler. A seed on a millimetre ruler, read as 7.45 mm: two digits read, one estimated.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-ruler", size=(w(0.9), 2.3), aspect="equal",
        alt="A ruler marked in millimetres with a seed lying along it. The left end of the seed is at zero. The"
            " right end falls between the 7 and 8 millimetre marks, a little under halfway. A dashed line marks"
            " the end of the seed with the reading, seven point four five millimetres. A note beside it says"
            " that the 7 and the 4 are read, and that the last 5 is estimated.")
def ruler(c):
    # the ruler body
    c.rounded_rect(0, 0, 12, 0.8, r=0.06, color="ink", fill="white")
    for i in range(0, 13):
        major = (i % 5 == 0)
        c.segment((i, 0.8), (i, 0.8 - (0.32 if major else 0.2)), color="ink", width=0.5)
        if major:
            c.text((i, 0.0), str(i), pos="below", size="footnotesize", color="muted")
    c.text((11.9, 0.4), "mm", pos="left", size="footnotesize", color="muted")
    # the seed
    c.spline([(0.0, 1.4), (0.35, 1.62), (2.0, 1.85), (5.0, 1.85), (7.0, 1.6), (7.45, 1.4), (7.0, 1.2), (5.0, 0.95),
              (2.0, 0.95), (0.35, 1.18)],
             color="muted", closed=True, fill="light")
    # the reading
    c.segment((7.45, 0.8), (7.45, 2.1), color="accent", width=0.7, dash="dashed")
    c.point((7.45, 0.8), color="accent", r=2.2)
    c.text((7.45, 2.15), "$7.45$ mm", pos="above", size="small", color="accent")
    c.text((9.8, 2.0), "7, 4: read", pos="right", size="footnotesize", color="muted")
    c.text((9.8, 1.6), "5: estimated", pos="right", size="footnotesize", color="muted")
