"""F9, Chapter 6, fig:f9-06-summary. The chapter in four pictures. Not to scale."""

from _f9_06 import CODE, SPOTS, cell, dish, jar, meat, w, words, worm  # noqa: F401
from bhb.figlib import figure


@figure("f9-06-summary", size=(w(1), 3.55), panels=4, cols=2, aspect="equal",
        alt="Part a, two things apart: three small jars, open with worms, closed without worms, net without worms. Part b,"
            " from one, two: a cell and an arrow to two cells. Part c, two divisions: bars of 11.4 and 2.8 for 1846, and of"
            " 1.3 and 1.3 for 1848. Part d, one spot, one kind: a round dish with separate spots.")
def summary(a, b, c, d):
    a.view(0, 7.8, 0, 4.2)
    for k, t in enumerate(("open", "closed", "net")):
        x = 1.4 + 2.5 * k
        jar(a, x, 1.0, 1.7, 2.1, 1.1)
        meat(a, x, 1.36, 0.75)
        words(a, x, 0.45, [t], color="ink")
        if k == 1:
            a.polygon([(x - 0.8, 2.9), (x + 0.8, 2.9), (x + 0.7, 3.2), (x - 0.7, 3.2)], fill="light", width=0.9)
        if k == 2:
            for i in range(8):
                a.segment((x - 0.68 + 0.194 * i, 2.98), (x - 0.68 + 0.194 * i, 3.2), color="ink", width=0.5)
            a.segment((x - 0.7, 2.98), (x + 0.7, 2.98), color="ink", width=0.5)
            a.segment((x - 0.7, 3.2), (x + 0.7, 3.2), color="ink", width=0.5)
            worm(a, x - 0.2, 3.32, 0.9)
    for dx, dy in ((-0.4, 1.64), (0.05, 1.7), (0.45, 1.6)):
        worm(a, 1.4 + dx, dy, 0.9)
    a.caption = "two things apart"

    b.view(0, 7.8, 0, 4.2)
    cell(b, 1.7, 2.1, 1.05)
    b.arrow((3.1, 2.1), (4.2, 2.1), color="muted", width=1.4)
    cell(b, 5.6, 3.1, 0.9)
    cell(b, 5.6, 1.1, 0.9)
    b.caption = "from one, two"

    c.view(0, 7.8, 0, 4.2)
    s = 2.75 / 11.45
    c.segment((0.4, 0.75), (7.4, 0.75), color="ink", width=1.0)
    for x, year, v1, v2 in ((2.0, "1846", 11.45, 2.80), (5.6, "1848", 1.27, 1.34)):
        for dx, v, col in ((-0.55, v1, "accent"), (0.55, v2, "ink")):
            c.polygon([(x + dx - 0.4, 0.75), (x + dx + 0.4, 0.75), (x + dx + 0.4, 0.75 + s * v), (x + dx - 0.4, 0.75 + s * v)],
                      fill=col, color="ink", width=0.8)
            t = "11.4" if v == 11.45 else f"{v:.1f}"
            c.text((x + dx, 0.75 + s * v + 0.3), t, pos="center", size="footnotesize", color="ink")
        c.text((x, 0.35), year, pos="center", size="footnotesize")
    c.caption = "two divisions"

    d.view(0, 7.8, 0, 4.2)
    dish(d, 3.9, 2.1, 1.85, SPOTS)
    d.caption = "one spot, one kind"
