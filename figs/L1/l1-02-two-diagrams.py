"""L1, Chapter 2, fig:l1-02-two-diagrams. Climate diagrams of Thakhek (Laos) and Dong Hoi (Viet Nam), after the pattern of
Walter and Lieth: 10 degrees stands at the height of 20 mm. Data: extract/chosen-months.csv."""

from _l1_02 import CODE, months, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

# the empty braces print nothing: they give each month a name of its own, so that Vietnamese can number the months
LETTERS = ("J", "F", "M", "A", "M{}", "J{}", "J{}{}", "A{}", "S", "O", "N", "D")


def diagram(c, station, total, mean, side):
    rain, warm = months(station)
    f = ph.Frame(c, (0, 12), (0, 600))
    f.axes("", "", xticks=(), yticks=(0, 100, 200, 300, 400, 500, 600), yticklabels=[""] * 7, grid=False, over=(0.35, 0))
    x = [k + 0.5 for k in range(12)]
    curve = [2 * t for t in warm]
    # the dry time: the rain is under the curve of the temperature
    n = 240
    def at(ys, q):
        k = min(max(q - 0.5, 0), 11)
        i = min(int(k), 10)
        return ys[i] + (ys[i + 1] - ys[i]) * (k - i)
    xs = [0.5 + 11 * k / n for k in range(n + 1)]
    run = []
    for q in xs + [None]:
        if q is not None and at(rain, q) < at(curve, q):
            run.append(q)
        elif run:
            c.polygon([(a, at(rain, a)) for a in run] + [(a, at(curve, a)) for a in reversed(run)],
                      fill=tint("accent", 0.55), color=None)
            run = []
    for k in range(12):
        c.polygon([(k + 0.12, 0), (k + 0.88, 0), (k + 0.88, rain[k]), (k + 0.12, rain[k])], fill=tint("water", 0.35),
                  color="ink", width=0.5)
    c.polyline(list(zip(x, curve)), color="accent", width=1.6)
    for k in range(12):
        c.text((k + 0.5, 0), LETTERS[k], pos="below", gap=4, size="footnotesize")
    for y in (0, 200, 400, 600):
        c.text((0, y), str(y), pos="left", gap=5, size="footnotesize")
    c.segment((12.6, 0), (12.6, 120), color="accent", width=0.8)
    for t in (0, 30, 60):
        c.tick((12.6, 2 * t), (1, 0), color="accent")
        c.text((12.6, 2 * t), str(t), pos="right", gap=5, size="footnotesize", color="accent")
    c.text((0, 610), "rain (mm)", pos="above right", gap=2, color="mutedtext")
    c.text((13.0, 128), "°C", pos="above", gap=2, color="accent")
    assert round(sum(rain)) == total and abs(sum(warm) / 12 - mean) < 0.06, (sum(rain), sum(warm) / 12)


@figure("l1-02-two-diagrams", size=(w(1), 2.75), panels=2, aspect="auto", share=False,
        alt="Two climate diagrams with a bar of rain for each month and a curve of temperature. Panel a, Thakhek"
            " in Laos: the bars are tallest in July and August, above 540 millimetres, and the curve lies above"
            " the bars from November to March. Panel b, Đồng Hới in Viet Nam: the bars are tallest in September"
            " and October, and the curve lies above the bars in February, March and June.")
def two(a, b):
    diagram(a, "Thakhek", 2279, 27.5, "a")
    a.caption = "Thakhek: 2,279 mm"
    diagram(b, "Dong Hoi", 1910, 25.1, "b")
    b.caption = "Đồng Hới: 1,910 mm"
