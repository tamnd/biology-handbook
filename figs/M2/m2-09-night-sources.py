"""M2, Chapter 9, fig:m2-09-night-sources. Shares of new glucose after Rothman and co-workers (1991), from the abstract:
64 +- 5 % in the hours 0 to 22, 82 +- 5 % in the next 14 hours, 96 +- 1 % in the 18 hours after that (standard error)."""

from _m2_09 import HOT, inch, lines, tint
from bhb.figlib import BACK, MARK, figure

DATA = [(0, 22, 64, 5), (22, 36, 82, 5), (36, 54, 96, 1)]
X, Y = 0.068, 0.0155  # inches in an hour and in one percent


@figure("m2-09-night-sources", size=(5.29, 2.35),
        alt="Three stacked bars on an axis of hours without food, for 0 to 22, 22 to 36 and 36 to 54. New glucose, the"
            " lower part, is 64, 82 and 96 percent. Glucose from glycogen, the upper part, is 36, 18 and 4 percent.")
def draw(c):
    inch(c)
    for a, b, new, err in DATA:
        assert 0 < new < 100
        x0, x1, m = a * X + 0.02, b * X - 0.02, (a + b) / 2 * X
        c.path([(x0, 0), (x1, 0), (x1, new * Y), (x0, new * Y)], closed=True, fill=tint(HOT, 0.45), color="ink", width=0.7)
        c.path([(x0, new * Y), (x1, new * Y), (x1, 100 * Y), (x0, 100 * Y)], closed=True, fill=tint("ink", 0.75),
               color="ink", width=0.7)
        c.label((m, new * Y / 2), rf"{new}\,\%", pos="center")
        if new < 90:
            c.label((m, (100 + new + err) / 2 * Y), rf"{100 - new}\,\%", pos="center")
        e = x1 - 0.12
        c.segment((e, (new - err) * Y), (e, (new + err) * Y), width=0.9, layer=MARK)
        for s in (-1, 1):
            c.segment((e - 0.04, (new + s * err) * Y), (e + 0.04, (new + s * err) * Y), width=0.9, layer=MARK)
    c.label((36.2 * X + 0.6, 100 * Y + 0.02), r"4\,\%", pos="above")
    c.segment((0, 0), (54 * X, 0), width=0.9)
    for h in (0, 22, 36, 54):
        c.segment((h * X, 0), (h * X, -0.05), width=0.7)
        c.label((h * X, -0.06), str(h), pos="below")
    lines(c, (27 * X, -0.28), "hours without food", pos="below", gap=0)
    c.segment((-0.08, 0), (-0.08, 100 * Y), width=0.7)
    for v in (0, 50, 100):
        c.segment((-0.13, v * Y), (-0.08, v * Y), width=0.7)
        c.label((-0.14, v * Y), rf"{v}\,\%", pos="left")
        if v == 50:
            c.path([(0, v * Y), (54 * X, v * Y)], color="light", width=0.4, layer=BACK)
    lines(c, (54 * X + 0.08, 100 * Y - 0.05), "from|glycogen", pos="right", align="left")
    lines(c, (54 * X + 0.08, 48 * Y), "newly|made", pos="right", align="left")
