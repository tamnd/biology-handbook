"""F5, Chapter 15, fig:f5-15-one-rod (02-residuals-with-a-pattern.md). The first cell of the first lineage at 37 degrees
Celsius: its length in 33 pictures with the straight line 1.95 + 0.080 t, and the residuals of the line."""

from _f5_15 import CODE, axes, half, rows, w, words  # noqa: F401
from bhb.figlib import figure

HIGH = 2.55


@figure("f5-15-one-rod", size=(w(1), HIGH), panels=2, cols=2,
        alt="Left: 33 dots that climb from 2.1 to 4.7 micrometres in 32 minutes, with a straight line. Right: the"
            " residuals, above zero up to minute 6, below zero to minute 26, and above zero at the end.")
def one_rod(cs):
    data = [(r["minute"], r["length"]) for r in rows("one-cell.csv")]
    a, b = cs
    minutes = [(t, str(t)) for t in (0, 10, 20, 30)]
    half(a, HIGH)
    f = axes(a, (0, 34), (0, 5), (0.32, 0.45, 2.25, 1.8), minutes, [(q, str(q)) for q in range(6)], "minutes",
             "length (µm)")
    a.segment(f(0, 1.95), f(32, 1.95 + 0.080 * 32), color="accent", width=1.2)
    for t, y in data:
        a.point(f(t, y), r=1.2)
    a.caption = "the line"
    half(b, HIGH)
    f = axes(b, (0, 34), (-0.35, 0.35), (0.45, 0.45, 2.25, 1.8), minutes,
             [(-0.3, "$-0.3$"), (0, "0"), (0.3, "0.3")], "minutes", "residual (µm)")
    b.segment(f(0, 0), f(34, 0), color="accent", width=1.0)
    for t, y in data:
        b.point(f(t, y - 1.95 - 0.080 * t), r=1.3)
    b.caption = "what the line leaves"
