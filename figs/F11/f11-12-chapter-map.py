"""F11, Chapter 12, fig:chapter-map. The place of the chapter in the volume and its six stops."""

from math import cos, pi, sin

from _f11_12 import CODE, box, cross, mid, tint, vessel, w  # noqa: F401
from bhb.figlib import figure

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("doctors", "who harmed"), ("from Geneva", "to a ban"), ("what the", "treaty says"),
         ("why it is", "hard to check"), ("a plant", "scientist", "says stop"), ("who keeps", "a promise")]
STEP = 0.885


@figure("f11-12-chapter-map", size=(w(1), 2.45), aspect="equal",
        alt="At the top a bar of five parts of the volume: thinking, people, other living things, safety and "
            "misuse, acting. The fourth part is filled and marked, you are here. Below, six stops on a path "
            "from left to right, each with a small drawing. One, doctors who harmed: a balance. Two, from "
            "Geneva to a ban: a page with a seal. Three, what the treaty says: four lines, each with a dot. Four, "
            "why it is hard to check: a vessel with a question mark. Five, a plant scientist says stop: a "
            "tree. Six, who keeps a promise: a ring of dots.")
def chapter_map(c):
    x = 0.015
    for k, (name, width) in enumerate(PARTS):
        c.path([(x, 2.55), (x + width, 2.55), (x + width, 2.85), (x, 2.85)], closed=True, color="ink", width=1.0,
               fill=tint("ink", 0.75) if k == 3 else "white")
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
    # one, a balance
    x = xs[0]
    c.segment((x, 1.6), (x, 2.02), color="ink", width=1.4)
    c.segment((x - 0.14, 1.6), (x + 0.14, 1.6), color="ink", width=1.4)
    c.segment((x - 0.26, 1.98), (x + 0.26, 1.98), color="ink", width=1.4)
    for d in (-1, 1):
        m = x + d * 0.26
        c.path([(m - 0.09, 1.78), (m, 1.98), (m + 0.09, 1.78)], color="muted", width=0.8)
        c.path([(m - 0.11, 1.78), (m + 0.11, 1.78), (m + 0.06, 1.72), (m - 0.06, 1.72)], closed=True, color="ink",
               width=0.9, fill=tint("ink", 0.7))
    # two, a page with a seal
    x = xs[1]
    box(c, x - 0.17, 1.58, x + 0.17, 2.03, fill="white")
    for k in range(3):
        c.segment((x - 0.11, 1.95 - 0.07 * k), (x + 0.11, 1.95 - 0.07 * k), color="muted", width=0.8)
    c.circle((x + 0.05, 1.67), 0.05, color="ink", width=0.9, fill=tint("series5", 0.4))
    # three, four lines
    x = xs[2]
    for k in range(4):
        y = 1.99 - 0.12 * k
        c.circle((x - 0.2, y), 0.03, color="ink", width=0.8, fill="ink")
        c.segment((x - 0.11, y), (x + 0.24, y), color="muted", width=1.4)
    # four, a vessel with a question mark
    vessel(c, xs[3], 1.56, 0.56)
    c.label((xs[3], 1.84), "?", pos="center", math=False, size="footnotesize")
    x = xs[4]
    c.path([(x - 0.035, 1.58), (x + 0.035, 1.58), (x + 0.02, 1.86), (x - 0.02, 1.86)], closed=True, color="ink", width=0.8,
           fill=tint("ink", 0.6))
    for dx, dy, r in ((-0.11, 1.84, 0.1), (0.11, 1.84, 0.1), (0.0, 1.95, 0.12)):
        c.circle((x + dx, dy), r, color="ink", width=0.9, fill=tint("series3", 0.35))
    # six, a ring of dots
    x = xs[5]
    c.circle((x, 1.8), 0.18, color="muted", width=0.9)
    for k in range(8):
        a = 2 * pi * k / 8
        c.circle((x + 0.18 * cos(a), 1.8 + 0.18 * sin(a)), 0.043, color="ink", width=0.8, fill=tint("series1", 0.4))
