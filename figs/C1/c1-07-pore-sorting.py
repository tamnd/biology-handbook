"""C1, Chapter 7, fig:pore-sorting (02-the-envelope-and-its-gates.md). What a nuclear pore lets through. A small ball
slips straight through; a medium ball of about 40 kDa passes more slowly; a large ball with no tag is turned back; the
same large ball with a small address tag is walked through by a carrier protein. Free passage falls off above about 40
to 60 kDa (mmegias). A schematic of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import CARRIER, SKIN

CODE = "C1"


def pore(c):
    """One pore in the double envelope: cytoplasm above, nucleus below, a filled channel between."""
    for y in (0.35, -0.35):
        c.segment((-2.0, y), (-0.55, y), color=SKIN, width=2.6)
        c.segment((0.55, y), (2.0, y), color=SKIN, width=2.6)
    for sx in (-0.55, 0.55):
        c.segment((sx, 0.45), (sx, -0.45), color=SKIN, width=2.2)
    for t in np.linspace(-0.35, 0.35, 4):      # the sieve in the channel
        c.segment((t, -0.35), (t + 0.2, 0.35), color="muted", width=0.5)


@figure("c1-07-pore-sorting", size=(3.95, 2.2), panels=4,
        alt="Four travellers at a nuclear pore. A small ball slips straight through. A medium ball of about 40 "
            "kilodaltons passes more slowly. A large ball with no tag is turned back by the filled channel. The same "
            "large ball carrying a small address tag is walked through by a carrier protein.")
def pore_sorting(a, b, d, e):
    # (a) a small ball (water or an ion) slips straight through.
    pore(a)
    a.arrow((0, 1.4), (0, -1.4), color="ink", width=1.0)
    a.circle((0, 1.1), 0.18, fill=tint("water", 0.4), color="water", width=0.9)
    a.text((0, 1.9), "slips through", pos="above", size="footnotesize")
    a.text((0, -1.9), "nucleus", pos="below", color="muted", size="footnotesize")

    # (b) a medium ball of about 40 kDa passes more slowly.
    pore(b)
    b.arrow((0, 1.4), (0, -1.4), color="ink", width=1.0, dash="dashed")
    b.circle((0, 1.25), 0.33, fill=tint("water", 0.6), color="water", width=0.9)
    b.text((0.5, 1.25), "40 kDa", pos="right", size="footnotesize")
    b.text((0, 1.9), "slower", pos="above", size="footnotesize")

    # (c) a large ball with no tag is turned back.
    pore(d)
    d.circle((0, 1.4), 0.45, fill=tint("muted", 0.4), color="muted", width=1.0)
    d.polyline([(0, 0.9), (0, 0.5), (0.7, 1.3)], color="ink", width=1.0, arrow="->")
    d.text((0, 1.95), "turned back", pos="above", size="footnotesize")

    # (d) the same large ball with a small address tag, walked through by a carrier.
    pore(e)
    e.arrow((0, 1.4), (0, -1.4), color="ink", width=1.0)
    e.circle((0, 1.1), 0.45, fill=tint("muted", 0.4), color="muted", width=1.0)
    e.rounded_rect(-0.62, 1.3, -0.22, 1.7, 0.06, fill=tint(CARRIER, 0.4), color=CARRIER, width=0.8)
    e.spline([(0.5, 1.45), (0.75, 1.1), (0.5, 0.75)], color=CARRIER, width=2.2)
    e.text((-0.95, 1.5), "address", pos="left", color=CARRIER, size="footnotesize")
    e.text((0, 1.95), "carried in", pos="above", size="footnotesize")
