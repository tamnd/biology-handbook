"""F11, Chapter 9, fig:f11-09-opening-plate. Two farmers, one field and two true sentences."""

from _f11_09 import CODE, SOIL, bubble, hx, inch, mid, plant, stand, w  # noqa: F401
from bhb.figlib import figure


@figure("f11-09-opening-plate", size=(w(1), 3.1), aspect="equal",
        alt="Two farmers stand on the left and the right of a field with rows of green plants. The farmer on the left wears "
            "a straw hat and says: this seed saved my harvest. The farmer on the right has grey hair and says: this seed I "
            "must buy each year. Under the field stands the question: can both be right?")
def opening_plate(c):
    inch(c)
    c.path([(0, 0.35), (5.29, 0.35), (5.29, 1.75), (0, 1.75)], closed=True, color=hx("EEF2E6"), width=0.5,
           fill=hx("EEF2E6"))
    c.path([(0.95, 0.35), (4.34, 0.35), (3.6, 1.75), (1.69, 1.75)], closed=True, color="ink", width=0.9, fill=SOIL)
    rows = [(1.52, 0.42), (1.26, 0.52), (0.97, 0.64), (0.67, 0.78), (0.4, 0.94)]
    for y, s in rows:
        t = (y - 0.35) / 1.4
        half = 1.5 * (1 - t) + 0.78 * t
        for k in range(5):
            plant(c, 2.645 + half * (k - 2) / 2, y, s)
    stand(c, 0.58, 0.4, 0.92, skin="c", hair="black", cloth=0.5, hat=True)
    stand(c, 4.71, 0.4, 0.92, skin="a", hair="grey", cloth=0.8, cut="bun")
    bubble(c, 0.02, 2.42, 1.62, 2.9, at=0.62)
    mid(c, 0.82, 2.66, ("this seed", "saved my harvest"))
    bubble(c, 3.67, 2.42, 5.27, 2.9, at=4.67)
    mid(c, 4.47, 2.66, ("this seed I must", "buy each year"))
    mid(c, 2.645, 0.14, "can both be right?")
