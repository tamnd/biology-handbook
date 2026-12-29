"""F9, Chapter 7, fig:f9-07-summary. The chapter in four pictures."""

from _f9_07 import CODE, rect, rod, w  # noqa: F401
from bhb.figlib import figure

NAMED = [1869, 1874, 1881, 1892]


def px(year):
    return 0.8 + (year - 1866) * 6.2 / 34


@figure("f9-07-summary", size=(w(1), 3.4), panels=4, cols=2, aspect="auto",
        alt=("Part a: a time line with red dots at 1866 and 1900 and four small grey dots between them. Part "
             "b: a white bar of length 84 above a red bar of length 41.6. Part c: a row of ten filled "
             "squares, number fixed, and a row that ends after six with a red line, stops when it looks "
             "right. Part d: two long rods, female, and a long rod with a short red rod, male."))
def summary(a, b, c, d):
    a.view(0, 7.8, 0, 4.6)
    a.segment((px(1866), 2.3), (px(1900), 2.3), color="ink", width=1.2)
    for yr in NAMED:
        a.point((px(yr), 2.3), color="muted", r=3.0)
    for yr in (1866, 1900):
        a.point((px(yr), 2.3), color="accent", r=4.2)
        a.text((px(yr), 1.6), str(yr), pos="center", size="footnotesize")
    a.text((px(1883), 3.1), "\\strut a few name it", pos="center", size="footnotesize")
    a.caption = "the paper"

    b.view(0, 7.8, 0, 4.6)
    for y, v, f, t in ((3.0, 84, "white", "84, the mean"), (1.4, 41.6, "accent", "41.6, Mendel")):
        rect(b, 0.4, y - 0.4, 0.4 + v * 0.045, y + 0.4, fill=f)
        b.text((0.6 + v * 0.045, y), "\\strut " + t, pos="right", size="footnotesize")
    b.caption = "the counts"

    c.view(0, 7.8, 0, 4.6)
    for y, n, t in ((3.0, 10, "number fixed"), (0.9, 6, "stops when it looks right")):
        for k in range(10):
            rect(c, 0.4 + 0.62 * k, y - 0.25, 0.88 + 0.62 * k, y + 0.25, fill="muted" if k < n else "white",
                 color="ink" if k < n else "light")
        c.text((0.4, y + 0.78), "\\strut " + t, pos="right", size="footnotesize")
    c.segment((0.4 + 0.62 * 6 - 0.07, 0.45), (0.4 + 0.62 * 6 - 0.07, 1.35), color="accent", width=2.2)
    c.caption = "the plan"

    d.view(0, 7.8, 0, 4.6)
    for x, y, h, f in ((1.9, 2.7, 2.2, "muted"), (2.5, 2.7, 2.2, "muted"), (5.3, 2.7, 2.2, "muted"), (5.9, 1.95, 0.7, "accent")):
        rod(d, x, y, h, wd=0.3, fill=f)
    d.text((2.2, 0.85), "\\strut female", pos="center", size="footnotesize")
    d.text((5.6, 0.85), "\\strut male", pos="center", size="footnotesize")
    d.caption = "the chromosomes"
