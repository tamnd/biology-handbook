"""F9, Chapter 3, fig:f9-03-fly-eye-lights. One surface in four lights, after the words of Hooke's preface. Not to scale."""

import math

from _f9_03 import CODE, rect, w  # noqa: F401
from bhb.figlib import figure, tint

STEP, R = 1.1, 0.42
SPOTS = [(0.2 + STEP * (i + 0.5), 0.2 + STEP * (j + 0.5)) for j in range(4) for i in range(4)]


def patch(p, ground):
    p.view(0, 4.8, 0, 4.8)
    rect(p, 0.2, 0.2, 4.6, 4.6, fill=ground, color="ink", width=1.2)


@figure("f9-03-fly-eye-lights", size=(w(1), 1.6), panels=4, cols=4, aspect="equal",
        alt="Four square patches with the same grid of facets. Panel a: dark round holes. Panel b: bright discs "
            "with a small shine, like the heads of nails. Panel c: pyramids with four faces in different greys. "
            "Panel d: circles with a point in the middle and a shadow on one side.")
def lights(a, b, c, d):
    patch(a, tint("ink", 0.85))
    patch(b, tint("ink", 0.45))
    patch(c, tint("ink", 0.85))
    patch(d, tint("ink", 0.85))
    for x, y in SPOTS:
        a.circle((x, y), R, color="ink", width=0.8, fill=tint("ink", 0.12))
        b.circle((x + 0.05, y - 0.06), R, color="ink", width=0.4, fill=tint("ink", 0.15))
        b.circle((x, y), R, color="ink", width=0.8, fill=tint("ink", 0.93))
        b.arc((x, y), 0.26, 105, 165, color="muted", width=1.6)
        q = [(x - R, y - R), (x + R, y - R), (x + R, y + R), (x - R, y + R)]
        for k, shade in enumerate((0.45, 0.2, 0.7, 0.97)):
            c.polygon([q[k], q[(k + 1) % 4], (x, y)], fill=tint("ink", shade), color="ink", width=0.5)
        d.circle((x, y), R, color="ink", width=0.8, fill="white")
        half = [(x + R * math.cos(math.radians(t)), y + R * math.sin(math.radians(t))) for t in range(-115, 36, 10)]
        d.polygon([(x, y)] + half, fill=tint("ink", 0.35), color=tint("ink", 0.35), width=0.2)
        d.circle((x, y), R, color="ink", width=0.8)
        d.circle((x, y), 0.05, color="ink", width=0.4, fill="ink")
    a.caption, b.caption, c.caption, d.caption = "holes", "nails", "pyramids", "cones"
