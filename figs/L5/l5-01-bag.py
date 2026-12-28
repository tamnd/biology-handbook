"""L5, Chapter 1, fig:l5-01-bag (04-the-bag-and-the-clothes.md). A cloth bag and the eight things that go into it."""

import _l5_01 as d
from _l5_01 import CODE, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.5
THINGS = [
    ("notebook", lambda c, x, y: d.notebook(c, x, y, 0.8)),
    ("pencil", lambda c, x, y: d.pencil(c, x, y, 0.82, 55)),
    ("water", lambda c, x, y: d.bottle(c, x, y, 0.82)),
    ("hat", lambda c, x, y: d.sunhat(c, x, y - 0.03, 0.84)),
    ("lens", lambda c, x, y: d.lens(c, x - 0.12, y + 0.1, 0.78)),
    ("bag for rubbish", lambda c, x, y: d.rubbish(c, x, y, 0.76)),
    ("phone", lambda c, x, y: d.phone(c, x, y, 0.78)),
    ("first aid", lambda c, x, y: d.firstaid(c, x, y, 0.78)),
]
assert len(THINGS) == 8


@figure("l5-01-bag", size=(W, H), aspect="equal",
        alt="A drawing of a cloth bag, and beside it eight things laid out in two rows with their names: notebook, pencil, water, hat,"
            " lens, bag for rubbish, phone, first aid.")
def bag(c):
    c.view(0, W, 0, H)
    d.clothbag(c, 0.62, 0.42, 1.2)
    for k, (name, draw) in enumerate(THINGS):
        x = 1.75 + 1.0 * (k % 4)
        y = 2.05 - 1.27 * (k // 4)
        draw(c, x, y)
        c.text((x, y - 0.58), "\\strut " + name, color="ink")
