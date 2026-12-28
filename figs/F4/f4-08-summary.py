"""F4, Chapter 8, fig:summary. One plate that holds the chapter: spread of singles against spread of means, the

standard error as that smaller spread, and the confidence interval drawn from it.
"""

from _f4_08 import CODE, SD, SE, bell, interval, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A single picture in three bands. The top band shows a wide curve of single units labelled standard deviation,"
       " the spread of the data, with a note it does not shrink with sample size. The middle band shows a narrow curve"
       " of means labelled standard error equals s over root n, with a note it shrinks as the sample grows. The bottom"
       " band shows a mean with a bracket either side labelled confidence interval, mean plus or minus about two"
       " standard errors, above a small stack of brackets around a true-mean line with the note 95 in 100 catch the"
       " mean. A banner across the foot reads name every error bar.")

W, H = w(1.0), 3.55
UNIT, X0 = 0.4, 1.4          # inches for a centimetre of leaf, and the place of the mean; one scale for all bands


@figure("f4-08-summary", size=(W, H), alt=ALT)
def summary(c):
    c.view(0, W, 0, H)
    c.segment((X0, 0.42), (X0, H - 0.05), color="mutedtext", width=0.8, dash="dashed")

    # the spread of the data and the spread of the mean, on one scale of leaf length
    y1, y2, y3 = 2.85, 1.9, 1.5
    for y in (y1, y2):
        c.segment((0.05, y), (2.75, y), color="mutedtext", width=0.9)
    c.curve(bell(X0, amp=0.5, sigma=UNIT * SD, base=y1, x0=0.05, x1=2.75, n=120), color="ink", width=1.4)
    c.curve(bell(X0, amp=0.7, sigma=UNIT * SE, base=y2, x0=X0 - 0.45, x1=X0 + 0.45, n=160), color="accent", width=1.4)

    # the interval, two standard errors to each side
    interval(c, X0, y3, UNIT * 2 * SE, cap=0.06, color="ink", width=1.4, r=2.2)

    # twenty intervals round the true mean, one of which misses it: 95 in 100
    offsets = [-0.4, 0.9, -1.2, 0.3, 1.5, -0.7, 0.1, -1.6, 0.6, 1.1, -0.2, -0.9, 2.6, 0.5, -0.5, 1.3, -1.0, 0.2, 0.8, -0.3]
    assert sum(abs(d) > 2 for d in offsets) == 1
    for i, d in enumerate(offsets):
        x = X0 + UNIT * SE * d
        interval(c, x, 1.19 - 0.038 * i, UNIT * 2 * SE, cap=0.0, color="accent" if abs(d) > 2 else "ink", width=1.0,
                 r=0)

    x = 2.95
    for y, lines, col in ((3.27, ["standard deviation $s$:", "the spread of the data,", "does not shrink with sample size"], "ink"),
                          (2.4, [r"standard error $\mathrm{SE} = s/\sqrt{n}$:", "the spread of the mean,", "shrinks as the sample grows"],
                           "accent"),
                          (1.59, ["confidence interval:", r"mean $\pm$ about two standard errors"], "ink"),
                          (0.83, ["95 in 100 catch the mean"], "ink")):
        for j, line in enumerate(lines):
            c.text((x, y - 0.18 * j), line, pos="right", size="footnotesize", color="mutedtext" if j else col, gap=0)
    c.rounded_rect(0.05, 0.02, W - 0.05, 0.28, 0.05, color="muted", width=0.9, fill=tint("ink", 0.94))
    c.text((W / 2, 0.15), "name every error bar", size="footnotesize")
