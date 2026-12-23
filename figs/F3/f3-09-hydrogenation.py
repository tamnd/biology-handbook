"""F3, Chapter 9, fig:hydrogenation. Adding hydrogen across double bonds hardens an oil."""

from _f3_09 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two chains compared. On the left, an oil chain with two carbon-to-carbon double bonds drawn as kinks, so the"
       " chain bends; it is labelled oil, kinked chains, liquid. A reaction arrow labelled hydrogenation, hydrogen"
       " adds, points to the right. On the right, the same chain with the double bonds turned into single bonds, so"
       " it is straight; it is labelled fat, straight chains, solid. A note reads adding hydrogen across the double"
       " bonds straightens the chains, so the oil becomes a solid fat.")


def chain(c, x0, y0, segs, color, kinked):
    """Draw a short zigzag chain of `segs` segments; put double bonds at the kinks if kinked."""
    pts = [(x0, y0)]
    up = True
    for i in range(segs):
        nx = x0 + 0.42 * (i + 1)
        ny = y0 + (0.28 if up else -0.28) * (1 if kinked else 0.0)
        pts.append((nx, ny))
        up = not up
    for i in range(len(pts) - 1):
        if kinked and i % 2 == 1:
            double_bond(c, pts[i], pts[i + 1], color=color, width=0.9)
        else:
            c.segment(pts[i], pts[i + 1], color=color, width=0.9)
    return pts


@figure("f3-09-hydrogenation", size=(w(1), 2.7), aspect="auto", alt=ALT)
def hydrogenation(c):
    # the oil, kinked
    chain(c, 0.7, 1.7, 6, "ink", kinked=True)
    c.text((2.0, 1.1), "oil, kinked chains, liquid", pos="center", size="footnotesize", color="ink")

    # the arrow
    c.arrow((4.0, 1.6), (5.4, 1.6), color="ink", width=1.0)
    c.text((4.7, 2.0), "hydrogenation", pos="center", size="footnotesize", color="ink")
    c.label((4.7, 1.75), r"\mathrm{+\,H_2}", pos="center", size="footnotesize", color="mutedtext")

    # the fat, straight
    chain(c, 5.9, 1.6, 6, "accent", kinked=False)
    c.text((7.1, 1.1), "fat, straight chains, solid", pos="center", size="footnotesize", color="accent")

    # note
    c.text((4.3, 0.45), "adding hydrogen across the double bonds straightens the chains,", pos="center",
           size="footnotesize", color="ink")
    c.text((4.3, 0.2), "so the oil becomes a solid fat", pos="center", size="footnotesize", color="mutedtext")
