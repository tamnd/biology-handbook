"""F11, Chapter 13, fig:chapter-map. The place of the chapter in the volume and its six stops."""

from _f11_13 import CODE, bracket, box, bridge, gate, mid, sheets, street_map, w  # noqa: F401
from bhb.figlib import figure, tint

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("two", "papers"), ("two", "uses"), ("the case", "for"), ("the case", "against"), ("pauses", "and rules"),
         ("who", "decides")]
STEP = 0.885


@figure("f11-13-chapter-map", size=(w(1), 2.75), aspect="equal",
        alt="At the head a bar of five fields: thinking, people, other living things, safety and misuse, acting. The "
            "fourth is full, and a small mark below it reads: you are here. Below runs a path with six stops, each "
            "with a small drawing. Two papers: two sheets. Two uses: a map. The case for: a bridge. The case against: "
            "a bridge. Pauses and rules: a line with squares. Who decides: a gate. A bracket under the first two "
            "stops reads: the problem. A bracket under the next two reads: the debate. A bracket under the last two "
            "reads: the answers.")
def chapter_map(c):
    x = 0.015
    for k, (name, width) in enumerate(PARTS):
        box(c, x, 2.38, x + width, 2.68, fill=tint("ink", 0.75) if k == 3 else "white")
        mid(c, x + width / 2, 2.53, name)
        if k == 3:
            m = x + width / 2
            c.path([(m - 0.09, 2.24), (m, 2.34), (m + 0.09, 2.24)], closed=True, color="ink", width=0.8, fill="ink")
            mid(c, m, 2.13, "you are here")
        x += width
    xs = [0.43 + STEP * k for k in range(6)]
    y = 1.55
    c.segment((xs[0], 1.12), (xs[5], 1.12), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, 1.12), 0.095, color="ink", width=1.0, fill="white")
        mid(c, x, 1.12, str(k + 1))
        mid(c, x, 0.8, STOPS[k])
    sheets(c, xs[0], y + 0.02, 1.0)
    street_map(c, xs[1] - 0.25, y - 0.15, xs[1] + 0.25, y + 0.19, folds=False, thick=0.35)
    bridge(c, xs[2], y - 0.15)
    bridge(c, xs[3], y - 0.15, value_left=True)
    c.segment((xs[4] - 0.32, y + 0.06), (xs[4] + 0.32, y + 0.06), color="ink", width=1.2)
    for d, up in ((-0.2, 1), (-0.02, 0), (0.12, 0), (0.25, 0)):
        a = xs[4] + d
        if up:
            box(c, a - 0.08, y + 0.1, a + 0.08, y + 0.18, fill="white", width=1.0)
        else:
            box(c, a - 0.045, y - 0.07, a + 0.045, y + 0.02, fill=tint("ink", 0.4), width=0.9)
    gate(c, xs[5], y - 0.17, 0.62)
    for k, name in enumerate(("the problem", "the debate", "the answers")):
        bracket(c, xs[2 * k] - 0.34, xs[2 * k + 1] + 0.34, 0.42)
        mid(c, (xs[2 * k] + xs[2 * k + 1]) / 2, 0.24, name)
