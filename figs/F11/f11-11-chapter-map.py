"""F11, Chapter 11, fig:chapter-map. The place of the chapter in the volume and its six stops."""

from _f11_11 import CODE, box, camera, cup, field_lamp, mid, tint, w  # noqa: F401
from bhb.figlib import figure

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("the last", "death"), ("a risk", "and its owner"), ("take danger", "away"), ("four", "rooms"),
         ("almost an", "accident"), ("who", "checks")]
STEP = 0.885


@figure("f11-11-chapter-map", size=(w(1), 2.75), aspect="equal",
        alt="A bar of the five parts of the volume, thinking, people, other living things, safety and misuse, acting, "
            "with the fourth filled. Below, six stops on a path with small drawings: a camera, a lamp beside water, a "
            "staircase, four boxes one inside the other, a cup at the edge of a table, an eye. Two brackets read: how "
            "to work, under stops two to four, and how to stay honest, under stops five and six.")
def chapter_map(c):
    x = 0.015
    for k, (name, width) in enumerate(PARTS):
        box(c, x, 2.55, x + width, 2.85, fill=tint("ink", 0.75) if k == 3 else "white")
        mid(c, x + width / 2, 2.7, name)
        if k == 3:
            m = x + width / 2
        x += width
    c.path([(m - 0.09, 2.41), (m, 2.51), (m + 0.09, 2.41)], closed=True, color="ink", width=0.8, fill="ink")
    mid(c, m, 2.31, "you are here")
    xs = [0.43 + STEP * k for k in range(6)]
    c.segment((xs[0], 1.36), (xs[5], 1.36), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, 1.36), 0.095, color="ink", width=1.0, fill="white")
        mid(c, x, 1.36, str(k + 1))
        for i, line in enumerate(STOPS[k]):
            mid(c, x, 1.12 - 0.165 * i, line)
    camera(c, xs[0], 1.6, 0.8)
    x = xs[1]                                                  # a lamp beside water
    field_lamp(c, x - 0.1, 1.6, 0.8)
    for j in range(3):
        c.spline([(x + 0.05 + 0.08 * i, 1.6 + 0.07 * j + (0.02 if i % 2 else 0)) for i in range(4)], color="series3",
                 width=1.2)
    x = xs[2]                                                  # a staircase
    pts = [(x - 0.3, 1.58), (x - 0.3, 2.03)]
    for i in range(5):
        pts += [(x - 0.3 + 0.12 * (i + 1), 2.03 - 0.09 * i), (x - 0.3 + 0.12 * (i + 1), 1.94 - 0.09 * i)]
    c.path(pts, closed=True, color="ink", width=1.0, fill=tint("series4", 0.55))
    x = xs[3]                                                  # four boxes
    for i in range(4):
        r = 0.24 - 0.055 * i
        box(c, x - r, 1.81 - r, x + r, 1.81 + r, width=1.8 - 0.35 * i, fill=tint("series4", 0.85 - 0.15 * i))
    x = xs[4]                                                  # a cup at the edge of a table
    c.segment((x - 0.33, 1.72), (x + 0.1, 1.72), color="ink", width=2.0)
    c.segment((x - 0.26, 1.72), (x - 0.26, 1.58), color="ink", width=1.4)
    cup(c, x + 0.06, 1.74, 0.8)
    x = xs[5]                                                  # an eye
    c.spline([(x - 0.3, 1.8), (x - 0.14, 1.94), (x, 1.98), (x + 0.14, 1.94), (x + 0.3, 1.8)], color="ink", width=1.2)
    c.spline([(x - 0.3, 1.8), (x - 0.14, 1.67), (x, 1.63), (x + 0.14, 1.67), (x + 0.3, 1.8)], color="ink", width=1.2)
    c.circle((x, 1.8), 0.115, color="ink", width=1.0, fill=tint("ink", 0.6))
    c.circle((x, 1.8), 0.05, color="ink", width=0.7, fill="ink")
    for a, b, name in ((1, 3, "how to work"), (4, 5, "how to stay honest")):
        p, q = xs[a] - 0.36, xs[b] + 0.36
        c.path([(p, 0.75), (p, 0.66), (q, 0.66), (q, 0.75)], color="ink", width=1.0)
        mid(c, (p + q) / 2, 0.5, name)
