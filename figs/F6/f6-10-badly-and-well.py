"""F6, Chapter 10, fig:f6-10-badly-and-well (06-the-same-data-badly-and-well.md). Two species drawn three times."""

from _f6_10 import birds, mark, rect, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.00
KINDS = ("Adelie", "Gentoo")
LOW, HIGH = 0.52, 2.38


@figure("f6-10-badly-and-well", size=(W, H), aspect="equal",
        alt="Three panels on the body mass of Adelie and Gentoo penguins. Panel a: two bars on an axis that begins at 3,600 "
            "g; the Adelie bar is hardly visible and the Gentoo bar is a tower. Panel b: two bars on an axis from 0 to "
            "6,000 g, one a bit longer than the other. Panel c: all birds as points in two columns, 151 Adelie from 2,850 "
            "to 4,775 g and 123 Gentoo from 3,950 to 6,300 g, with a short line at each mean; the two clouds overlap "
            "between 3,950 and 4,775 g.")
def badly_and_well(c):
    c.view(0, W, 0, H)
    data = {k: [b[2] for b in birds() if b[0] == k] for k in KINDS}
    mean = {k: sum(v) / len(v) for k, v in data.items()}
    assert [round(mean[k], 1) for k in KINDS] == [3700.7, 5076.0] and [len(data[k]) for k in KINDS] == [151, 123]
    for x0, words, lo, hi, ticks in ((0.46, "(a)~cut axis", 3600, 5200, (3600, 4000, 4400, 4800, 5200)), (2.12, "(b)~axis from 0", 0, 6500, (0, 2000, 4000, 6000)), (3.78, "(c)~all birds", 2500, 6500, (3000, 4000, 5000, 6000))):
        def py(v, lo=lo, hi=hi):
            return LOW + (v - lo) / (hi - lo) * (HIGH - LOW)
        c.segment((x0, LOW), (x0, HIGH), color="ink", width=1.0)
        c.segment((x0, LOW), (x0 + 1.32, LOW), color="ink", width=1.0)
        for t in ticks:
            c.segment((x0 - 0.05, py(t)), (x0, py(t)), color="ink", width=0.9)
            say(c, x0 - 0.06, py(t), f"{t:,}", pos="left", size="footnotesize")
        say(c, x0 - 0.06, 2.60, "g", pos="left")
        say(c, x0 + 0.60, 2.86, words)
        for i, k in enumerate(KINDS):
            x = x0 + 0.37 + 0.64 * i
            hue = "series1" if k == "Adelie" else "series3"
            say(c, x, 0.36, k)
            if words.startswith("(c)"):
                for n, v in enumerate(data[k]):
                    mark(c, x + ((n * 7) % 15 - 7) * 0.033, py(v), k, 0.032)
                c.segment((x - 0.29, py(mean[k])), (x + 0.29, py(mean[k])), color="ink", width=2.0)
            else:
                rect(c, x - 0.21, LOW, x + 0.21, py(mean[k]), fill=tint(hue, 0.35), color=hue, width=1.0)
                mark(c, x, py(mean[k]) + 0.14, k, 0.055)
    say(c, W / 2, 0.11, "body mass of two species of penguins")
