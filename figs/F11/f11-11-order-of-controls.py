"""F11, Chapter 11, fig:order-of-controls. Five steps of protection, each with an example from two places."""

from _f11_11 import CODE, box, cup, field_lamp, mid, tint, w, words  # noqa: F401
from bhb.figlib import figure

STEPS = [
    (("take it", "away"), ("cold tea",), ("no drive", "at two")),
    (("replace it",), ("warm water",), ("a small", "battery")),
    (("wall it off",), ("a locked", "lid"), ("a rail",)),
    (("work", "another way"), ("pour at", "the back"), ("go in pairs",)),
    (("wear", "something"), ("a glove",), ("boots",)),
]
WIDE, DROP, BASE = 1.05, 0.3, 0.42


@figure("f11-11-order-of-controls", size=(w(1), 3.3), aspect="equal",
        alt="A staircase of five steps that goes down from left to right, each with an example from the kitchen and "
            "one from the marsh. 1, take it away: cold tea; no drive at two. 2, replace it: warm water; a small "
            "battery. 3, wall it off: a locked lid; a rail. 4, work another way: pour at the back; go in pairs. 5, "
            "wear something: a glove; boots. An arrow below reads: more depends on what people remember.")
def order(c):
    for k, (name, home, field) in enumerate(STEPS):
        x0, top = 0.02 + WIDE * k, 2.62 - DROP * k
        x = x0 + WIDE / 2
        box(c, x0, BASE, x0 + WIDE, top, fill=tint("series4", 0.45 + 0.12 * k), width=1.2)
        for i, line in enumerate(reversed(name)):
            mid(c, x, top + 0.12 + 0.165 * i, line)
        mid(c, x, top + 0.14 + 0.165 * len(name), str(k + 1))
        for i, line in enumerate(home):
            mid(c, x, top - 0.14 - 0.165 * i, line)
        cut = top - 0.14 - 0.165 * (len(home) - 1) - 0.14
        c.segment((x0 + 0.12, cut), (x0 + WIDE - 0.12, cut), color="ink", width=0.6)
        for i, line in enumerate(field):
            mid(c, x, cut - 0.14 - 0.165 * i, line)
    cup(c, 3.5, 2.82, 0.7)
    words(c, 3.76, 2.92, "above: kitchen")
    field_lamp(c, 3.5, 2.36, 0.6)
    words(c, 3.76, 2.53, "below: marsh")
    c.segment((0.02, 0.26), (0.02 + 5 * WIDE, 0.26), color="ink", width=1.4, arrow="->")
    mid(c, 2.65, 0.08, "more depends on what people remember")
