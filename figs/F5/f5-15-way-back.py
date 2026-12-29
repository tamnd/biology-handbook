"""F5, Chapter 15, fig:f5-15-way-back (05-a-rival-with-another-mechanism.md). The residuals of the adder at 37 degrees
Celsius, and the way back of cells that were born too long or too short, with the forecasts of the three rules."""

from _f5_15 import ADDED, BIRTH, CODE, FACTOR, RULER, SHARE, axes, cells, half, residuals, w, words  # noqa: F401
from bhb.figlib import figure

HIGH = 2.9
RULES = [(lambda x: SHARE * (x + ADDED), "solid", 1.3), (lambda x: SHARE * FACTOR * x, "dashed", 1.0),
         (lambda x: SHARE * RULER, "dotted", 1.3)]


def way_back(keep):
    """The mean length at birth now and in the next five generations, over the cells that `keep` takes."""
    mean = 0.0
    data = cells()
    mean = sum(r["birth"] for r in data) / len(data)
    at = {(r["lineage"], r["cell"]): r["birth"] for r in data}
    take = [k for k in at if keep(at[k] / mean) and all((k[0], k[1] + j) in at for j in range(6))]
    return len(take), [sum(at[(a, b + j)] for a, b in take) / len(take) for j in range(6)]


@figure("f5-15-way-back", size=(w(1), HIGH), panels=2, cols=2,
        alt="Left: residuals of the adder, ten large dots close to the zero line. Right: dots for long cells fall from"
            " 3.3 to 2.2 and dots for short cells climb from 1.7 to 2.1 micrometres in five generations, along the"
            " solid line of the adder; the timer stays level and the sizer jumps at once.")
def back(cs):
    a, b = cs
    half(a, HIGH)
    residuals(a, (0.35, 0.45, 2.28, 2.15), lambda x: x + ADDED)
    a.caption = "residuals of the adder"
    half(b, HIGH)
    f = axes(b, (0, 5.2), (1.5, 3.5), (0.35, 0.45, 1.82, 2.15), [(t, str(t)) for t in range(6)],
             [(q, str(q)) for q in (1.5, 2.0, 2.5, 3.0, 3.5)], "generation", "length at birth (µm)")
    for keep, count in ((lambda q: q > 1.3, 472), (lambda q: q < 0.85, 1258)):
        n, dots = way_back(keep)
        assert n == count, n
        for rule, dash, width in RULES:
            x, pts = dots[0], [f(0, dots[0])]
            for k in range(1, 6):
                x = rule(x)
                pts.append(f(k, x))
            b.path(pts, color="accent", width=width, dash=dash)
        for k, y in enumerate(dots):
            b.point(f(k, y), r=2.0)
    words(b, 1.88, f(0, 3.33)[1], "timer", pos="right", color="accent")
    words(b, 1.88, f(0, 2.27)[1], "adder", pos="right", color="accent")
    words(b, 1.88, f(0, 2.03)[1], "sizer", pos="right", color="accent")
    words(b, 1.88, f(0, 1.70)[1], "timer", pos="right", color="accent")
    b.caption = "the way back"
