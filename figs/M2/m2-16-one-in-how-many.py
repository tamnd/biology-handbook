"""M2, Chapter 16, fig:m2-16-one-in-how-many. One mark for each baby who was called back in Sweden, 2010 to 2019."""

from _m2_16 import inch
from bhb.figlib import figure

STEP, ROW, R = 0.122, 0.122, 0.044


def dots(c, x, y, true, false, wide=27):
    """Marks in rows from the top left corner: first the babies with the condition (full), then the others (open)."""
    for k in range(true + false):
        p = (x + STEP * (k % wide), y - ROW * (k // wide))
        on = k < true
        c.circle(p, R, n=20, fill="accent" if on else "white", color="accent" if on else "ink", width=0.8)


@figure(
    "m2-16-one-in-how-many",
    size=(5.35, 3.35),
    alt=(
        "Four groups of small discs, one disc for each baby who was called back. Full discs have the condition, open discs do not."
        " Phenylketonuria: 74 full and 3 open. Lack of the carnitine carrier: 13 full and 94 open. Isovaleric acidaemia with one"
        " test: no full disc and 11 open, among 7,334 babies. The same condition with a second test on the same spot: 6 full"
        " and 1 open, among 993,000 babies."
    ))
def marks(c):
    inch(c)
    x = 1.95
    rows = [(3.0, "phenylketonuria", 74, 3), (2.25, "carnitine carrier", 13, 94)]
    for y, name, t, f in rows:
        c.text((x - 0.2, y - 0.12), name, pos="left")
        dots(c, x, y, t, f)
    y = 1.32
    c.segment((0, y + 0.18), (5.25, y + 0.18), color="light", width=0.8)
    c.text((0.0, y), "isovaleric acidaemia:", pos="right")
    c.text((x - 0.2, y - 0.32), "one test", pos="left")
    dots(c, x, y - 0.32, 0, 11)
    c.text((x + 1.55, y - 0.32), "among 7,334 babies", pos="right", color="muted")
    c.text((x - 0.2, y - 0.64), "a second test", pos="left")
    dots(c, x, y - 0.64, 6, 1)
    c.text((x + 1.55, y - 0.64), "among 993,000 babies", pos="right", color="muted")
    c.segment((0, 0.42), (5.25, 0.42), color="light", width=0.8)
    c.circle((0.45, 0.2), R, n=20, fill="accent", color="accent", width=0.8)
    c.text((0.55, 0.2), "has the condition", pos="right")
    c.circle((2.75, 0.2), R, n=20, fill="white", color="ink", width=0.8)
    c.text((2.85, 0.2), "does not have it", pos="right")
