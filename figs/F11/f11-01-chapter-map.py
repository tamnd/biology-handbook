"""F11, Chapter 1, fig:chapter-map. The place of the chapter in the volume and its six stops."""

from _f11_01 import CODE, bubble, dots, fork, house, mid, slab, stone, w  # noqa: F401
from bhb.figlib import figure, tint

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("a trial that", "split the", "doctors"), ("what is", "and what", "ought to be"),
         ("premises", "you can", "point at"), ("the same words", "and another", "meaning"),
         ("a case that", "is almost", "the same"), ("good people", "who disagree")]
STEP = 0.885


@figure("f11-01-chapter-map", size=(w(1), 2.95), aspect="equal",
        alt="At the top a bar of five parts of the volume: thinking, people, other living things, safety and"
            " misuse, acting. The first is marked, you are here. Below, six numbered stops: a trial that "
            "split the doctors; what is and what ought to be; premises you can point at; the same words and "
            "another meaning; a case that is almost the same; good people who disagree. A bracket under "
            "stops two to five reads: the tools.")
def chapter_map(c):
    x = 0.015
    for k, (name, width) in enumerate(PARTS):
        c.path([(x, 2.55), (x + width, 2.55), (x + width, 2.85), (x, 2.85)], closed=True, color="ink", width=1.0,
               fill=tint("ink", 0.75) if k == 0 else "white")
        mid(c, x + width / 2, 2.7, name)
        x += width
    c.path([(0.36, 2.41), (0.45, 2.51), (0.54, 2.41)], closed=True, color="ink", width=0.8, fill="ink")
    mid(c, 0.45, 2.3, "you are here")
    y = 1.72
    xs = [0.45 + STEP * k for k in range(6)]
    c.segment((xs[0], 1.36), (xs[5], 1.36), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, 1.36), 0.095, color="ink", width=1.0, fill="white")
        mid(c, x, 1.36, str(k + 1))
        lines = STOPS[k]
        for i, line in enumerate(lines):
            mid(c, x, 1.12 - 0.165 * i, line)
    dots(c, xs[0], y + 0.05)
    stone(c, xs[1] - 0.3, y - 0.12, xs[1] - 0.03, y + 0.2, "fact", 0.05)
    stone(c, xs[1] + 0.03, y - 0.12, xs[1] + 0.3, y + 0.2, "value", 0.05)
    for i, kind in enumerate(("fact", "fact", "missing")):
        a = xs[2] - 0.3 + 0.215 * i
        stone(c, a, y - 0.12, a + 0.17, y + 0.13, kind, 0.03)
    slab(c, xs[2] - 0.34, y + 0.13, xs[2] + 0.34, y + 0.24)
    bubble(c, xs[3] - 0.24, y + 0.07, xs[3] + 0.24, y + 0.3, tail=0.07)
    for d in (-1, 1):
        c.segment((xs[3] + d * 0.08, y + 0.07), (xs[3] + d * 0.24, y - 0.13), color="ink", width=1.2, arrow="->")
        c.segment((xs[3] - 0.15, y + 0.185 + d * 0.035), (xs[3] + 0.15, y + 0.185 + d * 0.035), color="muted", width=0.8)
    house(c, xs[4] - 0.2, y - 0.12, 0.3, (True, True))
    house(c, xs[4] + 0.2, y - 0.12, 0.3, (True, False))
    fork(c, xs[5], y + 0.04)
    c.brace((xs[4] + 0.4, 0.62), (xs[1] - 0.4, 0.62), "the tools", math=False)
