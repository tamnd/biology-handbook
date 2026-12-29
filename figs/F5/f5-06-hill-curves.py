"""F5, Chapter 6, fig:f5-06-hill-curves. Hill functions with the exponents 1, 2, 4 and 10 on a plain axis and on a
logarithmic axis, with the factor from ten to ninety percent."""

from _f5_06 import CODE, Plot, hill, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Curves for n equal to 1, 2, 4 and 10, all through 0.5 at the half point. a: input 0 to 4 on a plain axis; "
       "the curve for 10 is close to a step. b: input 0.01 to 100 on a logarithmic axis, with dots at 0.1 and 0.9 "
       "and, above, bars of that width with 81, 9, 3 and 1.55 times.")
STYLES = {1: ("ink", "solid", 1.2), 2: ("ink", "dashed", 1.2), 4: ("ink", "dotted", 1.5), 10: ("accent", "solid", 1.6)}


def curves(p, lo, hi):
    for n, (color, dash, width) in STYLES.items():
        p.draw(lambda x, n=n: hill(x, n), lo, hi, n=400, color=color, dash=dash, width=width)


@figure("f5-06-hill-curves", size=(w(1), 2.95), panels=2, ratios=(1, 1.2), alt=ALT)
def hills(a, b):
    a.view(0, 2.4, 0, 2.62)
    p = Plot(a, (0.34, 2.16, 0.47, 2.1), (0, 4), (0, 1))
    p.frame((0, 1, 2, 3, 4), (0, 0.5, 1), "input / half point", "value of the function")
    p.level(0.5, 0, 1)
    p.upright(1, 0, 0.5)
    curves(p, 0, 4)
    a.point(p.at(1, 0.5), r=2.2)
    a.label(p.at(3.2, 0.72), "n = 1", pos="below", gap=1)
    a.label(p.at(1.28, 0.98), "n = 10", pos="above", gap=3, color="accent")
    a.caption = "a plain axis"

    b.view(0, 2.88, 0, 2.62)
    q = Plot(b, (0.34, 2.62, 0.47, 1.56), (0.01, 100), (0, 1), log=True)
    q.frame((0.01, 0.1, 1, 10, 100), (0, 0.5, 1), "input / half point", "")
    curves(q, 0.01, 100)
    for k, (n, (color, dash, width)) in enumerate(STYLES.items()):
        lo, hi = 9 ** (-1 / n), 9 ** (1 / n)
        assert abs(hill(lo, n) - 0.1) < 1e-9 and abs(hi / lo - 81 ** (1 / n)) < 1e-9
        for x, y in ((lo, 0.1), (hi, 0.9)):
            b.point(q.at(x, y), color=color, r=1.8)
        y = 2.38 - 0.17 * k
        x0, x1 = q.at(lo, 0)[0], q.at(hi, 0)[0]
        b.segment((x0, y), (x1, y), color=color, width=width, dash=dash)
        for x in (x0, x1):
            b.segment((x, y - 0.04), (x, y + 0.04), color=color, width=0.8)
        b.label((0.42, y), f"n = {n}", pos="right", gap=0, color=color)
        b.text((2.76, y), {1: "81 times", 2: "9 times", 4: "3 times", 10: "1.55 times"}[n], pos="left", gap=0, color=color)
    assert round(81 ** 0.1, 2) == 1.55
    b.caption = "a logarithmic axis"
