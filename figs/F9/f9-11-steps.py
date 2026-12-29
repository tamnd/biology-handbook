"""F9, Chapter 11, fig:f9-11-steps (Section 1). Collect, sow side by side, sort, count: the invented example with nine regions."""

from _f9_11 import GREEN, STRAW, WOOD, ear, rect, w, words
from bhb.figlib import figure, tint

COUNT = [2, 4, 3, 5, 14, 6, 2, 5, 3]
# the corners of the nine regions, a 4 by 4 net that is a little uneven
NET = [[(0, 0), (1.15, -0.1), (2.2, 0.1), (3.3, 0)], [(-0.1, 1.05), (1.0, 1.2), (2.3, 1.0), (3.4, 1.15)],
       [(0.05, 2.2), (1.2, 2.3), (2.15, 2.15), (3.25, 2.3)], [(0, 3.3), (1.1, 3.25), (2.25, 3.4), (3.3, 3.3)]]
TITLES = [["1 Collect"], ["2 Sow side", "by side"], ["3 Sort"], ["4 Count"]]


def land(c, x, y, fills):
    out = []
    for k in range(9):
        i, j = k % 3, 2 - k // 3
        q = [NET[j][i], NET[j][i + 1], NET[j + 1][i + 1], NET[j + 1][i]]
        c.polygon([(x + a, y + b) for a, b in q], fill=fills[k], color="ink", width=0.7)
        out.append((x + sum(a for a, _ in q) / 4, y + sum(b for _, b in q) / 4))
    return out


def bag(c, x, y):
    c.polygon([(x - 0.2, y - 0.28), (x + 0.2, y - 0.28), (x + 0.25, y + 0.1), (x + 0.09, y + 0.2), (x + 0.17, y + 0.32),
               (x - 0.17, y + 0.32), (x - 0.09, y + 0.2), (x - 0.25, y + 0.1)], fill=tint(WOOD, 0.5), color="ink", width=0.6)


@figure("f9-11-steps", size=(w(1), 1.8), aspect="equal",
        alt="Four panels. Collect: a small bag in each of nine regions. Sow side by side: nine plots. Sort: six ears that "
            "differ in colour and awns. Count: the regions with 2, 4, 3, 5, 14, 6, 2, 5 and 3 kinds, 14 in dark.")
def steps(c):
    c.view(0, 15.87, 0, 5.4)
    xs = [0.25, 4.32, 8.39, 12.46]
    for x, t in zip(xs, TITLES):
        words(c, x + 1.65, 4.65, t, color="ink")
    for x in xs[1:]:
        c.path([(x - 0.62, 2.0), (x - 0.18, 2.0)], color="muted", width=1.2, arrow="->")
    y = 0.35
    for p in land(c, xs[0], y, [tint(GREEN, 0.75)] * 9):
        bag(c, *p)
    for k in range(9):
        x0 = xs[1] + 0.02 + 0.365 * k
        rect(c, x0, y, x0 + 0.29, y + 3.3, fill=tint(WOOD, 0.75), width=0.6)
        for j in range(9):
            yy = y + 0.12 + 0.35 * j
            c.path([(x0 + 0.145, yy), (x0 + 0.145, yy + 0.2)], color=GREEN, width=0.9)
            c.path([(x0 + 0.06, yy + 0.22), (x0 + 0.145, yy + 0.08), (x0 + 0.23, yy + 0.22)], color=GREEN, width=0.8)
    kinds = [(STRAW, True), (STRAW, False), ("rna!75!membrane", True), ("rna!75!membrane", False), ("protein!55!white", True), ("white", False)]
    for k, (f, a) in enumerate(kinds):
        ear(c, xs[2] + 0.55 + 1.1 * (k % 3), y + (1.75 if k < 3 else 0.0), 1.45, f, a)
    top = max(COUNT)
    fills = [tint("accent", 1 - 0.95 * n / top) if n < top else "accent" for n in COUNT]
    for p, n in zip(land(c, xs[3], y, fills), COUNT):
        c.text(p, "\\strut " + str(n), pos="center", size="footnotesize", color="white" if n == top else "ink")
