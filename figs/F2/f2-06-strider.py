"""F2, Chapter 6, fig:strider. A water strider on a pond, each foot pressing a dimple into the tight surface without
breaking it (left), and a close view of one foot with the surface pushing back up (right)."""

from _f2_06 import CODE, WATER, w  # noqa: F401
from bhb.figlib import figure, tint


def dimple(c, x, y0, half=0.22, depth=0.18):
    c.spline([(x - half - 0.2, y0), (x - half, y0), (x, y0 - depth), (x + half, y0), (x + half + 0.2, y0)],
             color=WATER, width=1.0)


@figure("f2-06-strider", size=(w(0.95), 2.4), aspect="auto",
        alt="On the left, a water strider insect standing on the surface of a pond, its legs each pressing a small"
            " dimple into the water without breaking through, with its body held clear of the surface. On the right, a"
            " close view of one foot: the surface of the water bends down into a dimple under the foot, and small"
            " arrows show the tight surface pushing back up on the foot.")
def strider(c):
    # LEFT: the whole insect on the surface
    surf = 1.0
    c.segment((0.2, surf), (0.6, surf), color=WATER, width=1.0)
    c.segment((4.3, surf), (4.6, surf), color=WATER, width=1.0)
    body = (2.4, 1.9)
    c.circle(body, 0.16, fill=tint("ink", 0.5), color="ink", width=0.7)
    c.circle((body[0] + 0.3, body[1]), 0.1, fill=tint("ink", 0.5), color="ink", width=0.6)
    feet = [1.0, 1.7, 2.4, 3.1, 3.8]
    for fx in feet:
        c.segment(body, (fx, surf + 0.02), color="ink", width=0.7)
        dimple(c, fx, surf)
    c.text((2.4, surf - 0.5), "rests on the skin, not in the water",
           pos="below", size="footnotesize", color="mutedtext")

    # RIGHT: a close view of one foot
    x0 = 7.0
    c.segment((x0 - 1.3, 1.4), (x0 + 1.3, 1.4), color=WATER, width=1.2)
    c.spline([(x0 - 1.3, 1.4), (x0 - 0.5, 1.4), (x0, 0.8), (x0 + 0.5, 1.4), (x0 + 1.3, 1.4)],
             color=WATER, width=1.2)
    c.segment((x0, 2.3), (x0, 0.85), color="ink", width=0.8)
    c.text((x0, 2.35), "foot", pos="above", size="footnotesize", color="mutedtext")
    for dx in (-0.35, 0.0, 0.35):
        c.arrow((x0 + dx, 0.55), (x0 + dx, 1.15), color="accent", width=0.9)
    c.text((x0, 0.2), "surface pushes back", pos="below", size="footnotesize", color="accent")
