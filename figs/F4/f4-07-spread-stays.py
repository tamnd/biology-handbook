"""F4, Chapter 7, fig:spread-stays. Three samples of the same birds, of ten, a hundred and a thousand, keep about

the same width while the mark for the mean settles onto the true value. More data steadies the mean, not the spread.
"""

from _f4_07 import CODE, axis, bars, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("Three histograms stacked, for samples of ten, a hundred and a thousand birds. All three have about the same"
       " width from left to right, showing the same spread of wing length, and this is labelled the spread stays"
       " the same. The bars grow smoother and more even from the top histogram to the bottom one as the sample"
       " grows. A single vertical line of the true mean runs down through all three, and a small marker for each"
       " sample mean sits closer to that line as the sample grows, labelled the mean settles on the truth.")

# birds in each bar of half a standard deviation, for three samples drawn from one normal population (seed 20204)
ROWS = [
    ("ten", [0, 0, 1, 2, 1, 3, 1, 0, 1, 1, 0, 0, 0]),
    ("a hundred", [0, 2, 2, 3, 13, 15, 21, 17, 15, 6, 2, 2, 2]),
    ("a thousand", [2, 6, 33, 70, 121, 178, 186, 181, 114, 66, 28, 13, 2]),
]

W, H = w(0.85), 3.15
N = 13
X0, BINW = 0.82, 0.185
TRUE_X = X0 + (N / 2) * BINW
TALL = 2.5             # inches of height for a share of 1, one scale for the three samples


@figure("f4-07-spread-stays", size=(W, H), alt=ALT)
def spread_stays(c):
    c.view(0, W, 0, H)
    right = X0 + N * BINW
    bases = (2.08, 1.16, 0.24)
    for yb, (label, counts) in zip(bases, ROWS):
        n = sum(counts)
        bars(c, X0, yb, [TALL * k / n for k in counts], BINW, color="ink", fill=tint("ink", 0.88))
        axis(c, X0 - 0.05, right + 0.05, yb)
        c.text((X0 - 0.12, yb + 0.12), label, pos="left", size="footnotesize")
        mean = sum((k + 0.5) * m for k, m in enumerate(counts)) / n
        c.point((X0 + mean * BINW, yb - 0.1), color="accent", r=2.6)
    c.segment((TRUE_X, bases[-1] - 0.2), (TRUE_X, H - 0.24), color="ink", width=1.0, dash="dashed")
    c.text((TRUE_X, H - 0.13), "true mean", size="footnotesize")
    x = right + 0.14
    c.text((x, 2.42), "the spread", pos="right", size="footnotesize")
    c.text((x, 2.25), "stays the same", pos="right", size="footnotesize")
    c.text((x, 0.31), "the mean settles", pos="right", size="footnotesize", color="accent")
    c.text((x, 0.14), "on the truth", pos="right", size="footnotesize", color="accent")
