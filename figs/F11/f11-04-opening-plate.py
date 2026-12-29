"""F11, Chapter 4, fig:opening-plate. The hall beside the marsh: three people, eleven pages and one scientist."""

import _f11_table as t
from _f11_04 import CODE, bubble, mid, w  # noqa: F401
from bhb.figlib import figure


@figure("f11-04-opening-plate", size=(w(1), 3.35), aspect="equal",
        alt="A long table seen from the front. Three people sit behind it: a person with a headscarf, a farmer "
            "with a straw hat and a child. At the right end sits a scientist in a white coat, who uses a "
            "wheelchair. Eleven sheets of paper lie on the table. Above the first three people hangs a speech "
            "bubble with a question mark. A bracket under the table reads: eleven pages, 4,620 words.")
def opening_plate(c):
    s, y = 1.2, 0.5
    a, b, d, e = 0.75, 2.0, 3.2, 4.5
    t.patient(c, a, y, s, hands=False)
    t.farmer(c, b, y, s, hands=False)
    t.chair(c, d, y, s)
    t.child(c, d, y + 0.29, s, seat="none", hands=False)
    t.scientist(c, e, y, s, hands=False)
    t.table(c, 0.05, 5.27, y, s)
    for k in range(11):
        t.sheet(c, 0.41 + 0.446 * k, y + 1.015 * s, 1.08)
    t.arms(c, a, y, s, t.PATIENT["skin"], t.PATIENT["cloth"])
    t.band(c, a, y, s)
    t.arms(c, b, y, s, t.FARMER["skin"], t.FARMER["cloth"])
    t.arms(c, e, y, s, t.SCIENTIST["skin"], t.SCIENTIST["cloth"])
    for x, top in ((a, 2.92), (b, 3.0), (d, 2.61)):
        bubble(c, x - 0.17, top, x + 0.17, top + 0.3, tail=0.1)
        mid(c, x, top + 0.15, "?")
    c.segment((0.05, 0.33), (5.27, 0.33), color="ink", width=1.0)
    for x in (0.05, 5.27):
        c.segment((x, 0.33), (x, 0.4), color="ink", width=1.0)
    mid(c, 2.66, 0.18, "eleven pages, 4,620 words")
