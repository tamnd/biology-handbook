"""F3, Chapter 4, fig:packing-melt. Why the bend matters. Straight saturated chains, left, pack close and touch all
along their length, so they grip hard and melt high. Kinked cis chains, right, cannot pack, so they touch little,
grip weakly, and are liquid at room temperature."""

from _f3_04 import w  # noqa: F401
from bhb.figlib import figure

AMP = 0.11       # the width of a chain's zigzag
DY = 0.34        # the rise of one zigzag step


def chain(c, x0, y0, n, kink_at=None, shift=0.0):
    """A zigzag chain of n steps rising from (x0, y0). If kink_at is set, the chain above that step shifts across by
    `shift`, a cis kink."""
    pts = []
    sx = 0.0
    for k in range(n + 1):
        if kink_at is not None and k == kink_at:
            sx = shift
        pts.append((x0 + sx + (AMP if k % 2 else -AMP), y0 + k * DY))
    c.polyline(pts, color="membrane", width=1.3)
    return pts


@figure("f3-04-packing-melt", size=(w(1), 2.8),
        alt="Two panels. On the left, labelled saturated, packs tight, solid, several straight zigzag chains stand"
            " parallel and close together, like matches in a box, with many short marks between them for the points"
            " where they touch. On the right, labelled one cis double bond, packs loose, liquid, several chains each"
            " with one kink cannot line up, so they lean apart with gaps between them and few marks between them. A"
            " note reads more contact means a stronger grip and a higher melting point.")
def packing_melt(c):
    # --- left: straight chains, packed close
    n = 9
    xs = [-4.0, -3.4, -2.8, -2.2]
    for x in xs:
        chain(c, x, -1.6, n)
    # contact marks between neighbours
    for i in range(len(xs) - 1):
        xm = (xs[i] + xs[i + 1]) / 2
        for k in range(1, n):
            c.segment((xm - 0.12, -1.6 + k * DY), (xm + 0.12, -1.6 + k * DY), color="muted", width=0.6)
    c.text((-3.1, -2.3), "straight: packs tight, solid", pos="center", size="footnotesize")

    # --- right: kinked chains, cannot pack
    xr = [1.9, 2.8, 3.7]
    tilt = [0.0, 0.0, 0.0]
    for j, x in enumerate(xr):
        chain(c, x + tilt[j], -1.6, n, kink_at=5, shift=0.55)
    c.text((2.8, -2.3), "kinked: packs loose, liquid", pos="center", size="footnotesize")

    c.text((0.0, 2.1), "more contact, stronger grip, higher melting point", pos="center", size="footnotesize",
           color="mutedtext")
