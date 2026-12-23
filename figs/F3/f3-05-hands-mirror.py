"""F3, Chapter 5, fig:hands-mirror. A left hand and a right hand are mirror images, and no turn in the plane of the
page lays one on the other. This is what it means for an object to be chiral."""

import math

from _f3_05 import w  # noqa: F401
from bhb.figlib import figure


def capsule(c, p, q, r, fill="light", color="ink", width=1.0):
    """A stadium (a rectangle with two round ends) from p to q, half-width r, as one filled polygon."""
    px, py = p
    qx, qy = q
    dx, dy = qx - px, qy - py
    length = math.hypot(dx, dy)
    tx, ty = dx / length, dy / length
    nx, ny = -ty, tx
    pts = []
    for a in range(0, 181, 20):          # round end at q
        t = math.radians(a)
        pts.append((qx + r * (math.cos(t) * nx + math.sin(t) * tx),
                    qy + r * (math.cos(t) * ny + math.sin(t) * ty)))
    for a in range(180, 361, 20):        # round end at p
        t = math.radians(a)
        pts.append((px + r * (math.cos(t) * nx + math.sin(t) * tx),
                    py + r * (math.cos(t) * ny + math.sin(t) * ty)))
    c.polygon(pts, fill=fill, color=color, width=width)


FINGERS = [(-0.42, 1.95), (-0.14, 2.2), (0.14, 2.05), (0.42, 1.7)]   # (x offset, tip height)


def hand(c, ox, flip):
    # the palm
    capsule(c, (ox, 0.0), (ox, 0.95), 0.52)
    # the four fingers
    for dx, top in FINGERS:
        capsule(c, (ox + flip * dx, 0.95), (ox + flip * dx, top), 0.14)
    # the thumb, out to the side and down
    capsule(c, (ox + flip * 0.42, 0.35), (ox + flip * 1.05, 0.85), 0.16)


@figure("f3-05-hands-mirror", size=(w(0.85), 2.6),
        alt="A left hand and a right hand drawn as rounded shapes, one on each side of a vertical dashed line marked"
            " mirror. Each hand has a palm, four fingers and a thumb. The right hand is the mirror image of the left:"
            " the thumbs point toward each other. A note says no turn in the page lays one hand on the other.")
def hands_mirror(c):
    hand(c, -1.5, +1)
    hand(c, +1.5, -1)
    c.segment((0, -0.3), (0, 2.5), color="muted", width=1.0, dash="dashed")
    c.text((0, 2.7), "mirror", pos="above")
    c.text((-1.5, -0.55), "left hand", pos="below")
    c.text((1.5, -0.55), "right hand", pos="below")
    c.text((0, -1.1), "no turn in the page lays one on the other", pos="below")
