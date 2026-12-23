"""F3, Chapter 7, fig:intermediate-energy. Energy along a one-step and a two-step mechanism."""

from _f3_07 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two energy graphs side by side, each with the reaction progress on the horizontal axis and energy on the"
       " vertical axis. On the left, a one-step mechanism: a single smooth hill from the starting materials up to one"
       " peak and down to the products, the peak marked the barrier. On the right, a two-step mechanism: the curve"
       " rises to a first peak, falls into a dip, then rises to a second peak and falls to the products. The dip is"
       " marked the reactive intermediate, above the start and the product but below both peaks. The first peak is"
       " drawn higher than the second. A note reads the intermediate rests in the dip; it does not last because the"
       " peaks on each side are easy to cross.")


def axis(c, x0, x1, y0, y1):
    c.path([(x0, y0), (x1 + 0.2, y0)], color="ink", width=0.9, arrow="->")
    c.path([(x0, y0), (x0, y1 + 0.2)], color="ink", width=0.9, arrow="->")
    c.text(((x0 + x1) / 2, y0 - 0.32), "progress", pos="center", size="footnotesize", color="mutedtext")
    c.text((x0 - 0.1, y1 + 0.1), "energy", pos="right", size="footnotesize", color="mutedtext")


@figure("f3-07-intermediate-energy", size=(w(0.95), 2.9), aspect="auto", alt=ALT)
def intermediate_energy(c):
    # left: one-step, single hill
    axis(c, 0.7, 4.6, 0.8, 3.0)
    c.spline([(1.0, 1.1), (2.0, 2.7), (3.2, 2.7), (4.3, 1.2)], color="accent", width=1.3)
    c.text((2.6, 2.95), "one step", pos="center", size="footnotesize", color="ink")
    c.text((2.55, 2.45), "the barrier", pos="center", size="footnotesize", color="mutedtext")
    c.text((1.0, 0.95), "start", pos="left", size="footnotesize", color="mutedtext")
    c.text((4.3, 1.0), "product", pos="center", size="footnotesize", color="mutedtext")

    # right: two-step, two peaks and a dip
    axis(c, 6.4, 11.4, 0.8, 3.0)
    c.spline([(6.7, 1.1), (7.5, 2.85), (8.4, 1.95), (9.0, 1.95), (9.9, 2.4), (11.1, 1.2)],
             color="accent", width=1.3)
    c.text((8.9, 2.95), "two steps", pos="center", size="footnotesize", color="ink")
    c.point((8.7, 1.95), color="ink", r=1.8)
    c.text((8.7, 1.6), "reactive intermediate", pos="center", size="footnotesize", color="mutedtext")
    c.text((6.7, 0.95), "start", pos="left", size="footnotesize", color="mutedtext")
    c.text((11.0, 1.0), "product", pos="center", size="footnotesize", color="mutedtext")
