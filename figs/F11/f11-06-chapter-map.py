"""F11, Chapter 6, fig:chapter-map. The place of the chapter in the volume and its six stops."""

import _f11_table as t
from _f11_06 import CODE, box, drop, member, mid, w  # noqa: F401
from bhb.figlib import figure, tint

PARTS = [("thinking", 0.84), ("people", 0.86), ("other living things", 1.32), ("safety and misuse", 1.32)]
STOPS = [("body", "or heirs"), ("a treatment",), ("2018",), ("the unborn",), ("heal or", "improve"), ("a door",)]
STEP = 0.875


@figure("f11-06-chapter-map", size=(w(1), 2.6), aspect="equal",
        alt="At the top a bar with four parts: thinking, people, other living things, safety and misuse. The "
            "part people is full, with a mark: you are here. A separate box reads: acting. Below, six stops on "
            "one path: body or heirs, a family tree; a treatment, a drop; 2018, a gavel; the unborn, an empty "
            "chair; heal or improve, a scale; a door with a lock.")
def chapter_map(c):
    x = 0.015
    for k, (name, width) in enumerate(PARTS):
        box(c, x, 2.2, x + width, 2.5, fill=tint("ink", 0.75) if k == 1 else "white")
        mid(c, x + width / 2, 2.35, name)
        x += width
    box(c, x + 0.12, 2.2, 5.27, 2.5, fill="white")
    mid(c, (x + 0.12 + 5.27) / 2, 2.35, "acting")
    m = 0.015 + 0.84 + 0.43
    c.path([(m - 0.09, 2.06), (m, 2.16), (m + 0.09, 2.06)], closed=True, color="ink", width=0.8, fill="ink")
    mid(c, m, 1.94, "you are here")
    xs = [0.46 + STEP * k for k in range(6)]
    y, p = 1.28, 0.68
    c.segment((xs[0], p), (xs[5], p), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, p), 0.1, color="ink", width=1.0, fill="white")
        mid(c, x, p, str(k + 1))
        for i, line in enumerate(STOPS[k]):
            mid(c, x, 0.4 - 0.165 * i, line)
    x = xs[0]                                                  # a family tree
    c.segment((x - 0.15, y + 0.2), (x + 0.15, y + 0.2), color="ink", width=1.0)
    c.segment((x, y + 0.2), (x, y + 0.02), color="ink", width=1.0)
    c.path([(x - 0.2, y - 0.12), (x - 0.2, y + 0.02), (x + 0.2, y + 0.02), (x + 0.2, y - 0.12)], color="ink", width=1.0)
    member(c, x - 0.17, y + 0.2, "f", True, 0.08)
    member(c, x + 0.17, y + 0.2, "m", False, 0.08)
    member(c, x - 0.2, y - 0.15, "x", False, 0.075)
    member(c, x + 0.2, y - 0.15, "x", False, 0.075)
    drop(c, xs[1], y + 0.02, 1.35)
    x = xs[2]                                                  # a gavel and its block
    box(c, x - 0.2, y - 0.22, x + 0.2, y - 0.14, fill=t.hx("E3D8C6"))
    c.path([(x - 0.21, y + 0.05), (x - 0.07, y - 0.09), (x + 0.07, y + 0.05), (x - 0.07, y + 0.19)], closed=True,
           color="ink", width=1.0, fill=t.hx("E3D8C6"))
    c.path([(x + 0.02, y + 0.1), (x + 0.24, y + 0.28), (x + 0.27, y + 0.24), (x + 0.05, y + 0.07)], closed=True,
           color="ink", width=1.0, fill=t.hx("C9B79A"))
    t.empty_chair(c, xs[3], y - 0.22, 0.36)
    x = xs[4]                                                  # a sliding scale
    c.segment((x - 0.3, y), (x + 0.3, y), color="ink", width=2.0)
    for i in range(5):
        c.segment((x - 0.3 + 0.15 * i, y - 0.07), (x - 0.3 + 0.15 * i, y + 0.07), color="ink", width=1.0)
    c.path([(x + 0.05, y + 0.03), (x - 0.02, y + 0.16), (x + 0.12, y + 0.16)], closed=True, color="ink", width=1.0,
           fill=tint("ink", 0.6))
    x = xs[5]                                                  # a door with a lock
    box(c, x - 0.16, y - 0.22, x + 0.16, y + 0.28, fill=t.hx("F3ECDF"), width=1.2)
    c.arc((x, y + 0.06), 0.045, 0, 180, color="ink", width=1.4)
    box(c, x - 0.07, y - 0.08, x + 0.07, y + 0.055, fill="ink")
