"""F1, Chapter 8, fig:root-t. The mean square displacement is a straight line in time; the typical distance, its
square root, bends over. So reaching twice the distance takes four times the time.
"""

import numpy as np

from _f1_08 import CODE, KEY, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph


@figure("f1-08-root-t", size=(w(0.8), 3.4), panels=2, cols=1, share=False, aspect="auto",
        alt="Two panels that share a horizontal axis of time. The upper panel plots the mean square displacement"
            " against time as a straight line rising from the origin, with its slope marked 2D. The lower panel plots"
            " the typical distance, the square root of the mean square, against the same time; it rises fast at first"
            " and then bends over and flattens, so that reaching twice the distance takes four times the time. A note"
            " reads: the mean square is straight, the distance bends.")
def root_t(a, b):
    assert abs(np.sqrt(2 * 4) / np.sqrt(2 * 1) - 2) < 1e-9       # four times the time, twice the distance

    fa = ph.Frame(a, (0, 4), (0, 8), box=(0, 0, 10, 3))
    fa.axes(x="t", y=r"\langle x^2\rangle", xticks=[0, 1, 2, 3, 4], xticklabels=["0", "", "", "", ""],
            yticks=[0], yticklabels=["0"], grid=False, over=(0.3, 0.6))
    fa.curve(lambda t: 2 * t, 0, 4, color=KEY, width=1.4, label="2Dt", at=0.7, pos="above left")
    a.label(fa(2, 4), r"\text{slope } 2D", pos="below right", size="footnotesize", color=KEY)

    fb = ph.Frame(b, (0, 4), (0, 3), box=(0, 0, 10, 3))
    fb.axes(x="t", y=r"\sqrt{\langle x^2\rangle}", xticks=[0, 1, 2, 3, 4], xticklabels=["0", "", "", "", ""],
            yticks=[0], yticklabels=["0"], grid=False, over=(0.3, 0.6))
    fb.curve(lambda t: np.sqrt(2 * t), 0, 4, color=KEY, width=1.4, label=r"\sqrt{2Dt}", at=0.82, pos="above left")
    b.label(fb(2, np.sqrt(4)), "the distance bends", pos="below right", size="footnotesize", math=False)
