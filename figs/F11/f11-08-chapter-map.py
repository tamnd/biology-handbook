"""F11, Chapter 8, fig:chapter-map. The place of the chapter in the volume and its six stops."""

from _f11_08 import CODE, balance, box, dish, form, head_front, inch, mid, w  # noqa: F401
from bhb.figlib import figure, tint

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("three", "questions"), ("what she", "can feel"), ("counting", "pain"), ("better", "plans"),
         ("the yearly", "count"), ("can a dish", "do it?")]
STEP = 0.885


@figure("f11-08-chapter-map", size=(w(1), 2.5), aspect="equal",
        alt="At the top a bar of five parts of the volume: thinking, people, other living things, safety and misuse, "
            "acting. The third part is filled and marked, you are here. Below, six stops on a path, each with a small "
            "drawing. One, three questions before a mouse: a form with three lines. Two, what an animal can feel: a "
            "mouse face. Three, how a committee counts pain: a balance. Four, fewer animals from better plans: two "
            "dots joined by a line. Five, animals in the yearly count: bars that become shorter. Six, can a dish do "
            "the work: a round dish.")
def chapter_map(c):
    inch(c)
    x = 0.015
    for k, (name, width) in enumerate(PARTS):
        c.path([(x, 2.55), (x + width, 2.55), (x + width, 2.85), (x, 2.85)], closed=True, color="ink", width=1.0,
               fill=tint("ink", 0.75) if k == 2 else "white")
        mid(c, x + width / 2, 2.7, name)
        x += width
    m = 0.015 + 0.88 + 0.86 + 0.67
    c.path([(m - 0.09, 2.41), (m, 2.51), (m + 0.09, 2.41)], closed=True, color="ink", width=0.8, fill="ink")
    mid(c, m, 2.3, "you are here")
    y, xs = 1.55, [0.45 + STEP * k for k in range(6)]
    c.segment((xs[0], 1.3), (xs[5], 1.3), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, 1.3), 0.095, color="ink", width=1.0, fill="white")
        mid(c, x, 1.3, str(k + 1))
        for i, line in enumerate(STOPS[k]):
            mid(c, x, 1.05 - 0.165 * i, line)
    form(c, xs[0], y + 0.23, 1.1)
    head_front(c, xs[1], y + 0.24, 0.36)
    balance(c, xs[2], y + 0.02, 1.05)
    c.segment((xs[3] - 0.17, y + 0.22), (xs[3] + 0.17, y + 0.22), color="ink", width=1.4)
    for d in (-1, 1):
        c.circle((xs[3] + d * 0.17, y + 0.22), 0.085, color="ink", width=1.0, fill=tint("series2", 0.45 if d < 0 else 0.8))
    for i, h in enumerate((0.45, 0.4, 0.34, 0.29)):
        box(c, xs[4] - 0.26 + 0.14 * i, y, xs[4] - 0.16 + 0.14 * i, y + h, fill=tint("series2", 0.6), width=0.8)
    dish(c, xs[5], y + 0.2, 1.1)
