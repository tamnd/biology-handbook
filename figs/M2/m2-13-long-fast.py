"""M2, Chapter 13, fig:m2-13-long-fast. The nitrogen in the urine of one man through a fast of 31 days, table of Benedict (1915)."""

from _m2_13 import inch, lines
from bhb.figlib import figure

DAYS = (7.10, 8.40, 11.34, 11.87, 10.41, 10.18, 9.79, 10.27, 10.74, 10.05, 10.25, 10.13, 10.35, 10.43, 8.46, 9.58, 8.81, 8.27, 8.37, 7.69, 7.93,
        7.75, 7.31, 8.15, 7.81, 7.88, 8.07, 7.62, 7.54, 7.83, 6.94)          # grams in 24 hours
BEFORE = (15.92, 14.48, 11.64)
DX, UP = 0.152, 2.3 / 16


@figure(
    "m2-13-long-fast",
    size=(5.3, 3.2),
    alt=(
        "Thirty-one bars, the nitrogen of the urine in grams for each day of a fast. They begin at 7.1, rise to 11.9 on"
        " day 4, stay near 10 until day 14 and fall slowly to 6.9 on day 31. A dashed line marks 14.0 grams, the mean of"
        " the three days before."
    ))
def fast(c):
    inch(c)
    wide = 31 * DX + 0.1
    for v in range(0, 16, 5):
        c.segment((0, v * UP), (wide, v * UP), color="light" if v else "ink", width=0.6 if v else 1.0, layer=0)
        c.label((-0.07, v * UP), f"{v}", pos="left", gap=0)
    for k, v in enumerate(DAYS):
        x = 0.07 + k * DX
        c.path([(x, 0), (x + 0.115, 0), (x + 0.115, v * UP), (x, v * UP)], closed=True, fill="series4", color="series4", width=0.4)
        if k + 1 in (1, 5, 10, 15, 20, 25, 31):
            c.label((x + 0.0575, -0.13), f"{k + 1}", pos="center")
    mean = sum(BEFORE) / 3
    c.path([(0, mean * UP), (wide, mean * UP)], color="ink", dash="densely dashed", width=1.2)
    c.text((wide - 0.02, mean * UP - 0.14), "with food: 14.0 g a day, the mean of three days", pos="left", gap=0)
    c.text((wide / 2, -0.36), "day of the fast")
    lines(c, (-0.22, 2.48), "nitrogen in the urine, grams a day", pos="right", align="left")
