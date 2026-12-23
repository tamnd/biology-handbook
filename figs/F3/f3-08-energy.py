"""F3, Chapter 8, fig:energy. Energy along the one-step and the two-step paths."""

from _f3_08 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two energy graphs side by side, each with reaction progress on the horizontal axis and energy on the vertical"
       " axis. On the left, the one-step path: a single smooth hill from start up to one peak and down to product, the"
       " peak marked one transition state. On the right, the two-step path: the curve rises to a first high peak,"
       " falls into a dip, then rises to a second lower peak and falls to the product. The dip is marked carbocation,"
       " above the start and product but below both peaks. The first peak is drawn higher than the second and is"
       " marked the slow step. A note reads the one-step path climbs one hill; the two-step path climbs two, resting"
       " at the carbocation between them.")


def axes(c, x0, x1, y0, y1):
    c.arrow((x0, y0), (x0, y1 + 0.15), color="ink", width=0.8)
    c.arrow((x0, y0), (x1 + 0.15, y0), color="ink", width=0.8)
    c.text((x0 - 0.12, (y0 + y1) / 2), "energy", pos="center", size="scriptsize", color="mutedtext", math=False)
    c.text(((x0 + x1) / 2, y0 - 0.22), "reaction progress", pos="center", size="scriptsize", color="mutedtext",
           math=False)


@figure("f3-08-energy", size=(w(0.95), 2.75), aspect="auto", alt=ALT)
def energy(c):
    y0 = 0.95
    # left: one step
    axes(c, 0.85, 4.1, y0, 2.6)
    c.spline([(1.05, 1.2), (1.75, 1.6), (2.4, 2.5), (3.1, 1.5), (3.95, 1.3)], color="accent", width=1.1)
    c.text((2.4, 2.72), "one transition state", pos="center", size="scriptsize", color="accent")
    c.text((2.4, 0.6), "one step", pos="center", size="footnotesize", color="ink")

    # right: two steps
    axes(c, 5.2, 8.6, y0, 2.6)
    c.spline([(5.4, 1.2), (5.95, 1.7), (6.3, 2.5), (6.75, 1.75), (7.15, 1.7),
              (7.6, 2.2), (8.1, 1.45), (8.5, 1.3)], color="accent", width=1.1)
    c.text((6.3, 2.72), "the slow step", pos="center", size="scriptsize", color="ink")
    c.text((6.95, 1.5), "carbocation", pos="center", size="scriptsize", color="mutedtext")
    c.text((6.95, 0.6), "two steps", pos="center", size="footnotesize", color="ink")
