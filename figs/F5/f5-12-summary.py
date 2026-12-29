"""F5, Chapter 12, fig:f5-12-summary. The chapter in three pictures."""

from _f5_12 import CODE, flash, poisson, tree, w, words  # noqa: F401
from bhb.figlib import figure, tint


@figure("f5-12-summary", size=(w(1), 2.6), panels=3, cols=3, aspect="equal",
        alt="Panel a, a count at rest: a box with an arrow in marked k and an arrow out marked g n, above a small hill of bars. Panel b, a small flock: three stepped lines from one start, one of which ends at zero, and the formula d over b to the power n 0. Panel c, chance and growth: a tree of cells with one early branch filled.")
def summary(a, b, c):
    for p in (a, b, c):
        p.view(0, 1.62, 0, 2.05)
    x, y = 0.81, 1.78
    a.rounded_rect(x - 0.2, y - 0.14, x + 0.2, y + 0.14, 0.05, fill=tint("ink", 0.92), color="ink", width=1.0)
    a.label((x, y), "n", pos="center", gap=0)
    a.segment((x - 0.7, y), (x - 0.22, y), color="accent", width=1.2, arrow="->")
    a.segment((x + 0.22, y), (x + 0.7, y), color="ink", width=1.2, arrow="->")
    a.label((x - 0.48, y + 0.13), "k", pos="center", gap=0)
    a.label((x + 0.46, y + 0.13), "g\\,n", pos="center", gap=0)
    wide, high, last, mean = 1.3, 0.92, 11, 4
    for n in range(last + 1):
        q, s = x - wide / 2 + n * wide / (last + 1), wide / (last + 1)
        v = high * poisson(mean, n) / poisson(mean, mean)
        a.polygon([(q, 0.42), (q + s, 0.42), (q + s, 0.42 + v), (q, 0.42 + v)], fill=tint("accent", 0.4), color="ink",
                  width=0.5)
    words(a, x, 0.16, "variance equals mean")
    a.caption = "a count at rest"
    b.path([(0.16, 1.98), (0.16, 0.62), (1.55, 0.62)], color="ink", width=0.8)
    s = 0.16
    for ns, color, wd in (([3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7, 8], "ink", 0.9), ([3, 2, 3, 4, 3, 4, 3, 2, 3, 4, 3, 3], "muted", 0.9),
                          ([3, 2, 1, 2, 1, 0], "accent", 1.6)):
        pts = []
        for k, n in enumerate(ns):
            pts += [(0.17 + 0.112 * k, 0.62 + s * n), (0.17 + 0.112 * (k + 1), 0.62 + s * n)]
        if ns[-1] == 0:
            pts = pts[:-1]
        b.path(pts, color=color, width=wd)
    b.point((0.17 + 0.112 * 5, 0.62), color="accent", r=2.4)
    words(b, x, 0.42, "chance to die out")
    b.label((x, 0.16), "(d/b)^{n_0}", pos="center", gap=0)
    b.caption = "a small flock"
    at = tree(c, x, 1.88, 1.5, 0.36, 5, (1, 1), r=0.04)
    flash(c, at[1][1][0] + 0.15, at[1][1][1] + 0.06, 0.08)
    words(c, x, 0.16, "early luck, many mutants")
    c.caption = "chance and growth"
