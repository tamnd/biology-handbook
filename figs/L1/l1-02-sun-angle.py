"""L1, Chapter 2, fig:l1-02-sun-angle. Two equal beams of sunlight on a round Earth, and the same two beams on flat ground.
The Earth is seen from the side at an equinox. A beam that comes in at 30 degrees above the horizon covers twice the
ground of a beam from straight above, because sin 30 = 1/2."""

import math

from _l1_02 import AIR, CODE, SOIL, polar, rect, w  # noqa: F401
from bhb.figlib import figure, tint

BEAM = tint("accent", 0.70)


@figure("l1-02-sun-angle", size=(w(1), 2.55), panels=2, aspect="equal", share=True, ratios=(3.1, 2.4),
        alt="Panel a: a round Earth. Two beams of the same width come from the sun on the left. One meets the"
            " equator and lights a short piece of ground, the other meets 60 degrees north and lights a piece"
            " twice as long. Panel b: a beam from straight above lights 1 metre of flat ground; a beam that comes"
            " in at 30 degrees lights 2 metres.")
def sun_angle(a, b):
    r, half = 1.0, 0.11
    x, y = 2.05, 1.18
    a.view(0, 3.1, 0, 2.36)
    a.circle((x, y), r, fill=AIR, color="ink", width=1.0)
    a.segment((x, y - r - 0.13), (x, y + r + 0.13), color="muted", width=0.8)
    a.path([(x - r, y), (x + r, y)], color="muted", width=0.8, dash="dashed")
    s60 = r * math.sin(math.radians(60))
    a.path([(x - r / 2, y + s60), (x + r / 2, y + s60)], color="muted", width=0.8, dash="dashed")
    for mid in (0.0, s60):
        lo, hi = mid - half, mid + half
        edge = [(x - math.sqrt(r * r - q * q), y + q) for q in [lo + (hi - lo) * k / 20 for k in range(21)]]
        a.polygon([(0.08, y + lo)] + edge + [(0.08, y + hi)], fill=BEAM, color=None)
        a.path(edge, color="accent", width=3.0)
        a.path([(0.08, y + mid), (0.62, y + mid)], color="accent", width=1.2, arrow="->")
    a.text((x + 0.06, y), "equator", pos="below right", gap=4)
    a.text((x - 0.05, y + s60 - 0.02), "60° N", pos="below", gap=4, halo=True)
    a.text((0.10, y + 0.45), "sunlight", pos="right", gap=0)
    a.caption = "two equal beams"
    b.view(0, 2.4, 0, 2.36)
    # flat ground: 1 m is 0.5 in
    m = 0.5
    for top, sin, x0, wide, name in ((1.42, 1.0, 1.10, 1, "1 m"), (0.24, 0.5, 1.00, 2, "2 m")):
        rect(b, 0.05, top - 0.13, 2.35, top, fill=SOIL, color=None)
        b.segment((0.05, top), (2.35, top), color="ink", width=0.9)
        ang = math.degrees(math.asin(sin))
        dx, dy = -0.92 * math.cos(math.radians(ang)), 0.92 * math.sin(math.radians(ang)) if sin < 1 else 0.78
        b.polygon([(x0, top), (x0 + wide * m, top), (x0 + wide * m + dx, top + dy), (x0 + dx, top + dy)], fill=BEAM,
                  color=None)
        b.segment((x0, top), (x0 + wide * m, top), color="accent", width=3.0)
        mx = x0 + wide * m / 2
        b.path([(mx + 0.95 * dx, top + 0.95 * dy), (mx + 0.35 * dx, top + 0.35 * dy)], color="accent", width=1.2, arrow="->")
        b.text((mx, top - 0.13), name, pos="below", gap=1)
    b.text((1.66, 1.75), "90°", pos="right", gap=2)
    b.path([(0.42, 0.24)] + [polar(1.0, 0.24, 0.55, 180 - t) for t in range(0, 31, 5)], color="ink", width=0.7)
    b.text((0.42, 0.40), "30°", pos="left", gap=2)
    b.caption = "the lit ground"
