"""F9, Chapter 2, fig:f9-02-arm-bands. The arm with no band, with a tight band and with a middle band, as schemes."""

from _f9_02 import CODE, rect, w, words  # noqa: F401
from bhb.figlib import figure

XA, XV = 2.95, 4.05
TOP, BOT, B0, B1 = 8.3, 1.1, 5.0, 5.5


@figure("f9-02-arm-bands", size=(w(1), 2.9), panels=3, cols=3, aspect="equal",
        alt="Three panels, each with an arm as an upright bar, the shoulder at the top and the hand at the bottom, "
            "with a red artery and a dark vein. Panel a, no band: an arrow goes down in the artery and up in the vein."
            " Panel b, tight band: both stop at the band, and the artery is thick above it. Panel c, middle band: the "
            "artery passes the band, and the vein stops there and is thick below it.")
def bands(a, b, c):
    for p in (a, b, c):
        p.view(0, 7.0, 0, 9.4)
        p.rounded_rect(2.2, 0.8, 4.8, 8.6, 0.5, color="ink", fill="white", width=1.1)
        words(p, 3.5, 9.05, ["shoulder"])
        words(p, 3.5, 0.32, ["hand"])
    a.arrow((XA, TOP), (XA, BOT), color="accent", width=2.0)
    a.arrow((XV, BOT), (XV, TOP), color="ink", width=2.0)
    a.text((2.05, 3.0), "\\strut artery", pos="left", size="footnotesize", color="accent")
    a.text((4.95, 3.0), "\\strut vein", pos="right", size="footnotesize", color="ink")
    a.caption = "no band"
    b.segment((XA, TOP), (XA, B1), color="accent", width=5.0)
    b.segment((XA, B0), (XA, BOT), color="accent", width=1.0)
    b.segment((XV, TOP), (XV, B1), color="ink", width=1.6)
    b.segment((XV, B0), (XV, BOT), color="ink", width=1.6)
    rect(b, 1.95, B0, 5.05, B1, fill="muted")
    b.caption = "tight band"
    c.segment((XV, TOP), (XV, B1), color="ink", width=1.0)
    c.segment((XV, BOT), (XV, B0), color="ink", width=5.0)
    rect(c, 1.95, B0, 5.05, B1, fill="light")
    c.arrow((XA, TOP), (XA, BOT), color="accent", width=2.0)
    c.caption = "middle band"
