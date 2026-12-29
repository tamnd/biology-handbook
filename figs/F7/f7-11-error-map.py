"""F7, Chapter 11, fig:f7-11-error-map. The map of errors: three ways of reading and three kinds of error, from counted rates.

Short and long reads: yeast, data/F7/yeast-two-reads/extract/totals.csv and runs.csv (put into the archive in 2026).
Circle reads: Wenger and co-workers 2019, one changed letter in 13,048, one gap outside a run in 9,669, one gap in a run in 477."""

import math

from _f7_11 import BACK, CODE, head, inch, lines, say, table, tint  # noqa: F401
from bhb.figlib import figure


def rates():
    t = {r["what"]: (int(r["short"]), int(r["long"])) for r in table("totals.csv")}
    out = []
    for k in (0, 1):
        n = t["letters compared"][k] / 10000
        out.append([t["changed"][k] / n, (t["lost in a run"][k] + t["added in a run"][k]) / n, (t["lost"][k] + t["added"][k]) / n])
    out.insert(1, [10000 / 13048, 10000 / 477, 10000 / 9669])
    return out


def shown(v):
    return f"{v:.1f}" if v >= 0.3 else f"{v:.2f}"


@figure(
    "f7-11-error-map",
    size=(5.29, 3.6),
    alt=(
        "(a) A table of dots, errors in 10,000 letters. Short reads: changed 13.2, gap in a run 0.11, other gap 0.07. "
        "Circle reads: changed 0.8, gap in a run 21.0, other gap 1.0. Nanopore reads: changed 19.1, gap in a run 7.9, other gap "
        "7.9. (b) Long nanopore reads: the share of runs with a wrong length, in percent, against the length of the run. It lies "
        "near 0 up to 5 letters, at 18 for 10 letters and at 65 for 12 letters."
    ))
def error_map(c):
    inch(c)
    head(c, 0, 3.45, "(a)~Errors in 10,000 letters", pos="right", gap=0)
    xs = (1.2, 1.88, 2.56)
    for x, words in zip(xs, ("changed", "gap in|a run", "other|gap")):
        lines(c, (x, 3.0), words)
    names = ("short|2026", "circle|2019", "nanopore|2026")
    for k, (name, row) in enumerate(zip(names, rates())):
        y = 2.3 - 0.82 * k
        c.segment((0, y + 0.41), (2.9, y + 0.41), color="light", width=0.8, layer=BACK)
        lines(c, (0.02, y), name, pos="right", align="left", gap=0)
        for x, v in zip(xs, row):
            c.circle((x, y + 0.1), 0.05 * math.sqrt(v), fill=tint("series2", 0.35), color="series2", width=0.8)
            say(c, x, y - 0.26, shown(v))
    x0, y0, wide, high = 3.6, 0.55, 1.55, 2.4
    head(c, 3.12, 3.45, "(b)~Wrong runs, \\%", pos="right", gap=0)
    c.polyline([(x0, y0 + high), (x0, y0), (x0 + wide, y0)], color="ink", width=0.9)
    for v in (0, 25, 50, 75):
        c.tick((x0, y0 + high * v / 80), (1, 0))
        say(c, x0 - 0.07, y0 + high * v / 80, str(v), pos="left", gap=0)
    for v in (1, 5, 10, 14):
        c.tick((x0 + wide * v / 14.5, y0), (0, 1))
        say(c, x0 + wide * v / 14.5, y0 - 0.15, str(v))
    pts = []
    for r in table("runs.csv"):
        n = int(r["run_length"])
        a, b, d = int(r["too_short"]), int(r["right"]), int(r["too_long"])
        if n <= 14:
            pts.append((x0 + wide * n / 14.5, y0 + high * 100 * (a + d) / (a + b + d) / 80))
    c.polyline(pts, color="series2", width=1.6)
    for p in pts:
        c.circle(p, 0.035, fill="series2", color=None, n=30)
    say(c, x0 + wide / 2, 0.12, "letters in the run")
