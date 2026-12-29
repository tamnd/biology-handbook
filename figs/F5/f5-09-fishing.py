"""F5, Chapter 9, fig:f5-09-fishing (section 4). The share of sharks and rays in two harbours, and the loop of a made-up
sea with much and with little fishing."""

from _f5_09 import CODE, axes, heads, pair, sheet, solve, table, w, words  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.tikz import FILL

SIZE = (w(1), 2.6)


@figure("f5-09-fishing", size=SIZE,
        alt="Left, the share of sharks and rays in the catch of Trieste and Fiume, 1910 to 1923, higher in and after the"
            " war. Right, a loop round 16 of prey and 3.5 of hunters, and one round 12 and 4.5.")
def fishing(c):
    sheet(c, *SIZE)
    words(c, 0, 2.36, "(a)", pos="right")
    words(c, 2.95, 2.36, "(b)", pos="right")
    f = axes(c, (1909, 1924), (0, 40), (0.38, 0.45, 2.72, 1.95), [(t, str(t)) for t in (1910, 1915, 1920)],
             [(t, str(t)) for t in (0, 10, 20, 30, 40)], "year", "percent of the catch")
    x0, y0 = f(1914, 0)
    x1, y1 = f(1918.5, 40)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint("ink", 0.9), color=None, layer=FILL)
    words(c, (x0 + x1) / 2, y0 + 0.11, "war")
    r = 0.031
    for row in table("adriatic-fish", "selachians.csv"):
        p = f(int(row["year"]), float(row["selachian_percent"]))
        if not 1910 <= int(row["year"]) <= 1923:
            continue
        if row["port"] == "Trieste":
            c.circle(p, r, fill="ink", color=None)
        elif row["port"] == "Fiume":
            c.polygon([(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)],
                      fill=None, color="accent", width=1.0)
    x, y = f(1920.3, 36)
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=None, color="accent", width=1.0)
    words(c, x + 0.08, y, "Fiume", pos="right", color="accent")
    x, y = f(1920.3, 32)
    c.circle((x, y), r, fill="ink", color=None)
    words(c, x + 0.08, y, "Trieste", pos="right")
    g = axes(c, (0, 32), (0, 8), (3.27, 0.45, 5.02, 1.95), [(t, str(t)) for t in (0, 10, 20, 30)],
             [(t, str(t)) for t in (0, 2, 4, 6, 8)], "prey, tonnes per km$^2$", "hunters, tonnes per km$^2$")
    for share, color, dash in ((0.3, "ink", "dashed"), (0.1, "accent", None)):
        a, k = 1.0 - share, 0.5 + share
        rest = (k / 0.05, a / 0.2)
        run = solve(pair(a, 0.2, k, 0.05), (rest[0] * 1.45, rest[1]), 14)
        n = next(i for i in range(100, len(run) - 1) if run[i][1] < rest[1] <= run[i + 1][1] and run[i][0] > rest[0])
        c.path([g(*p) for p in run[:n:5]], closed=True, color=color, width=1.2, dash=dash)
        heads(c, g, run[:n], (0.12, 0.6), color=color, width=1.2)
        c.point(g(*rest), r=2.0, color=color)
    words(c, *g(8.5, 7.5), "little fishing", pos="right", color="accent")
    words(c, *g(17.2, 1.1), "much fishing", pos="right")
