"""F11, Chapter 2, fig:chapter-map. The place of the chapter in the volume and its six stops."""

from _f11_02 import CODE, WOOD, WOOD_EDGE, bowl, box, chair_top, lens, mid, sign, w  # noqa: F401
from bhb.figlib import figure, tint

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("too few", "machines"), ("results",), ("duties",), ("justice",), ("care",), ("the lot",)]
STEP = 0.885


@figure("f11-02-chapter-map", size=(w(1), 2.75), aspect="equal",
        alt="At the top a bar with five fields: thinking, people, other living things, safety and misuse, acting. The "
            "first field is full and carries the words you are here. Below, a path with six stops. Stop 1, too few "
            "machines: a table with seven chairs. Stops 2 to 5 are four round lenses with handles, named results, "
            "duties, justice, care. Stop 6, the lot: a bowl with slips of paper.")
def chapter_map(c):
    x = 0.015
    for k, (name, width) in enumerate(PARTS):
        box(c, x, 2.4, x + width, 2.7, fill=tint("ink", 0.75) if k == 0 else "white")
        mid(c, x + width / 2, 2.55, name)
        x += width
    c.path([(0.36, 2.26), (0.45, 2.36), (0.54, 2.26)], closed=True, color="ink", width=0.8, fill="ink")
    mid(c, 0.45, 2.14, "you are here")
    xs = [0.45 + STEP * k for k in range(6)]
    c.segment((xs[0], 0.72), (xs[5], 0.72), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, 0.72), 0.095, color="ink", width=1.0, fill="white")
        mid(c, x, 0.72, str(k + 1))
        for i, line in enumerate(STOPS[k]):
            mid(c, x, 0.48 - 0.165 * i, line)
    x, y = xs[0], 1.4
    for d in (-0.2, 0, 0.2):
        chair_top(c, x + d, y + 0.21, "down", 0.4)
        chair_top(c, x + d, y - 0.21, "up", 0.4)
    chair_top(c, x - 0.38, y, "right", 0.4)
    c.rounded_rect(x - 0.3, y - 0.14, x + 0.32, y + 0.14, 0.04, color="ink", width=1.0, fill=WOOD)
    for k in range(5):
        box(c, x - 0.24 + 0.11 * k, y - 0.06, x - 0.17 + 0.11 * k, y + 0.05, fill="white", width=0.6)
    for k, name in enumerate(("results", "duties", "justice", "care")):
        lens(c, xs[k + 1] - 0.04, 1.45, 0.3, handle=0.7)
        sign(c, name, xs[k + 1] - 0.04, 1.45, 1.0)
    bowl(c, xs[5], 1.42, 0.8)
