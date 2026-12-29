"""F9, Chapter 4, fig:f9-04-quassi-line. Two lanes from 1690 to 1790 with equal steps for equal years: the healer and
the guide of the soldiers."""

from _f9_04 import CODE, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
X0, X1 = 0.16, W - 0.2
HEALER = [(1730, ["gold", "breastplate"], 2), (1743, ["angry", "letter"], 0), (1744, ["bought by", "the Governor"], 2),
          (1762, ["\\textit{Quassia amara}", "is printed"], 0), (1776, ["visit to the", "Netherlands"], 2), (1787, ["dies"], 0)]
GUIDE = [(1753, ["goes to", "the Saramaka"], 0, -0.3), (1755, ["guides soldiers", "and is freed"], 2, 0.47),
         (1771, ["land in", "Paramaribo"], 0, 0), (1789, ["a will"], 2, -0.12)]


def at(year):
    return X0 + (year - 1690) / 100 * (X1 - X0)


@figure("f9-04-quassi-line", size=(W, H), aspect="equal", alt="A time line from 1690 to 1790 with two lanes. The healer: a pale bar 1692 to 1697, born; 1730 gold "
             "breastplate; 1743 angry letter; 1744 bought by the Governor; 1762 Quassia amara is printed; 1776 "
             "visit to the Netherlands; 1787 dies. The guide: 1753 goes to the Saramaka; 1755 guides soldiers "
             "and is freed; 1771 land in Paramaribo; 1789 a will. A dashed line with a question mark joins the "
             "lanes at 1753.")
def quassi_line(c):
    c.view(0, W, 0, H)
    # the axis at the foot
    c.segment((at(1690), 0.3), (at(1790), 0.3), color="muted", width=0.8)
    for year in range(1690, 1791, 10):
        c.segment((at(year), 0.3), (at(year), 0.24), color="muted", width=0.8)
        if year % 20 == 10:
            words(c, at(year), 0.13, [str(year)])
    ya, yb = 2.45, 1.0
    for y in (ya, yb):
        c.segment((at(1690), y), (at(1790), y), color="light", width=5.0)
    words(c, at(1690), ya + 0.72, ["The healer"], color="ink", pos="right")
    words(c, at(1690), yb + 0.55, ["The guide"], color="ink", pos="right")
    # the healer
    rect(c, at(1692), ya - 0.07, at(1697), ya + 0.07, fill=tint("ink", 0.7), color="muted", width=0.6)
    words(c, at(1690) - 0.04, ya - 0.3, ["born 1692", "to 1697"], color="ink", pos="right")
    for year, lines, level in HEALER:
        up = level == 2
        y = ya + 0.42 if up else ya - 0.38
        c.segment((at(year), ya + 0.05 * (1 if up else -1)), (at(year), ya + (0.16 if up else -0.13)), color="muted",
                  width=0.6)
        c.point((at(year), ya), color="ink", r=2.4)
        dx = {1743: -0.12, 1744: 0.12, 1762: 0.07}.get(year, 0)
        words(c, at(year) + dx, y, [str(year)] + lines, color="ink")
    # the guide
    for year, lines, level, dx in GUIDE:
        up = level == 2
        y = yb + 0.4 if up else yb - 0.36
        c.segment((at(year), yb + 0.05 * (1 if up else -1)), (at(year), yb + (0.16 if up else -0.12)), color="muted",
                  width=0.6)
        c.point((at(year), yb), color="accent", r=2.4)
        words(c, at(year) + dx, y, [str(year)] + lines, color="ink")
    # the older reading
    x = at(1753)
    c.segment((x, ya - 0.05), (x, yb + 0.05), color="accent", width=1.3, dash="dashed")
    c.circle((x, 1.72), 0.12, color="accent", width=1.0, fill="white")
    c.text((x, 1.72), "?", pos="center", size="footnotesize", color="accent")
