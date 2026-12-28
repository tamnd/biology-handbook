"""E1, Chapter 6, fig:e1-06-birth-weight (04-three-shapes-of-selection.md). The babies and the deaths in each class of
weight, from the table of karn1951 as coop2020 gives it. The classes are in pounds and are drawn in kilograms."""

from _e1_06 import CODE, GREY, box, frame, sheet, w  # noqa: F401
from bhb.figlib import figure

LB = 0.4536
DATA = {1: (18, 18), 1.5: (18, 18), 2: (42, 40), 2.5: (33, 28), 3: (69, 47), 3.5: (87, 38), 4: (115, 33), 4.5: (196, 40),
        5: (372, 27), 5.5: (853, 46), 6: (1552, 39), 6.5: (2189, 47), 7: (2786, 68), 7.5: (2103, 42), 8: (1669, 27),
        8.5: (814, 24), 9: (473, 13), 9.5: (181, 6), 10: (96, 7), 10.5: (41, 3), 11: (19, 2), 11.5: (2, 0), 13: (2, 1)}


@figure("e1-06-birth-weight", size=(w(1), 9.0 / 2.54), aspect="equal",
        alt="Two graphs that share the axis weight at birth, from 0.5 to 5 kilograms. The upper graph has bars for the"
            " number of babies in each class, highest near 3.2 kilograms with about 2,800 babies. The lower graph shows"
            " the deaths in each hundred as points joined by a line: 95 near 0.9 kilograms, 68 near 1.4 kilograms,"
            " falling to about 2 between 3 and 3.8 kilograms, and rising to about 7 near 4.8 kilograms.")
def birth_weight(c):
    assert sum(n for n, _ in DATA.values()) == 13730 and sum(d for _, d in DATA.values()) == 614
    shown = {lb: v for lb, v in DATA.items() if v[0] >= 30}
    kg = [0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5]
    sheet(c, 13.4, 9.0)
    f = frame(c, (0.5, 5), (0, 3000), (1.15, 5.75, 12.9, 8.0), kg, (0, 1000, 2000, 3000), "",
              "babies in the class", xticklabels=[""] * 10, yticklabels=["0", "1000", "2000", "3000"])
    for lb, (n, _) in shown.items():
        (x0, y0), (x1, y1) = f((lb - 0.22) * LB, 0), f((lb + 0.22) * LB, n)
        box(c, x0, y0, x1, y1, fill=GREY, width=0.6)
    f = frame(c, (0.5, 5), (0, 100), (1.15, 1.35, 12.9, 4.65), kg, (0, 20, 40, 60, 80, 100), "weight at birth (kg)",
              "deaths in each hundred babies")
    rate = {lb: 100 * d / n for lb, (n, d) in shown.items()}
    f.curve(([lb * LB for lb in rate], list(rate.values())), width=1.0)
    for lb, r in rate.items():
        f.point(lb * LB, r, color="accent", r=2.0)
    for lb, text, pos in ((3, "68", "right"), (5.5, "5", "above right"), (8, "1.6", "above"), (10.5, "7", "above")):
        assert abs(rate[lb] - float(text)) < 0.5
        c.text(f(lb * LB, rate[lb]), text, pos=pos)
