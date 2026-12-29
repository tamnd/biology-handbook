"""F5, Chapter 9, fig:f5-09-fur-loops (section 5). Two turns of the fur records in the plane of hares and lynx."""

from _f5_09 import CODE, axes, furs, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.75)
# where the year stands beside its dot
SIDE = {1918: "above right", 1919: "above right", 1920: "above left", 1921: "right", 1922: "right", 1923: "right", 1924: "right",
        1925: "above", 1926: "above right", 1927: "below right", 1928: "right", 1881: "below", 1882: "below right", 1883: "left",
        1884: "above", 1885: "below", 1886: "above", 1887: "below", 1888: "below", 1889: "above"}


@figure("f5-09-fur-loops", size=SIZE,
        alt="Two graphs with hare pelts across and lynx pelts up. The years 1918 to 1928 turn anticlockwise in a wide loop;"
            " the years 1881 to 1889 turn clockwise in a thin one.")
def fur_loops(c):
    sheet(c, *SIZE)
    years, hares, cats = furs()
    row = {t: (h, k) for t, h, k in zip(years, hares, cats)}
    for x0, name, first, last in ((0.0, "(a)", 1918, 1928), (2.65, "(b)", 1881, 1889)):
        words(c, x0, 2.5, name, pos="right")
        f = axes(c, (0, 145), (0, 85), (x0 + 0.36, 0.45, x0 + 2.42, 2.1), [(t, str(t)) for t in (0, 50, 100)],
                 [(t, str(t)) for t in (0, 20, 40, 60, 80)], "thousand hare pelts", "thousand lynx pelts")
        for t in range(first, last + 1):
            p = f(*row[t])
            if t < last:
                q = f(*row[t + 1])
                n = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
                if n > 0.12:
                    u = ((q[0] - p[0]) / n, (q[1] - p[1]) / n)
                    c.segment((p[0] + 0.04 * u[0], p[1] + 0.04 * u[1]), (q[0] - 0.045 * u[0], q[1] - 0.045 * u[1]),
                              color="muted", width=0.8, arrow="->")
            c.point(p, r=2.0, color="accent")
            c.text((p[0], p[1] + (0.07 if t == 1918 else 0)), str(t), pos=SIDE[t], size="footnotesize", gap=3, tick=True)
