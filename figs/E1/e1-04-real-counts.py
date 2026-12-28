"""E1, Chapter 4, fig:e1-04-real-counts (03-the-counts-of-1943.md). Counts of experiments 10a (ten samples of one
culture) and 16 (twenty separate cultures) of Luria and Delbrueck (1943), on one scale."""

from _e1_04 import CODE, EXP10A, EXP16, GREY, bar, num, sheet, w, words  # noqa: F401
from bhb.figlib import figure

Y0, TOP, HIGH = 0.75, 5.0, 120


def y(v):
    return Y0 + (TOP - Y0) * v / HIGH


@figure("e1-04-real-counts", size=(w(1), 6.2 / 2.54), aspect="equal",
        alt="Two bar charts side by side with the same upright scale, from 0 to 120 resistant colonies. The left"
            " chart, samples of one culture, has ten bars of similar height, between 13 and 26, with a dashed line at"
            " the mean of 16.7. The right chart, separate cultures, has twenty places. Eleven are empty, six have bars"
            " of 1 to 6, and three bars in the accent colour stand at 35, 64 and 107, with a dashed line at the mean of"
            " 11.35.")
def real_counts(c):
    sheet(c, 13.4, 6.2)
    words(c, 0.0, 5.85, "resistant colonies", pos="right")
    for x0, x1, data, step in ((1.0, 5.0, EXP10A, 0.4), (6.0, 13.2, EXP16, 0.36)):
        for v in range(0, 121, 40):
            c.segment((x0, y(v)), (x1, y(v)), color="light" if v else "ink", width=0.6 if v else 1.0)
            num(c, x0 - 0.05, y(v), v, pos="left")
        mean = sum(data) / len(data)
        for i, n in enumerate(data):
            if n:
                bar(c, x0 + step * (i + 0.5), y(0), y(n), step * 0.68, fill="accent" if n > 30 else GREY)
            if n == 35:
                num(c, x0 + step * (i + 0.5), y(41), n, pos="above", color="accent")
            elif n > 30:
                num(c, x0 + step * (i + 0.5) - 0.14, y(n) - 0.2, n, pos="left", color="accent")
        c.segment((x0, y(mean)), (x1, y(mean)), color="ink", width=0.9, dash="dashed")
    words(c, 3.0, 0.35, "ten samples of one culture")
    words(c, 9.6, 0.35, "twenty separate cultures")
