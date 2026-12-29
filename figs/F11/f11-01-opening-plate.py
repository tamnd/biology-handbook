"""F11, Chapter 1, fig:opening-plate. One table with five places: a patient, a mouse, a farmer, a scientist and an
empty chair. The first page of an invented study plan lies on it."""

import _f11_table as t
from _f11_01 import CODE, mid, w  # noqa: F401
from bhb.figlib import figure

PLACES = [(0.62, "a patient"), (1.64, "a mouse"), (2.66, "a farmer"), (3.68, "a scientist"), (4.7, "an empty chair")]


@figure("f11-01-opening-plate", size=(w(1), 2.95), aspect="equal",
        alt="A long table seen from the front, with five places. From left to right: a patient with a "
            "headscarf; a mouse on the table; a farmer with a straw hat; a scientist in a white coat, who "
            "uses a wheelchair; and an empty chair. One sheet of paper lies in front of it.")
def opening_plate(c):
    s, y = 1.2, 0.3
    xs = [x for x, _ in PLACES]
    t.patient(c, xs[0], y, s, hands=False)
    t.chair(c, xs[1], y, s)
    t.farmer(c, xs[2], y, s, hands=False)
    t.scientist(c, xs[3], y, s, hands=False)
    t.empty_chair(c, xs[4], y, s)
    t.table(c, 0.05, 5.27, y, s)
    t.arms(c, xs[0], y, s, t.PATIENT["skin"], t.PATIENT["cloth"])
    t.band(c, xs[0], y, s)
    t.arms(c, xs[2], y, s, t.FARMER["skin"], t.FARMER["cloth"])
    t.arms(c, xs[3], y, s, t.SCIENTIST["skin"], t.SCIENTIST["cloth"])
    t.mouse(c, xs[1], y + 1.07 * s, 1.15)
    t.sheet(c, xs[4] - 0.03, y + 1.02 * s, 1.15 * s)
    for x, name in PLACES:
        mid(c, x, 0.02, name)
