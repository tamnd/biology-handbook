"""F4, Chapter 8, fig:opening-plate. Two kinds of spread over one scale. A wide, low curve for the spread of single

leaves, the standard deviation, which a larger sample does not shrink; and a narrow, tall curve for the spread of the
sample mean, the standard error, which shrinks as the sample grows.
"""

from _f4_08 import CODE, MEAN, SD, SE, bell, interval, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two bell-shaped curves drawn over the same horizontal scale of leaf length in centimetres, both centred on"
       " the same mark. The wide, low curve is labelled the spread of single leaves, and a note says this is the"
       " standard deviation and a larger sample does not shrink it. The narrow, tall curve is labelled the spread of"
       " the sample mean, and a note says this is the standard error and it shrinks as the sample grows. A bracket"
       " under the wide curve spans many centimetres, and a much shorter bracket under the narrow curve spans a small"
       " part of a centimetre. A caption reads one measures the leaves, the other measures how well you know their"
       " mean.")

W, H = w(1.0), 2.95
UNIT, X0 = 0.44, 2.62          # inches for a centimetre of leaf, and the place of the mean
BASE = 1.16


def xof(cm):
    return X0 + UNIT * (cm - MEAN)


@figure("f4-08-opening-plate", size=(W, H), alt=ALT)
def opening_plate(c):
    c.view(0, W, 0, H)
    c.segment((X0, 0.42), (X0, BASE + 1.62), color="mutedtext", width=0.8, dash="dashed")
    c.curve(bell(X0, amp=0.62, sigma=UNIT * SD, base=BASE, x0=xof(1.9), x1=xof(10.5), n=160), color="ink", width=1.4)
    c.curve(bell(X0, amp=1.55, sigma=UNIT * SE, base=BASE, x0=X0 - 0.45, x1=X0 + 0.45, n=160), color="accent",
            width=1.5)
    c.path([(xof(1.7), BASE), (xof(10.7), BASE)], color="mutedtext", width=1.0)
    for cm in (2, 4, 6, 8, 10):
        c.segment((xof(cm), BASE), (xof(cm), BASE - 0.05), color="mutedtext", width=1.0)
        c.text((xof(cm), BASE - 0.15), str(cm), size="footnotesize", color="mutedtext", halo=True)
    c.text((xof(10.7) + 0.06, BASE), r"cm", pos="right", size="footnotesize", color="mutedtext")

    # a bracket for one standard error and one for one standard deviation to each side of the mean
    for y, half, col in ((0.79, SE, "accent"), (0.52, SD, "ink")):
        interval(c, X0, y, UNIT * half, cap=0.05, color=col, width=1.3, r=0)
    c.text((X0 + UNIT * SD + 0.12, 0.79), r"$\pm 0.21\,\mathrm{cm}$", pos="right", size="footnotesize", color="accent")
    c.text((X0 + UNIT * SD + 0.12, 0.52), r"$\pm 1.3\,\mathrm{cm}$", pos="right", size="footnotesize")

    for j, line in enumerate(["the spread of single leaves", "is the standard deviation:", "a larger sample does",
                              "not shrink it"]):
        c.text((0.05, 2.66 - 0.17 * j), line, pos="right", size="footnotesize", gap=0,
               color="ink" if j < 2 else "mutedtext")
    c.segment((1.1, 2.03), (xof(4.6), BASE + 0.32), color="muted", width=0.7)
    for j, line in enumerate(["the spread of the sample mean", "is the standard error:", "it shrinks as",
                              "the sample grows"]):
        c.text((3.2, 2.66 - 0.17 * j), line, pos="right", size="footnotesize", gap=0,
               color="accent" if j < 2 else "mutedtext")
    c.segment((3.14, 2.49), (X0 + 0.08, 2.4), color="muted", width=0.7)
    c.text((W / 2, 0.13), "one measures the leaves, the other measures how well you know their mean", size="footnotesize")
