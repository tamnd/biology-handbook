"""F4, Chapter 7, fig:spread-stays. Three samples of the same birds, of ten, a hundred and a thousand, keep about

the same width while the mark for the mean settles onto the true value. More data steadies the mean, not the spread.
"""

from _f4_07 import CODE, axis, bars, mound, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("Three histograms stacked, for samples of ten, a hundred and a thousand birds. All three have about the same"
       " width from left to right, showing the same spread of wing length, and this is labelled the spread stays"
       " the same. The bars grow smoother and more even from the top histogram to the bottom one as the sample"
       " grows. A single vertical line of the true mean runs down through all three, and a small marker for each"
       " sample mean sits closer to that line as the sample grows, labelled the mean settles on the truth.")

X0, BINW = 1.0, 0.5
N = 13
TRUE_X = X0 + (N / 2) * BINW

ROWS = [
    (5.0, "ten", [0, 0.4, 0, 0.9, 0.5, 1.3, 0.7, 1.1, 0.4, 0.8, 0.3, 0, 0.2], -0.5),
    (2.9, "a hundred", mound(N, 1.3), 0.25),
    (0.8, "a thousand", mound(N, 1.3), 0.05),
]


@figure("f4-07-spread-stays", size=(w(0.85), 3.6), aspect="auto", alt=ALT)
def spread_stays(c):
    c.segment((TRUE_X, 0.6), (TRUE_X, 7.4), color="ink", width=1.0, dash="dashed")
    c.text((TRUE_X, 7.45), "true mean", pos="above", size="scriptsize")
    for yb, label, heights, moff in ROWS:
        bars(c, X0, yb, heights, BINW, color="ink", fill=tint("ink", 0.88))
        axis(c, X0 - 0.1, X0 + N * BINW + 0.1, yb)
        c.text((X0 - 0.3, yb + 0.9), label, pos="left", size="scriptsize", color="mutedtext")
        c.point((TRUE_X + moff, yb - 0.25), color="accent", r=2.4)
    c.text((X0 + N * BINW + 0.2, 6.0), "the spread", pos="right", size="scriptsize")
    c.text((X0 + N * BINW + 0.2, 5.6), "stays the same", pos="right", size="scriptsize")
    c.text((X0 + N * BINW + 0.2, 1.6), "the mean settles", pos="right", size="scriptsize", color="accent")
    c.text((X0 + N * BINW + 0.2, 1.2), "on the truth", pos="right", size="scriptsize", color="accent")
