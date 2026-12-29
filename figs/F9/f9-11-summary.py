"""F9, Chapter 11, fig:f9-11-summary (summary.md). The chapter in four pictures."""

from _f9_11 import GREEN, STRAW, rect, w, words
from bhb.figlib import figure, tint

NET = [[(0, 0), (1.15, -0.1), (2.2, 0.1), (3.3, 0)], [(-0.1, 0.75), (1.0, 0.9), (2.3, 0.7), (3.4, 0.85)],
       [(0.05, 1.6), (1.2, 1.7), (2.15, 1.55), (3.25, 1.7)], [(0, 2.45), (1.1, 2.4), (2.25, 2.55), (3.3, 2.45)]]
SHADE = [2, 4, 3, 5, 14, 6, 2, 5, 3]


@figure("f9-11-summary", size=(w(1), 2.9), aspect="equal",
        alt="Four panels. (a) Nine regions, one dark with the number 14. (b) Two bars, 960 and 956. (c) 23 equal squares, "
            "nine in rust. (d) 56 dots, eight in rust, and a closed envelope with the word approved.")
def summary(c):
    c.view(0, 15.87, 0, 8.7)
    heads = [(0.1, 8.3, "\\textbf{(a)} the homes of crops"), (8.2, 8.3, "\\textbf{(b)} the promise, tested"),
             (0.1, 3.85, "\\textbf{(c)} 23 dead of the siege"), (8.2, 3.85, "\\textbf{(d)} August 1948")]
    for x, y, t in heads:
        words(c, x, y, [t], pos="right", color="ink")
    # (a)
    for k, n in enumerate(SHADE):
        i, j = k % 3, 2 - k // 3
        q = [NET[j][i], NET[j][i + 1], NET[j + 1][i + 1], NET[j + 1][i]]
        c.polygon([(1.5 + a * 1.2, 4.95 + b * 1.05) for a, b in q], fill="accent" if n == 14 else tint("accent", 1 - 0.07 * n), color="ink", width=0.7)
        if n == 14:
            c.text((1.5 + 1.2 * sum(a for a, _ in q) / 4, 4.95 + 1.05 * sum(b for _, b in q) / 4), "\\strut 14", pos="center", size="footnotesize", color="white")
    # (b)
    full = 6.6 / 1000
    c.path([(8.5, 4.95), (8.5, 7.6)], color="ink", width=0.8)
    for y, v, f, t in ((6.95, 960, tint("accent", 0.35), "treated"), (5.6, 956, tint(GREEN, 0.55), "untreated")):
        rect(c, 8.5, y - 0.42, 8.5 + v * full, y + 0.42, fill=f, width=0.8)
        words(c, 8.7, y, [t], pos="right", color="ink")
        words(c, 8.5 + v * full - 0.15, y, [str(v)], pos="left", color="ink")
    # (c)
    for k in range(23):
        x, y = 0.55 + 0.56 * (k % 12), 2.65 - 0.62 * (k // 12)
        red = k >= 14
        rect(c, x, y - 0.42, x + 0.42, y, fill=tint("accent", 0.15) if red else tint("muted", 0.65), color="accent" if red else "ink", width=0.7)
    words(c, 0.5, 0.75, ["rust: nine who were no researchers"], pos="right")
    # (d)
    for k in range(56):
        red = k >= 48
        c.circle((8.6 + 0.4 * (k % 10), 2.75 - 0.44 * (k // 10)), 0.14, fill="accent" if red else tint("muted", 0.55), color="accent" if red else "ink", width=0.5)
    a, b, d, e = 12.95, 15.55, 1.15, 2.75
    rect(c, a, d, b, e, fill=tint(STRAW, 0.65), width=0.9)
    c.path([(a, e), ((a + b) / 2, e - 0.7), (b, e)], color="ink", width=0.9)
    words(c, (a + b) / 2, d + 0.36, ["approved"], color="ink")
