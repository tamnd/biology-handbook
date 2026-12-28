"""L5, Chapter 14, fig:l5-14-paired-dots (04-dots-before-means.md). The kinds on hedge and fence of the eight pairs, made-up
numbers."""

from _l5_14 import CODE, FENCE, HEDGE, w, yaxis  # noqa: F401
from bhb.figlib import figure

W, H = w(0.8), 3.4
X0, XH, XF, Y0, UNIT = 0.45, 1.2, 3.0, 0.32, 0.27


@figure("l5-14-paired-dots", size=(W, H), aspect="equal",
        alt="Kinds in ten minutes, from 0 to 10, for hedge on the left and fence on the right. Eight lines join the two"
            " stretches of each pair. Seven lines fall from hedge to fence, from 8.5 to 3.5, 6.5 to 3, 6 to 3, 6 to 2, 5.5"
            " to 3, 3.5 to 2.5 and 1.5 to 1. One line, labelled pair 7, rises from 2.5 to 4.5.")
def paired_dots(c):
    c.view(0, W, 0, H)
    yaxis(c, X0, Y0, UNIT, (0, 2, 4, 6, 8, 10), "kinds in ten minutes")
    c.segment((X0, Y0), (W - 0.3, Y0), color="ink", width=0.9)
    for x, name in ((XH, "hedge"), (XF, "fence")):
        c.text((x, Y0 - 0.16), "\\strut " + name)
    for a, b in zip(HEDGE, FENCE):
        up = b > a
        p, q = (XH, Y0 + UNIT * a), (XF, Y0 + UNIT * b)
        c.segment(p, q, color="accent" if up else "ink", width=1.6 if up else 0.9)
        for s in (p, q):
            c.circle(s, 0.042, color=None, fill="accent" if up else "ink", n=20)
    c.text((XF + 0.12, Y0 + UNIT * 4.5), "\\strut pair 7", pos="right", color="accent")
